"""Relatórios de saída em Markdown e JSON."""

from __future__ import annotations

import json

from .engine import Assessment

PARTY_LABELS = {
    "first": "primeira parte",
    "third": "terceira parte",
    "mixed": "combinada",
}


def to_json(assessments: list[Assessment]) -> str:
    return json.dumps(
        [assessment.to_dict() for assessment in assessments],
        ensure_ascii=False,
        indent=2,
    )


def to_markdown(assessments: list[Assessment]) -> str:
    lines = [
        "# Relatório de risco por tipologia de fraude",
        "",
        "> Score heurístico e explicável para triagem defensiva. Não é "
        "probabilidade de fraude nem veredito sobre uma pessoa. Pesos "
        "derivados de participações públicas de tipologias nos relatórios "
        "da Sumsub (fatos com atribuição; ver `docs/tipologias-e-fontes.md`).",
        "",
    ]
    for assessment in assessments:
        lines += [
            f"## Caso `{assessment.event_id}` — score {assessment.score}/100 "
            f"(faixa: {assessment.band})",
            "",
            f"- **Recomendação:** {assessment.recommendation}",
            f"- **Pontos-base:** {assessment.base_points} — {assessment.base_explanation}",
            "",
        ]
        if not assessment.hits:
            lines += ["Nenhuma regra disparou neste caso.", ""]
            continue
        lines += ["| Pontos | Tipologia | Parte | Regra |", "|---:|---|---|---|"]
        for hit in assessment.hits:
            lines.append(
                f"| {hit.points} | {hit.typology} | "
                f"{PARTY_LABELS.get(hit.party, hit.party)} | `{hit.rule_id}` |"
            )
        lines.append("")
        for hit in assessment.hits:
            lines += [
                f"### {hit.typology} (+{hit.points}) — `{hit.rule_id}`",
                "",
                f"- **Por que disparou:** {hit.explanation}",
                f"- **Evidência (sinais do caso):** `{hit.evidence}`",
                f"- **Explicações legítimas possíveis:** {hit.legitimate_explanations}",
                f"- **Fonte:** {hit.source_report} ({hit.source_year}) — {hit.source_url}",
                "",
            ]
    return "\n".join(lines)
