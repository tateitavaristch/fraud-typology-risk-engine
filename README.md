# fraud-typology-risk-engine

Motor de regras e score de risco **explicável** por tipologia de fraude de
identidade, construído a partir das tipologias e participações públicas dos
relatórios da Sumsub e, na camada de credenciais e sessões, de fontes
públicas de defesa (MITRE ATT&CK, CISA/FBI e relatório público sobre os
incidentes brasileiros de 2025 no setor financeiro). Recebe um caso sintético de verificação de identidade
descrito por sinais e devolve score 0–100, faixa de risco, recomendação de
revisão e a explicação regra a regra: qual tipologia cada sinal sugere, peso
aplicado, evidência, explicações legítimas possíveis e fonte do peso.

> **English summary:** An explainable, rule-based identity-fraud risk
> scoring engine. Rules and weights are derived from the public typologies
> and shares published in Sumsub's Identity Fraud Reports, plus a
> credential/session layer grounded in public defensive sources (MITRE
> ATT&CK, CISA/FBI; facts cited with attribution, no report text copied). Input is synthetic
> identity-verification events described by signals; output is a 0–100
> score, risk band, review recommendation, and a rule-by-rule explanation
> with sources. Defensive and educational tool: heuristic weights, no
> detection promise, synthetic data only, human review always.

## O contexto: o que os relatórios da Sumsub mostram

A Sumsub é uma empresa que verifica identidade para outras empresas: quando
você abre conta num banco digital, numa corretora de cripto ou numa casa de
apostas e o aplicativo pede foto do documento e selfie, é uma empresa como
ela que confere se o documento é verdadeiro, se o rosto bate e se a pessoa
está viva. Como ela faz milhões dessas verificações, ela enxerga, do lado
de dentro, como os fraudadores atacam — e publica relatórios anuais com o
que viu. A história que esses relatórios contam:

- **Até 2024, "democratização" da fraude.** A taxa global de fraude de
  identidade mais que dobrou em três anos — de 1,1% (2021) para 2,6% (2024)
  das verificações — porque atacar ficou barato: kits prontos de
  *fraud-as-a-service* colocaram o golpe ao alcance de qualquer um.
  Documentos forjados eram 50% das tentativas e os deepfakes cresceram 4x
  em um ano.
- **Em 2025, a "virada da sofisticação".** A taxa estabilizou num patamar
  alto (2,2%), mas o ataque ficou profissional e combinado: a fraude
  sofisticada cresceu 180%, os ataques em múltiplas etapas (identidade
  sintética + deepfake + engenharia social + manipulação de dispositivo)
  subiram de 10% para 28% de toda a fraude de identidade, e a forja
  documental assistida por IA apareceu do nada — de 0% para 2% dos
  documentos falsos.
- **76% da fraude acontece depois da abertura da conta**, durante o uso
  normal — não no cadastro. Verificar na entrada não basta; é preciso
  monitoramento contínuo.
- **O Brasil é ponto quente de deepfake:** taxa 5x a dos EUA e 10x a da
  Alemanha no início de 2025, pico que o relatório de iGaming associa à
  transição regulatória brasileira das apostas.
- Os setores menos regulados são os mais atacados (mídia online e dating,
  6,3% em 2025; serviços financeiros, 2,7%; cripto, 2,2%), e fraudadores
  preferem atacar entre 4h e 8h da manhã, quando as equipes de compliance
  estão offline.

Dois conceitos organizam o mapa de ataques: **fraude de primeira parte** —
quem se verifica é o próprio fraudador (identidade sintética, deepfake,
abuso de bônus) — e **fraude de terceira parte** — um atacante externo se
passa por uma pessoa real ou invade a conta dela (roubo de identidade,
tomada de conta, teste de cartão).

A síntese completa de cada relatório usado — Identity Fraud Report
2025–2026 e 2024, Crypto Industry Report 2025, iGaming 2025, APAC 2024 e
os guias KYC/AML — está em
[docs/sinteses-sumsub.md](docs/sinteses-sumsub.md).

## O que este repositório faz com isso

Pega esse mapa de tipos de ataque e transforma em um programa simples e
transparente: **24 regras** em YAML versionado
(`src/fraud_typology_risk_engine/rules.yaml`), cada uma citando tipologia,
relatório, ano e URL. O motor recebe um caso inventado (sintético, nenhum
dado real) descrito por sinais — idade de e-mail e telefone, falhas de
prova de vida, similaridade facial, sinais de adulteração no documento,
horário, etapa da jornada — e devolve score de 0 a 100, faixa de risco
(baixo / moderado / alto / crítico), recomendação de revisão e a explicação
de cada ponto, incluindo **explicações legítimas possíveis**. Score alto
significa "merece um humano olhar", nunca "é fraude".

