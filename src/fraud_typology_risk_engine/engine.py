"""Motor de regras e score de risco explicável por tipologia de fraude.

Recebe um caso sintético de verificação de identidade descrito por sinais
e devolve score 0-100, faixa de risco, recomendação de revisão e a
explicação regra a regra: qual tipologia cada sinal sugere, peso aplicado
e fonte pública do peso.

Limites declarados: ferramenta defensiva e educacional. Os pesos são
heurísticos, derivados de participações públicas de tipologias nos
relatórios públicos (Sumsub e fontes públicas de defesa); o score NÃO é probabilidade de fraude e nunca deve
ser usado como veredito automático sobre uma pessoa.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

DEFAULT_RULES_PATH = Path(__file__).with_name("rules.yaml")

OPERATORS = {
    "eq": lambda actual, expected: actual == expected,
    "ne": lambda actual, expected: actual != expected,
    "gt": lambda actual, expected: actual > expected,
    "gte": lambda actual, expected: actual >= expected,
    "lt": lambda actual, expected: actual < expected,
    "lte": lambda actual, expected: actual <= expected,
    "in": lambda actual, expected: actual in expected,
}

BANDS = [
    (75, "critico", "Revisão manual prioritária antes de qualquer aprovação."),
    (50, "alto", "Revisão manual e verificação adicional (step-up)."),
    (25, "moderado", "Monitorar e considerar verificação adicional leve."),
    (0, "baixo", "Sem sinais relevantes; fluxo normal com monitoramento."),
]


@dataclass
class RuleHit:
    rule_id: str
    typology: str
    party: str
    points: int
    explanation: str
    legitimate_explanations: str
    source_report: str
    source_year: int
    source_url: str
    evidence: dict[str, Any] = field(default_factory=dict)


@dataclass
class Assessment:
    event_id: str
    score: int
    band: str
    recommendation: str
    base_points: int
    base_explanation: str
    hits: list[RuleHit] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "event_id": self.event_id,
            "score": self.score,
            "band": self.band,
            "recommendation": self.recommendation,
            "base_points": self.base_points,
            "base_explanation": self.base_explanation,
            "hits": [
                {
                    "rule_id": hit.rule_id,
                    "typology": hit.typology,
                    "party": hit.party,
                    "points": hit.points,
                    "explanation": hit.explanation,
                    "legitimate_explanations": hit.legitimate_explanations,
                    "evidence": hit.evidence,
                    "source": {
                        "report": hit.source_report,
                        "year": hit.source_year,
                        "url": hit.source_url,
                    },
                }
                for hit in self.hits
            ],
            "disclaimer": (
                "Score heurístico e explicável para triagem defensiva. "
                "Não é probabilidade de fraude nem veredito sobre uma pessoa."
            ),
        }


class RiskEngine:
    """Motor de regras carregado de YAML versionado e auditável."""

    def __init__(self, rules_path: str | Path = DEFAULT_RULES_PATH) -> None:
        with open(rules_path, encoding="utf-8") as handle:
            config = yaml.safe_load(handle)
        self.sector_priors: dict[str, dict[str, Any]] = config.get("sector_priors", {})
        self.default_prior: dict[str, Any] = config["default_prior"]
        self.multi_typology_bonus: dict[str, Any] = config.get("multi_typology_bonus", {})
        self.rules: list[dict[str, Any]] = config["rules"]
        self._validate()

    def _validate(self) -> None:
        seen: set[str] = set()
        for rule in self.rules:
            rule_id = rule["id"]
            if rule_id in seen:
                raise ValueError(f"Regra duplicada: {rule_id}")
            seen.add(rule_id)
            for key in ("typology", "points", "conditions", "source_report", "source_url"):
                if key not in rule:
                    raise ValueError(f"Regra {rule_id} sem campo obrigatório: {key}")
            for condition in rule["conditions"]:
                if condition["op"] not in OPERATORS:
                    raise ValueError(
                        f"Regra {rule_id} usa operador desconhecido: {condition['op']}"
                    )

    def _base_points(self, event: dict[str, Any]) -> tuple[int, str]:
        sector = event.get("sector")
        prior = self.sector_priors.get(sector, self.default_prior)
        rate = float(prior["rate_percent"])
        points = round(rate * 2)
        label = sector if sector in self.sector_priors else "global (setor sem taxa pública mapeada)"
        explanation = (
            f"Prior do setor {label}: taxa pública de fraude de identidade de "
            f"{rate}% ({prior['source']}) convertida em {points} pontos-base. "
            "Taxa da base de verificações da Sumsub, não estatística nacional."
        )
        return points, explanation

    @staticmethod
    def _condition_matches(event: dict[str, Any], condition: dict[str, Any]) -> bool:
        field_name = condition["field"]
        if field_name not in event or event[field_name] is None:
            return False
        return bool(OPERATORS[condition["op"]](event[field_name], condition["value"]))

    def assess(self, event: dict[str, Any]) -> Assessment:
        """Avalia um caso sintético e devolve score com explicação completa."""
        base_points, base_explanation = self._base_points(event)
        hits: list[RuleHit] = []

        for rule in self.rules:
            conditions = rule["conditions"]
            if all(self._condition_matches(event, condition) for condition in conditions):
                evidence = {
                    condition["field"]: event[condition["field"]]
                    for condition in conditions
                }
                hits.append(
                    RuleHit(
                        rule_id=rule["id"],
                        typology=rule["typology"],
                        party=rule.get("party", ""),
                        points=int(rule["points"]),
                        explanation=rule["explanation"],
                        legitimate_explanations=rule.get("legitimate_explanations", ""),
                        source_report=rule["source_report"],
                        source_year=int(rule["source_year"]),
                        source_url=rule["source_url"],
                        evidence=evidence,
                    )
                )

        bonus = self.multi_typology_bonus
        distinct_typologies = {hit.typology for hit in hits}
        if bonus and len(distinct_typologies) >= int(bonus["min_distinct_typologies"]):
            hits.append(
                RuleHit(
                    rule_id="multi-typology-bonus",
                    typology=bonus["typology"],
                    party="mixed",
                    points=int(bonus["points"]),
                    explanation=bonus["explanation"],
                    legitimate_explanations=(
                        "Combinação de sinais pode ter causas legítimas independentes; "
                        "revisar o caso inteiro, não só o score."
                    ),
                    source_report=bonus["source_report"],
                    source_year=int(bonus["source_year"]),
                    source_url=bonus["source_url"],
                    evidence={"distinct_typologies": sorted(distinct_typologies)},
                )
            )

        raw_score = base_points + sum(hit.points for hit in hits)
        score = max(0, min(100, raw_score))
        band, recommendation = next(
            (name, text) for threshold, name, text in BANDS if score >= threshold
        )
        return Assessment(
            event_id=str(event.get("event_id", "sem-id")),
            score=score,
            band=band,
            recommendation=recommendation,
            base_points=base_points,
            base_explanation=base_explanation,
            hits=hits,
        )

    def assess_many(self, events: list[dict[str, Any]]) -> list[Assessment]:
        return [self.assess(event) for event in events]
