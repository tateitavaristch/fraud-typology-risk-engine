# Tipologias e fontes

Mapa das tipologias usadas pelo motor, com os dados públicos que
fundamentam cada regra. **Regra de uso:** só entra número com fonte citada;
fatos e números são citados com atribuição e link, sem copiar textos,
gráficos ou imagens dos relatórios. Os dados são da base de verificações da
própria Sumsub — não são estatísticas nacionais nem do mercado inteiro.

## Relatórios-base (páginas públicas oficiais)

| Relatório | Ano | URL oficial | O que fundamenta aqui |
|---|---|---|---|
| Identity Fraud Report 2025–2026 | 2025 | https://sumsub.com/fraud-report-2025/ | Taxonomia primeira × terceira parte, pesos, priors por setor, bônus multi-etapas |
| Identity Fraud Report 2024 | 2024 | https://sumsub.com/fraud-report-2024/ | Documento forjado 50%, fraude pós-KYC 76%, redes fraudulentas |
| State of Identity Verification in the iGaming Industry | 2025 | https://sumsub.com/igaming-report-2025/ | Abuso de bônus, horário de ataque, etapa de depósito, prior iGaming |
| Crypto Fraud and AML/CTF Compliance Guide | — | https://sumsub.com/blog/crypto-aml-guide/ | Red flags de monitoramento (mula, entra/sai rápido) |
| Crypto Transaction Monitoring Guide | — | https://sumsub.com/blog/how-to-handle-transaction-monitoring/ | Red flags FATF citadas: mesmo IP/dispositivo em várias contas |

## Dados públicos usados

- Taxa global de fraude de identidade: 2,2% das verificações em 2025
  (2,6% em 2024; 2,0% em 2023) — prior padrão do motor.
- Setores em 2025: mídia online/dating 6,3%; serviços financeiros 2,7%;
  cripto 2,2%; serviços profissionais 1,6%; videogames 1,6% — priors por setor.
- iGaming: fraude de identidade de 0,70% (2023) para 1,39% (início de 2025).
- Fraude de primeira parte: identidade sintética 21%, abuso de chargeback
  16%, fraude de aplicação 14%, deepfakes 11%, mulas de dinheiro 11%.
- Fraude de terceira parte: roubo de identidade 28%, tomada de conta 19%,
  teste de cartão 17%, engenharia social 16%, ataques de bots 12%.
- Ataques em múltiplas etapas: de 10% (2024) para 28% (2025) de toda a
  fraude de identidade; fraude sofisticada +180% ano a ano — bônus de
  múltiplas tipologias.
- Documentos falsificados: carteira de identidade 72%, passaporte 13%,
  carteira de motorista 10%. Forja assistida por IA: de 0% para 2% dos
  documentos falsos em 2025.
- 2024: documentos forjados 50% das tentativas; deepfakes 7% (crescimento
  4x); tomadas de conta +250%; 76% da fraude depois do KYC; redes
  fraudulentas 4%.
- iGaming: depósito é a etapa mais atacada (41,9% dos operadores); abuso de
  bônus citado por 63,8%; fraudadores preferem 4h–8h, usuários legítimos
  registram-se por volta das 18h; Brasil com taxa de deepfake 5x a dos EUA
  e 10x a da Alemanha em Q1/2025.

## Como os pesos foram derivados (e o que eles não são)

Os pontos de cada regra são **heurísticos e transparentes**: tipologias com
maior participação pública e sinais mais específicos recebem mais pontos;
sinais comportamentais fracos (horário, etapa) recebem poucos. O prior por
setor é a taxa pública do setor multiplicada por 2. Nada disso é
probabilidade calibrada: sem dados rotulados próprios, qualquer número
seria falsa precisão. O score serve para **ordenar uma fila de revisão
humana** e explicar por que um caso merece olhar — nunca para bloquear
automaticamente uma pessoa.

## Ponte com a frente GovHub

A mesma arquitetura — regras YAML versionadas, score explicável, evidência
por sinal, explicações legítimas declaradas — será reaproveitada no projeto
`contratacoes-sinais` (sinais de anomalia em contratações públicas a partir
de dados abertos federais, no espírito do método GovHub de cruzamento por
chaves conformadas). Tipologias de primeira parte têm análogo público em
fornecedor de fachada e identidade empresarial sintética, sempre como
hipótese de sinal, nunca como conclusão.

## Limites

- Só dados públicos e sintéticos; nenhum dado pessoal real.
- Ângulo exclusivamente defensivo e educacional; nenhuma função ajuda a
  cometer fraude, forjar documento, gerar deepfake ou burlar verificação.
- Sem promessa de detecção: uso real exige validação com dados próprios,
  medição de falso positivo/negativo e revisão humana.
- Dados-fonte pertencem à Sumsub e foram obtidos de páginas públicas;
  este projeto não é afiliado à Sumsub.