É a taxonomia dos relatórios virando sistema de decisão auditável — o
oposto de caixa-preta: cada regra pode ser lida, contestada e recalibrada
por qualquer pessoa. Os mesmos padrões de regra, evidência e explicação
legítima serão reaproveitados em detecção sobre dados públicos brasileiros
(contratações públicas, método GovHub).

## Glossário curto das tipologias

- **Identidade sintética** (primeira parte, 21% em 2025) — o fraudador
  monta uma pessoa que não existe, misturando dados reais vazados com dados
  inventados. Não há vítima para reclamar. Sinais: e-mail e telefone
  criados há poucos dias, inconsistências nos dados.
- **Deepfake** (primeira parte, 11%) — rosto gerado por IA para passar na
  selfie e na prova de vida. Sinais: falhas repetidas de prova de vida,
  baixa similaridade com a foto do documento.
- **Documento forjado / forja por IA** (50% das tentativas em 2024; forja
  por IA, 2% dos falsos em 2025) — carteira de identidade é o alvo
  principal (72% dos falsos). Sinais: adulteração digital, metadados
  inconsistentes.
- **Roubo de identidade** (terceira parte, 28% — a maior) — atacante usa
  documento real de uma vítima para abrir contas em nome dela. Sinal:
  mesmo documento em muitas tentativas distintas.
- **Tomada de conta (ATO)** (terceira parte, 19%; +250% em 2024) — invasão
  de conta existente com senha vazada. Sinais: dispositivo novo,
  redefinições repetidas de senha, geografia incompatível, tudo junto.
- **Teste de cartão** (terceira parte, 17%) — compras minúsculas em rajada
  para descobrir quais cartões roubados ainda funcionam.
- **Engenharia social** (terceira parte, 16%) — o golpista manipula a
  própria vítima, como no golpe do falso funcionário do banco. Sinal:
  sessão de acesso remoto ativa durante a operação.
- **Bots** (terceira parte, 12%) — cadastros e logins automatizados em
  velocidade impossível para um humano, muitas vezes de emuladores.
- **Mula de dinheiro** (primeira parte, 11%) — conta real emprestada para
  receber e repassar dinheiro criminoso. Sinal: conta nova com depósito e
  saque em minutos.
- **Abuso de chargeback** (16%), **fraude de aplicação** (14%), **abuso de
  bônus / multi-conta** (iGaming) e **rede fraudulenta** (4% em 2024)
  completam o mapa dos relatórios Sumsub.
- **Sequestro de sessão / replay de cookie** (terceira parte) — infostealer
  ou proxy de phishing copia o cookie de uma sessão já autenticada e o
  atacante o reutiliza em outro dispositivo, sem senha e sem novo MFA.
  Sinais: sessão reaparece sem evento de login, em dispositivo novo;
  sessão antiga ativa após troca de senha (trocar a senha não revoga o
  cookie copiado).
- **Credential stuffing** (terceira parte) — pares usuário/senha de
  vazamentos de outros serviços testados em massa, explorando reutilização
  de senha. Sinais: credencial em corpus de vazamento conhecido + rajada
  de falhas de login.
- **Reexposição por infostealer** (terceira parte) — conta/dispositivo
  aparece repetidamente em registros de exposição por malware ladrão de
  credenciais e a senha não foi rotacionada; a reinfecção mantém o
  material válido circulando.
