"""Testes do motor de regras (rodam com pytest ou unittest)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from fraud_typology_risk_engine import RiskEngine  # noqa: E402
from fraud_typology_risk_engine.cli import load_events  # noqa: E402
from fraud_typology_risk_engine.report import to_json, to_markdown  # noqa: E402

LEGITIMATE = {
    "event_id": "teste-legitimo",
    "sector": "financial_services",
    "document_type": "passport",
    "journey_stage": "onboarding",
    "hour": 18,
    "email_age_days": 900,
    "phone_age_days": 900,
    "account_age_days": 400,
    "face_match_score": 0.97,
}


class TestRiskEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = RiskEngine()

    def test_legitimate_case_scores_low(self):
        result = self.engine.assess(LEGITIMATE)
        self.assertEqual(result.band, "baixo")
        self.assertEqual(result.hits, [])
        self.assertLess(result.score, 25)

    def test_synthetic_identity_rule_fires_with_source(self):
        event = {**LEGITIMATE, "email_age_days": 2, "phone_age_days": 1}
        result = self.engine.assess(event)
        hit_ids = [hit.rule_id for hit in result.hits]
        self.assertIn("synthetic-identity-fresh-contacts", hit_ids)
        hit = result.hits[hit_ids.index("synthetic-identity-fresh-contacts")]
        self.assertEqual(hit.typology, "Identidade sintética")
        self.assertTrue(hit.source_url.startswith("https://sumsub.com/"))
        self.assertEqual(hit.evidence["email_age_days"], 2)

    def test_missing_fields_do_not_fire_or_crash(self):
        result = self.engine.assess({"event_id": "vazio"})
        self.assertEqual(result.hits, [])
        self.assertGreaterEqual(result.score, 0)

    def test_sector_prior_uses_public_rate(self):
        dating = self.engine.assess({**LEGITIMATE, "sector": "online_media_dating"})
        finance = self.engine.assess(LEGITIMATE)
        self.assertGreater(dating.base_points, finance.base_points)
        self.assertIn("6.3%", dating.base_explanation)

    def test_multi_typology_bonus(self):
        event = {
            **LEGITIMATE,
            "email_age_days": 1,
            "phone_age_days": 1,
            "liveness_failures": 3,
            "face_match_score": 0.4,
            "document_ai_forgery_signals": 2,
        }
        result = self.engine.assess(event)
        self.assertIn("multi-typology-bonus", [hit.rule_id for hit in result.hits])
        self.assertIn(result.band, {"alto", "critico"})

    def test_score_is_capped_at_100(self):
        event = {
            **LEGITIMATE,
            "sector": "online_media_dating",
            "email_age_days": 0, "phone_age_days": 0,
            "identity_data_inconsistencies": 5,
            "liveness_failures": 5, "face_match_score": 0.1,
            "document_ai_forgery_signals": 5, "document_tampering_signals": 5,
            "new_device": True, "password_resets_last_day": 5, "geo_mismatch": True,
            "small_transactions_last_hour": 50, "attempts_last_hour": 100,
            "device_emulator": True, "account_age_days": 1,
            "deposit_withdrawal_minutes": 5, "bonus_claims": 9,
            "ip_shared_accounts": 9, "chargebacks": 5,
            "application_inconsistencies": 5, "remote_access_session": True,
            "document_reused_attempts": 9, "device_fingerprint_reused_count": 9,
        }
        self.assertEqual(self.engine.assess(event).score, 100)

    def test_every_rule_cites_source(self):
        for rule in self.engine.rules:
            self.assertTrue(rule["source_url"].startswith("https://"), rule["id"])
            self.assertIn("source_report", rule)
            self.assertGreater(rule["points"], 0)

    def test_examples_cover_typologies(self):
        examples = Path(__file__).parent.parent / "examples" / "cases.json"
        events = load_events(examples)
        self.assertGreaterEqual(len(events), 30)
        typologies = set()
        for assessment in self.engine.assess_many(events):
            typologies.update(hit.typology for hit in assessment.hits)
        self.assertGreaterEqual(len(typologies), 10)

    def test_credential_session_layer_rules_fire(self):
        cases = {
            "session-cookie-replay-new-context": {
                "session_replay_without_login": True, "new_device": True},
            "session-persists-after-password-reset": {
                "session_active_after_password_reset": True, "geo_mismatch": True},
            "credential-stuffing-known-breach": {
                "credential_known_compromised": True,
                "failed_login_attempts_last_hour": 9},
            "infostealer-reexposure-no-rotation": {
                "infostealer_exposure_reports": 2,
                "credential_not_rotated_since_exposure": True},
            "third-party-credential-privileged-burst": {
                "third_party_integration_access": True,
                "privileged_transactions_last_hour": 25},
        }
        for rule_id, signals in cases.items():
            with self.subTest(rule_id=rule_id):
                result = self.engine.assess({**LEGITIMATE, **signals})
                self.assertIn(rule_id, [hit.rule_id for hit in result.hits])

    def test_credential_session_signals_need_combination(self):
        # Sinal isolado não dispara: replay sem dispositivo novo, exposição
        # única e acesso de terceiro sem rajada ficam abaixo do limiar.
        for signals in (
            {"session_replay_without_login": True},
            {"infostealer_exposure_reports": 1,
             "credential_not_rotated_since_exposure": True},
            {"third_party_integration_access": True,
             "privileged_transactions_last_hour": 2},
            {"credential_known_compromised": True,
             "failed_login_attempts_last_hour": 1},
        ):
            result = self.engine.assess({**LEGITIMATE, **signals})
            self.assertEqual(result.hits, [])

    def test_reports_render(self):
        assessments = self.engine.assess_many([LEGITIMATE])
        self.assertIn("teste-legitimo", to_markdown(assessments))
        self.assertIn('"score"', to_json(assessments))


if __name__ == "__main__":
    unittest.main()
