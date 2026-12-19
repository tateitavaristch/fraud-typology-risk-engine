"""Gera os casos sintéticos de exemplo (seed fixa, nenhum dado real).

Uso: python examples/generate_examples.py
Saídas: examples/cases.json (41 casos) e examples/cases.csv (mesmos casos).
"""

from __future__ import annotations

import csv
import json
import random
from pathlib import Path

HERE = Path(__file__).parent

BASE = {
    "sector": "financial_services",
    "country": "BR",
    "document_type": "id_card",
    "journey_stage": "onboarding",
    "hour": 18,
    "attempts_last_hour": 1,
    "attempts_last_day": 1,
    "device_emulator": False,
    "device_fingerprint_reused_count": 1,
    "ip_shared_accounts": 1,
    "document_ai_forgery_signals": 0,
    "document_tampering_signals": 0,
    "liveness_failures": 0,
    "face_match_score": 0.95,
    "email_age_days": 900,
    "phone_age_days": 900,
    "account_age_days": 400,
    "deposit_withdrawal_minutes": 10080,
    "bonus_claims": 0,
    "chargebacks": 0,
    "password_resets_last_day": 0,
    "small_transactions_last_hour": 0,
    "transactions_last_hour": 1,
    "new_device": False,
    "geo_mismatch": False,
    "identity_data_inconsistencies": 0,
    "application_inconsistencies": 0,
    "remote_access_session": False,
    "document_reused_attempts": 1,
    "session_replay_without_login": False,
    "session_active_after_password_reset": False,
    "credential_known_compromised": False,
    "failed_login_attempts_last_hour": 0,
    "infostealer_exposure_reports": 0,
    "credential_not_rotated_since_exposure": False,
    "third_party_integration_access": False,
    "privileged_transactions_last_hour": 0,
}

# Cenários nomeados: cada um exercita tipologias documentadas nos relatórios.
SCENARIOS: list[tuple[str, dict]] = [
    ("legitimo-tipico", {}),
    ("legitimo-viagem", {"new_device": True, "geo_mismatch": True, "hour": 22}),
    ("legitimo-troca-contatos", {"email_age_days": 3, "phone_age_days": 120}),
    ("identidade-sintetica", {"email_age_days": 2, "phone_age_days": 1,
                               "identity_data_inconsistencies": 3, "account_age_days": 1}),
    ("deepfake-liveness", {"liveness_failures": 3, "face_match_score": 0.42,
                            "document_ai_forgery_signals": 1}),
    ("documento-forjado-ia", {"document_ai_forgery_signals": 3,
                               "document_tampering_signals": 2}),
    ("documento-adulterado", {"document_tampering_signals": 3}),
    ("tomada-de-conta", {"new_device": True, "password_resets_last_day": 3,
                          "geo_mismatch": True, "hour": 3}),
    ("teste-de-cartao", {"small_transactions_last_hour": 12, "journey_stage": "transaction"}),
    ("bot-emulador", {"attempts_last_hour": 60, "attempts_last_day": 200,
                       "device_emulator": True}),
    ("mula-entra-sai", {"account_age_days": 2, "deposit_withdrawal_minutes": 25,
                         "journey_stage": "withdrawal", "sector": "crypto"}),
    ("abuso-bonus-igaming", {"sector": "igaming", "bonus_claims": 6,
                              "ip_shared_accounts": 5, "hour": 5, "account_age_days": 3,
                              "journey_stage": "deposit", "attempts_last_day": 8}),
    ("chargeback-repetido", {"chargebacks": 3, "sector": "online_media_dating"}),
    ("fraude-aplicacao", {"application_inconsistencies": 3,
                           "identity_data_inconsistencies": 1}),
    ("engenharia-social-remoto", {"remote_access_session": True,
                                   "journey_stage": "transaction", "hour": 14}),
    ("roubo-identidade-reuso", {"document_reused_attempts": 5, "attempts_last_day": 6}),
    ("pos-kyc-pico", {"account_age_days": 720, "transactions_last_hour": 18,
                       "journey_stage": "transaction"}),
    ("rede-infraestrutura", {"device_fingerprint_reused_count": 9,
                              "ip_shared_accounts": 7}),
    ("ataque-combinado-sintetico-deepfake",
     {"email_age_days": 1, "phone_age_days": 1, "identity_data_inconsistencies": 2,
      "liveness_failures": 2, "face_match_score": 0.5,
      "document_ai_forgery_signals": 2, "account_age_days": 0, "hour": 5}),
    ("sequestro-de-sessao", {"session_replay_without_login": True,
                             "new_device": True, "geo_mismatch": True,
                             "journey_stage": "transaction", "hour": 2}),
    ("sessao-persiste-pos-reset", {"session_active_after_password_reset": True,
                                   "geo_mismatch": True, "password_resets_last_day": 1,
                                   "journey_stage": "transaction"}),
    ("credential-stuffing", {"credential_known_compromised": True,
                             "failed_login_attempts_last_hour": 14,
                             "attempts_last_hour": 30, "journey_stage": "login"}),
    ("reexposicao-infostealer", {"infostealer_exposure_reports": 3,
                                 "credential_not_rotated_since_exposure": True,
                                 "journey_stage": "login"}),
    ("abuso-credencial-terceiro", {"third_party_integration_access": True,
                                   "privileged_transactions_last_hour": 42,
                                   "transactions_last_hour": 42,
                                   "journey_stage": "transaction", "hour": 4}),
    ("ataque-combinado-ato-cartao",
     {"new_device": True, "password_resets_last_day": 2, "geo_mismatch": True,
      "small_transactions_last_hour": 8, "transactions_last_hour": 12,
      "journey_stage": "transaction"}),
]


def main() -> None:
    cases = []
    for name, overrides in SCENARIOS:
        case = {**BASE, **overrides, "event_id": f"exemplo-{name}"}
        cases.append(case)

    rng = random.Random(20261219)
    sectors = ["financial_services", "crypto", "igaming",
               "online_media_dating", "professional_services", "video_games"]
    for index in range(16):
        case = {
            **BASE,
            "event_id": f"sintetico-{index + 1:02d}",
            "sector": rng.choice(sectors),
            "hour": rng.randint(0, 23),
            "attempts_last_hour": rng.choice([1, 1, 2, 3, 8, 25]),
            "attempts_last_day": rng.choice([1, 2, 4, 9]),
            "email_age_days": rng.choice([1, 5, 40, 400, 1500]),
            "phone_age_days": rng.choice([1, 9, 90, 800]),
            "account_age_days": rng.choice([0, 3, 20, 200, 900]),
            "liveness_failures": rng.choice([0, 0, 1, 3]),
            "face_match_score": round(rng.uniform(0.35, 0.99), 2),
            "document_ai_forgery_signals": rng.choice([0, 0, 1, 2]),
            "document_tampering_signals": rng.choice([0, 0, 1, 3]),
            "chargebacks": rng.choice([0, 0, 1, 2]),
            "bonus_claims": rng.choice([0, 1, 4]),
            "ip_shared_accounts": rng.choice([1, 1, 3, 6]),
            "device_emulator": rng.random() < 0.15,
            "new_device": rng.random() < 0.3,
            "geo_mismatch": rng.random() < 0.2,
        }
        cases.append(case)

    (HERE / "cases.json").write_text(
        json.dumps(cases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    fieldnames = list(cases[0].keys())
    with (HERE / "cases.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cases)
    print(f"{len(cases)} casos sintéticos gerados em examples/cases.json e cases.csv")


if __name__ == "__main__":
    main()
