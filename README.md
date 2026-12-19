# fraud-typology-risk-engine

Motor de regras e score de risco **explicável** por tipologia de fraude de
identidade, construído a partir das tipologias e participações públicas dos
relatórios da Sumsub. Recebe um caso sintético de verificação de identidade
descrito por sinais e devolve score 0–100, faixa de risco, recomendação de
revisão e a explicação regra a regra: qual tipologia cada sinal sugere, peso
aplicado, evidência, explicações legítimas possíveis e fonte do peso.

> **English summary:** An explainable, rule-based identity-fraud risk
> scoring engine. Rules and weights are derived from the public typologies
> and shares published in Sumsub's Identity Fraud Reports (facts cited with
> attribution; no report text or graphics copied). Input is synthetic
> identity-verification events described by signals; output is a 0–100
> score, risk band, review recommendation, and a rule-by-rule explanation
> with sources. Defensive and educational tool: heuristic weights, no
> detection promise, synthetic data only, human review always.

## O que este projeto prova

Transformar taxonomia de fraude documentada em sistema de decisão auditável
— o oposto de caixa-preta. Cada regra vive em YAML versionado
(`src/fraud_typology_risk_engine/rules.yaml`), cita relatório, ano e URL, e
pode ser lida, contestada e recalibrada por qualquer pessoa. É a espinha
dorsal de uma série de ferramentas defensivas: os mesmos padrões de regra,
evidência e explicação legítima serão reaproveitados em detecção sobre dados
públicos brasileiros (contratações públicas, método GovHub).

## Como rodar

Requer Python 3.10+ e PyYAML.

```bash
pip install -e .            # ou: pip install pyyaml e use PYTHONPATH=src
python examples/generate_examples.py   # gera 36 casos sintéticos (seed fixa)

fraud-typology-risk-engine score examples/cases.json
fraud-typology-risk-engine score examples/cases.csv --format json
fraud-typology-risk-engine rules       # lista regras e fontes
```

Sem instalar:

```bash
PYTHONPATH=src python -m fraud_typology_risk_engine score examples/cases.json
```

Como biblioteca:

```python
from fraud_typology_risk_engine import RiskEngine

engine = RiskEngine()
result = engine.assess({
    "event_id": "caso-1",
    "sector": "crypto",
    "email_age_days": 2,
    "phone_age_days": 1,
    "liveness_failures": 3,
    "face_match_score": 0.42,
})
print(result.score, result.band)
for hit in result.hits:
    print(hit.typology, hit.points, hit.source_url)
```

## Testes

```bash
python -m unittest discover -s tests -v   # sem dependências além do PyYAML
pytest                                    # se preferir
```

## Estrutura

```
src/fraud_typology_risk_engine/
  engine.py    # motor de regras e score
  rules.yaml   # regras versionadas, cada uma com tipologia e fonte
  report.py    # relatório Markdown/JSON
  cli.py       # CLI (score, rules)
examples/      # gerador determinístico + 36 casos sintéticos (JSON/CSV)
tests/         # testes automatizados de regras, score e relatórios
docs/          # mapa de tipologias, dados públicos e fontes
```

## Limites declarados

- **Ferramenta defensiva e educacional.** Nenhuma função ajuda a cometer
  fraude, forjar documento, gerar deepfake ou burlar verificação.
- **Sem promessa de detecção.** Pesos heurísticos derivados de participações
  públicas; o score não é probabilidade de fraude nem veredito sobre uma
  pessoa. Uso real exige validação com dados próprios, medição de falso
  positivo/negativo e revisão humana.
- **Só dados sintéticos.** Nenhum dado pessoal real entra ou sai daqui; os
  exemplos são gerados com seed fixa.
- **Atribuição.** Fatos e números dos relatórios Sumsub são citados com
  fonte, ano e link (ver `docs/tipologias-e-fontes.md`); textos, gráficos e
  imagens não são copiados. Dados-fonte pertencem à Sumsub e vêm de páginas
  públicas. Este projeto não é afiliado à Sumsub.
- Sinais comportamentais fracos (horário, etapa da jornada) têm peso baixo e
  nunca devem decidir sozinhos — o relatório sempre lista explicações
  legítimas possíveis para cada regra disparada.

## Licença

MIT — ver [LICENSE](LICENSE).