- **Abuso de credencial de terceiro/integração** (terceira parte) —
  acesso legítimo de fornecedor ou integrador usado fora do padrão, como
  nos incidentes brasileiros de 2025 em que credenciais de terceiros
  moveram recursos pelo Pix sem quebrar a infraestrutura de pagamentos.
  Sinal: acesso de integração executando rajada de transações
  privilegiadas. O glossário completo, com exemplo de ataque e de
  detecção de cada tipologia, está em
  [docs/sinteses-sumsub.md](docs/sinteses-sumsub.md#2-glossário-das-tipologias).

## Como o motor pontua

- **Prior por setor:** todo caso começa com a taxa pública de fraude do
  setor convertida em pontos (taxa × 2). Serviços financeiros 2,7% → 5
  pontos; mídia/dating 6,3% → 13; cripto 2,2% → 4; iGaming 1,39% → 3.
- **Pontos das regras:** heurísticos e declarados como tal. Tipologias com
  maior participação e sinais mais específicos valem mais (deepfake e ATO,
  20); sinais comportamentais fracos valem pouco (horário e etapa da
  jornada, 6) e nunca decidem sozinhos. Não é probabilidade calibrada — o
  score serve para ordenar uma fila de revisão humana.
- **Bônus de ataque combinado (+10):** quando 3+ tipologias distintas
  disparam no mesmo caso. É a tradução direta da "virada da sofisticação":
  ataques em múltiplas etapas foram de 10% para 28% da fraude.

O mapa regra a regra, com a derivação dos pesos, está em
[docs/tipologias-e-fontes.md](docs/tipologias-e-fontes.md).

## Dois exemplos narrados

**Caso legítimo típico — score 5/100, baixo.** Uma pessoa abre conta num
serviço financeiro às 18h, horário típico de usuário legítimo. E-mail e
telefone têm 900 dias, documento sem sinais de adulteração, prova de vida
aprovada de primeira com similaridade facial de 0,95, uma única tentativa,
dispositivo conhecido. O motor soma só os 5 pontos-base do setor e nenhuma
regra dispara. É o esperado para a imensa maioria dos casos: com taxa de
fraude de 2,7% no setor, 97,3% das verificações são legítimas.

**Ataque combinado sintético + deepfake — score 93/100, crítico.** Às 5h da
manhã, alguém tenta abrir conta com e-mail e telefone criados ontem, duas
inconsistências nos dados de identidade, documento com dois sinais de
forja assistida por IA, duas falhas de prova de vida e similaridade facial
de apenas 0,5:

| Passo | Pontos |
|---|---|
| Pontos-base do setor (serviços financeiros) | +5 |
| E-mail e telefone novos → identidade sintética | +18 |
| Inconsistências de dados → identidade sintética | +14 |
| Falhas de prova de vida + rosto que não bate → deepfake | +20 |
| Sinais de forja por IA no documento | +20 |
| Conta nova ativa entre 4h e 8h → sinal comportamental | +6 |
| Três tipologias distintas → bônus de ataque combinado | +10 |
| **Total** | **93/100, crítico** |

Nenhum sinal sozinho condenaria o caso; é a **combinação** que conta a
história — exatamente o padrão que o relatório 2025–2026 diz estar
crescendo. E cada ponto vem explicado, com a fonte e com a explicação
legítima possível (câmera ruim, iluminação, troca recente de número).

## Como rodar

Requer Python 3.10+ e PyYAML.

```bash
pip install -e .            # ou: pip install pyyaml e use PYTHONPATH=src
python examples/generate_examples.py   # gera 41 casos sintéticos (seed fixa)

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
examples/      # gerador determinístico + 41 casos sintéticos (JSON/CSV)
tests/         # testes automatizados de regras, score e relatórios
docs/          # sínteses dos relatórios, mapa de tipologias e fontes
```

## Limites declarados

- **Ferramenta defensiva e educacional.** Nenhuma função ajuda a cometer
  fraude, forjar documento, gerar deepfake ou burlar verificação.
- **Sem promessa de detecção.** Pesos heurísticos derivados de participações
  públicas; o score não é probabilidade de fraude nem veredito sobre uma
  pessoa. Uso real exige validação com dados próprios, medição de falso
  positivo/negativo e revisão humana. O motor não analisa documento, rosto
  ou transação de verdade: recebe sinais já extraídos por outros sistemas
  (ou inventados, nos exemplos) e aplica regras.
- **Viés de amostra de um fornecedor.** Os números vêm da base de
  verificações da Sumsub — clientes, setores e países onde ela opera, e as
  tentativas que os sistemas dela detectaram. Não são estatísticas
  nacionais nem do mercado inteiro, e relatório de fornecedor é também
  material comercial: as teses ("democratização", "sofisticação") são
  enquadramentos dela. Participação numa tipologia não é probabilidade de
  um caso específico ser fraudulento.
- **Só dados sintéticos.** Nenhum dado pessoal real entra ou sai daqui; os
  exemplos são gerados com seed fixa. Dados sintéticos provam
  funcionamento, não eficácia contra fraudadores reais.
- **Atribuição.** Fatos e números são citados com fonte, ano e link (ver
  [docs/sinteses-sumsub.md](docs/sinteses-sumsub.md) e
  [docs/tipologias-e-fontes.md](docs/tipologias-e-fontes.md)); textos,
  gráficos e imagens não são copiados. Os dados Sumsub vêm de páginas
  públicas; a camada de credenciais e sessões se apoia em MITRE ATT&CK,
  alerta público CISA/FBI e relatório público sobre o caso C&M Software.
  Este projeto não é afiliado a nenhuma dessas organizações.
- Sinais comportamentais fracos (horário, etapa da jornada) têm peso baixo e
  nunca devem decidir sozinhos — descrevem também trabalhador noturno e
  família dividindo rede. O relatório sempre lista explicações legítimas
  possíveis para cada regra disparada: o desenho é triagem com humano no
  circuito, nunca bloqueio automático.

## Licença

MIT — ver [LICENSE](LICENSE).
