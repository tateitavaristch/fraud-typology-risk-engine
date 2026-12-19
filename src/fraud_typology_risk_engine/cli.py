"""CLI simples: pontua casos sintéticos em JSON ou CSV."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

from .engine import RiskEngine
from .report import to_json, to_markdown


def _coerce(value: str) -> Any:
    lowered = value.strip().lower()
    if lowered in {"true", "false"}:
        return lowered == "true"
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


def load_events(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return [data]
        return list(data)
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8", newline="") as handle:
            return [
                {key: _coerce(value) for key, value in row.items() if value != ""}
                for row in csv.DictReader(handle)
            ]
    raise ValueError(f"Formato não suportado: {path.suffix}. Use .json ou .csv.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fraud-typology-risk-engine",
        description=(
            "Score de risco explicável por tipologia de fraude, a partir de "
            "sinais de casos sintéticos de verificação de identidade."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    score_parser = subparsers.add_parser("score", help="Pontua casos de um arquivo JSON/CSV.")
    score_parser.add_argument("input", type=Path, help="Arquivo .json ou .csv com os casos.")
    score_parser.add_argument(
        "--format", choices=["markdown", "json"], default="markdown",
        help="Formato do relatório (padrão: markdown).",
    )
    score_parser.add_argument(
        "--rules", type=Path, default=None,
        help="Arquivo YAML de regras alternativo (padrão: regras do pacote).",
    )
    score_parser.add_argument(
        "--output", type=Path, default=None,
        help="Grava o relatório neste arquivo em vez de imprimir.",
    )

    rules_parser = subparsers.add_parser("rules", help="Lista as regras e suas fontes.")
    rules_parser.add_argument("--rules", type=Path, default=None)

    args = parser.parse_args(argv)
    engine = RiskEngine(args.rules) if args.rules else RiskEngine()

    if args.command == "rules":
        for rule in engine.rules:
            print(
                f"{rule['id']}: {rule['typology']} (+{rule['points']}) — "
                f"{rule['source_report']} ({rule['source_year']}) {rule['source_url']}"
            )
        return 0

    events = load_events(args.input)
    assessments = engine.assess_many(events)
    output = to_json(assessments) if args.format == "json" else to_markdown(assessments)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
        print(f"Relatório gravado em {args.output} ({len(assessments)} caso(s)).")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
