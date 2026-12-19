# Sínteses dos relatórios Sumsub — e como eles viraram o `fraud-typology-risk-engine`

Síntese, em português, dos relatórios públicos da Sumsub que fundamentam as
regras deste repositório — o que cada relatório mede, os achados principais,
um glossário das tipologias e como elas viraram regras e pesos. Para a
versão curta, ver o [README](../README.md); para o mapa regra a regra com
fontes, ver [tipologias-e-fontes.md](tipologias-e-fontes.md).

**Regra de uso:** só dados públicos das páginas oficiais da Sumsub, com atribuição e link. Nenhum material atrás de cadastro foi baixado; nenhum texto ou gráfico foi copiado. Os números são da base de verificações da própria Sumsub — não são estatísticas nacionais nem do mercado inteiro. Este projeto não é afiliado à Sumsub.

---

## 0. A ideia em um parágrafo

A Sumsub é uma empresa que verifica identidade para outras empresas: quando você abre conta num banco digital, numa corretora de cripto ou numa casa de apostas e o aplicativo pede foto do documento e selfie, é uma empresa como ela que confere se o documento é verdadeiro, se o rosto bate e se a pessoa está viva. Como ela faz milhões dessas verificações, ela enxerga, do lado de dentro, como os fraudadores atacam — e publica relatórios anuais com o que viu. Nosso repositório pega o **mapa de tipos de ataque** desses relatórios e transforma em um programa simples e transparente: ele recebe um caso descrito por sinais (idade do e-mail, falhas de prova de vida, horário, comportamento) e devolve um **score de risco de 0 a 100 com a explicação de cada ponto**. Não é um detector de verdade — é a taxonomia dos relatórios virando código auditável, com dados inventados (sintéticos). É isso que o repositório prova.

Dois conceitos organizam tudo:

- **Fraude de primeira parte:** quem está se verificando **é** o fraudador. Ele cria uma identidade falsa, usa deepfake, abusa de bônus. A "vítima" é a empresa.
- **Fraude de terceira parte:** um atacante externo **se passa por uma pessoa real** ou invade a conta dela. A vítima é o usuário legítimo (e a empresa, em seguida).

---

## 1. Síntese de cada relatório

### 1.1 Identity Fraud Report 2025–2026 (lançado em 25/11/2025)

- **O que mede:** fraude de identidade nas verificações da Sumsub — quantas tentativas eram fraudulentas, de que tipo, em que setor, região e país.
- **Base:** milhões de verificações e mais de **4 milhões de tentativas de fraude** analisadas entre 2024 e 2025, mais pesquisa com 300+ profissionais de risco e 1.200+ usuários finais. Fonte: https://sumsub.com/fraud-report-2025/ e resumo oficial https://sumsub.com/newsroom/sumsubs-annual-report-fraud-shifts-to-complex-multi-step-schemes-in-2025-agentic-ai-scams-poised-to-surge-in-2026/
- **Achados principais:**
  - A taxa global de fraude de identidade **caiu de 2,6% (2024) para 2,2% (2025)** das verificações — mas continua acima dos 2,0% de 2023. Ou seja: estabilizou num patamar alto.
  - A tese do relatório é a **"virada da sofisticação"**: a fraude sofisticada cresceu **180%** em um ano, e os ataques em **múltiplas etapas** (combinando identidade sintética + deepfake + engenharia social + manipulação de dispositivo) subiram de **10% para 28%** de toda a fraude de identidade. Menos ataques amadores, mais operações profissionais.
  - **Forja documental assistida por IA** apareceu do nada: de **0% para 2%** dos documentos falsos em 2025. É 1 em cada 50 documentos forjados já gerado com ajuda de IA generativa.
  - Setores mais atacados em 2025: **mídia online e dating 6,3%**, serviços financeiros 2,7%, cripto 2,2%, serviços profissionais 1,6%, videogames 1,6%.
  - **Primeira parte** (o fraudador se verifica): identidade sintética **21%**, abuso de chargeback 16%, fraude de aplicação 14%, deepfakes 11%, mulas de dinheiro 11%.
  - **Terceira parte** (atacante externo): roubo de identidade **28%**, tomada de conta (ATO) 19%, teste de cartão 17%, engenharia social 16%, ataques de bots 12%.
  - Documento mais forjado: **carteira de identidade, 72%** dos documentos falsos; passaporte 13%, carteira de motorista 10%.
  - Regiões: fraude caiu na Europa (−14,6%) e na América do Norte (−5,5%) e subiu no Oriente Médio (+19,8%), APAC (+16,4%), América Latina e Caribe (+13,3%) e África (+9,3%). Argentina teve a maior taxa da América Latina, 3,8%; EUA, 1,4%.
  - Pesquisa: 40% das empresas e 52% dos usuários disseram ter sido vítimas de fraude em 2025; 75% acreditam que a fraude será cada vez mais movida por IA.
- **O que muda vs. o ano anterior:** em 2024 a palavra era "democratização" (qualquer um frauda com kit barato); em 2025 é "sofisticação" (operações combinadas e profissionais, com agentes de IA no horizonte de 2026).

### 1.2 Identity Fraud Report 2024 (4ª edição, 19/11/2024)

- **O que mede:** o mesmo fenômeno, um ano antes — é a base da série histórica.
- **Base:** milhões de verificações e mais de **3 milhões de tentativas de fraude** entre 2023 e 2024; pesquisa com 200+ profissionais e 1.000+ usuários. Fonte: https://sumsub.com/fraud-report-2024/ e resumo https://sumsub.com/blog/fraud-trends-sumsub-fraud-report/
- **Achados principais:**
  - A taxa global **mais que dobrou em três anos: 1,1% (2021) → 2,6% (2024)**.
  - Tipos mais comuns em 2024: **documentos forjados 50%** das tentativas, chargebacks 15%, tomadas de conta 12%, deepfakes 7%, redes fraudulentas 4%.
  - **Deepfakes cresceram 4x** de 2023 para 2024. Na América Latina e Caribe, +255%; Oriente Médio, +643%; Coreia do Sul, +735% (maior crescimento por país).
  - **76% das tentativas de fraude acontecem depois do KYC** — durante o uso normal da conta, não na abertura. Esse é talvez o dado mais importante do relatório: verificar na entrada não basta.
  - Setores: dating 8,9%, mídia online 7,7%, bancos e seguros 2,7%, videogames 2,3%, cripto 2,2%. Os setores menos regulados lideram.
  - Tomadas de conta cresceram **250%** ano a ano. Empresas relataram perda média de cerca de US$ 300 mil por evento de fraude (pesquisa).
  - Tese: **"democratização da fraude"** — kits de *fraud-as-a-service* baratos; a cobertura do lançamento cita custo de US$ 1.000 para um grupo fraudador com potencial de US$ 2,5 milhões em perdas mensais para empresas.
- **O que muda de 2024 para 2025:** a taxa global recua um pouco (2,6% → 2,2%), mas a composição piora: deepfake e identidade sintética ganham peso, surge a forja por IA e os ataques combinados quase triplicam de participação.

### 1.3 Crypto Industry Report 2025

- **O que mede:** verificação de identidade no setor cripto — taxas de aprovação, tempo de verificação e fraude, por região e país.
- **Base:** dados internos de 2023–2024, mais de **3 milhões de tentativas de fraude** e pesquisa com 300+ empresas do setor. Fonte: https://sumsub.com/lp/crypto-report/
- **Achados principais:**
  - **Fraude no setor subiu 48%** globalmente, liderada por forja de documentos (30,8% ligada a forja documental).
  - Taxa de sucesso de verificação global de **93,39%**; verificação **sem documento** (conferência em bases de dados, sem foto de documento) melhorou a aprovação em todos os países onde foi implantada, em média **+3,6%**, e o tempo de verificação caiu 46%.
  - Brasil aparece entre os países mais rápidos com verificação sem documento; Hong Kong teve a melhor taxa de aprovação, 98%.
  - 60% das empresas esperavam regulação mais rígida em 2025; só 29% cumpriam a Travel Rule.
- **Leitura:** em cripto, o gargalo não é só fraude — é aprovar o cliente legítimo rápido sem abrir a porta para o fraudador. O relatório é tanto sobre conversão quanto sobre risco.

### 1.4 State of Identity Verification in the iGaming Industry 2025

- **O que mede:** fraude e verificação em apostas e jogos online — setor que no Brasil foi regulamentado em janeiro de 2025, com biometria obrigatória.
- **Base:** dados de 2023–2025, mais de **3 milhões de tentativas de fraude** e pesquisa com 100+ operadores. Fonte: https://sumsub.com/igaming-report-2025/ e resumo https://sumsub.com/newsroom/four-in-five-igaming-operators-faced-increased-fraud-in-the-past-year-sumsub-global-report/
- **Achados principais:**
  - Fraude de identidade no iGaming **quase dobrou: 0,70% (2023) → 1,39% (início de 2025)**; 82,9% dos operadores relataram aumento de tentativas.
  - **Horário de ataque:** fraudadores preferem **4h–8h da manhã** (equipes de compliance offline); jogadores legítimos se registram por volta das 18h.
  - **Etapa mais atacada: depósito** (41,9% dos operadores), depois registro (23,8%), saque (22,9%) e jogo (11,4%).
  - Ameaças mais citadas: fraude de identidade 64,8%, lavagem de dinheiro 64,8%, **abuso de bônus 63,8%**, fraude de pagamentos 31,4%, tomada de conta 23,8%.
  - 78% dos operadores encontraram crescimento de documentos falsos gerados por IA. Dados de Q1/2025, todos os setores: **+700% de fraude com deepfake** e +195% de documento de identidade sintética vs. Q1/2024.
  - **Brasil é ponto quente de deepfake:** taxa **5x a dos EUA e 10x a da Alemanha** em Q1/2025 — o relatório associa o pico à transição regulatória brasileira.
  - América Latina teve a maior alta regional: 0,88% → 1,16% (+31,8%).
  - Verificação ficou mais rápida (32s → 25s) e a aprovação média subiu (78,58% → 88,25%).
- **Leitura:** é o relatório que fornece os **sinais comportamentais** do nosso motor (horário, etapa da jornada, abuso de bônus) — coisas que o relatório global não detalha.

### 1.5 APAC Identity Fraud Report 2024

- **O que mede:** o recorte Ásia-Pacífico da fraude de identidade em 2024.
- **Base:** dados internos da Sumsub na região. Fonte: https://sumsub.com/files/apac_identity_fraud_report_2024.pdf
- **Achados principais:**
  - Fraude de identidade na APAC subiu **121%** em 2024; Singapura, +207% (maior alta); Indonésia teve a maior taxa, 6,02%.
  - Deepfake +194% na região (e +735% na Coreia do Sul).
  - Setores mais atacados na APAC: trading 4,8%, fintech 4,5%, videogames 4,1%, cripto 3,7%, iGaming 3,3%.
- **Leitura:** mostra que a taxonomia não é fenômeno só de EUA/Europa — e que mercados digitais em crescimento rápido atraem fraude na mesma velocidade. No nosso motor, ele é contexto e validação, não fonte direta de regra.

### 1.6 Guias KYC/AML e de monitoramento transacional

Não são relatórios de dados, são guias de prática — e é deles que vêm as **red flags** (sinais de alerta) transacionais:

- **Crypto Fraud and AML/CTF Compliance Guide** (https://sumsub.com/blog/crypto-aml-guide/): tipologias de lavagem em cripto, obrigações de KYC/KYB, monitoramento contínuo e Travel Rule.
- **Crypto Transaction Monitoring Guide** (https://sumsub.com/blog/how-to-handle-transaction-monitoring/): red flags de lavagem a partir de orientação do **FATF/GAFI** (o órgão internacional contra lavagem de dinheiro): transações anônimas (moedas privadas, exchanges não licenciadas, proxies, mesmo IP operando várias carteiras); comportamento transacional (alta frequência em curto período, **depósito e saque rápidos em conta recém-criada**); risco geográfico; transações estruturadas logo abaixo de limites de reporte; mulas de dinheiro.

**Leitura:** os relatórios dizem *o que* os fraudadores fazem e *quanto*; os guias dizem *que sinais* uma empresa deve vigiar. Nosso motor usa os dois.

### A história que os relatórios contam juntos

2021–2024: a fraude mais que dobra porque ficou barata e acessível ("democratização"). 2025: a taxa estabiliza, mas o ataque fica profissional e combinado ("sofisticação"), com IA gerando documento e rosto. O tempo todo: a maior parte da fraude acontece **depois** da abertura da conta, os setores menos regulados são os mais atacados, e o Brasil aparece como ponto quente de deepfake justamente quando regula apostas. A defesa que os relatórios recomendam é a mesma em todos: camadas múltiplas e monitoramento contínuo — nunca uma checagem única na porta.

---

## 2. Glossário das tipologias

Para cada uma: o que é, como o ataque acontece e como costuma ser detectado.

- **Identidade sintética** (primeira parte, 21% em 2025). O fraudador **monta uma pessoa que não existe**: mistura dados reais vazados (um CPF válido de alguém) com nome, endereço e contatos inventados. Como não é uma pessoa real, não há vítima para reclamar. Ele abre conta, constrói histórico por meses e depois some com crédito ou usa a conta para lavar dinheiro. *Detecção:* e-mail e telefone criados há poucos dias, inconsistências entre os dados apresentados e as bases de conferência, histórico "limpo demais" sem pegada digital antiga.
- **Deepfake** (primeira parte, 11%). Vídeo ou foto gerado por IA imitando o rosto de outra pessoa — ou um rosto inexistente — para passar na selfie de verificação e na prova de vida. *Detecção:* falhas repetidas de prova de vida, baixa similaridade entre selfie e foto do documento, artefatos de imagem. É a tipologia que mais cresce, com o Brasil em destaque.
- **Documento forjado / forja assistida por IA** (50% das tentativas em 2024; forja por IA, 2% dos falsos em 2025). Documento de identidade falso ou adulterado apresentado na verificação; na versão nova, gerado por IA generativa. Carteira de identidade é o alvo principal (72%). *Detecção:* sinais de adulteração digital, fontes e alinhamentos divergentes, metadados inconsistentes, conferência em base oficial quando existe.
- **Roubo de identidade** (terceira parte, 28% — a maior). O atacante usa dados e documento **reais de uma vítima** (vazados ou comprados) para abrir contas em nome dela. *Detecção:* mesmo documento apresentado em muitas tentativas distintas, dados que não combinam com o dispositivo/localização, vítima que já tem conta.
- **Tomada de conta — ATO, *account takeover*** (terceira parte, 19%; +250% em 2024). O atacante invade uma conta existente com senha vazada ou comprada, troca contatos e drena saldo. *Detecção:* dispositivo novo + redefinições repetidas de senha + geografia incompatível com o histórico, tudo junto e em pouco tempo.
- **Teste de cartão** (terceira parte, 17%). Com uma lista de cartões roubados, o fraudador faz compras minúsculas em sequência para descobrir quais cartões ainda funcionam, antes de usar os válidos para valer. *Detecção:* rajada de transações pequenas em curto período, muitas recusas.
- **Engenharia social** (terceira parte, 16%). O golpista manipula a própria vítima — por telefone, mensagem ou acesso remoto — para ela mesma autorizar a transação ou passar na verificação guiada por ele. É o golpe do "falso funcionário do banco". *Detecção:* sessão com ferramenta de acesso remoto ativa durante a operação, comportamento apressado e guiado, operação fora do padrão da vítima.
- **Ataque de bots** (terceira parte, 12%). Programas automatizados tentam milhares de cadastros ou logins em velocidade impossível para um humano, muitas vezes de emuladores de celular. *Detecção:* velocidade de tentativas, emulador, impressão digital de dispositivo repetida.
- **Mula de dinheiro** (primeira parte, 11%). Pessoa real (consciente ou enganada) empresta a própria conta para receber e repassar dinheiro de origem criminosa, ficando com uma comissão. *Detecção:* conta nova com depósito e saque em minutos, valores incompatíveis com o perfil, padrão entra-e-sai.
- **Abuso de chargeback** (primeira parte, 16%). O cliente compra, recebe e depois contesta a cobrança no cartão alegando não reconhecer — fica com o produto e com o dinheiro de volta. *Detecção:* histórico de contestações repetidas.
- **Fraude de aplicação** (primeira parte, 14%). Na hora de pedir crédito ou conta, a pessoa mente sobre renda, vínculo ou endereço para parecer melhor do que é. *Detecção:* inconsistências repetidas entre o declarado e as fontes de conferência.
- **Abuso de bônus / multi-conta** (iGaming, citado por 63,8% dos operadores). Uma pessoa cria várias contas para resgatar bônus de boas-vindas repetidas vezes. *Detecção:* muitas contas no mesmo IP/dispositivo resgatando bônus.
- **Rede fraudulenta** (4% em 2024). Grupo organizado operando muitas contas coordenadas que parecem usuários normais na abertura e só revelam intenção depois. *Detecção:* infraestrutura compartilhada — mesma impressão digital de dispositivo associada a muitas identidades.
- **Fraude pós-KYC** (76% das tentativas em 2024). Não é uma tipologia, é um *quando*: a fraude acontece durante o uso da conta, não na abertura. *Detecção:* monitoramento contínuo de comportamento — pico súbito de atividade em conta antiga, por exemplo.

---

## 3. A ponte com o repositório

### 3.1 O que o motor recebe e o que devolve

**Recebe:** um caso sintético (inventado, nenhum dado real) descrito por sinais — setor, tipo de documento, horário, idade de e-mail/telefone/conta, falhas de prova de vida, similaridade facial, sinais de adulteração no documento, velocidade de tentativas, dispositivo, etapa da jornada etc. São 41 casos de exemplo no repositório.

**Devolve:** score de 0 a 100, faixa de risco (baixo / moderado / alto / crítico), recomendação de revisão e, para cada regra disparada: tipologia, pontos, evidência (os sinais exatos), **explicações legítimas possíveis** e a fonte (relatório, ano, URL). Score alto significa "merece um humano olhar", nunca "é fraude".

### 3.2 Como cada tipologia virou regra

São **24 regras** em arquivo YAML legível (`rules.yaml`), cada uma citando a fonte — 19 derivadas dos relatórios Sumsub e 5 da camada de credenciais e sessões, fundamentadas em fontes públicas de defesa (ver [tipologias-e-fontes.md](tipologias-e-fontes.md)). Exemplos da tradução:

| Tipologia (relatório) | Sinal que a regra vigia | Pontos |
|---|---|---|
| Identidade sintética (21%) | e-mail e telefone com menos de 7 dias | 18 |
| Identidade sintética | 2+ inconsistências nos dados de identidade | 14 |
| Deepfake (11%) | 2+ falhas de prova de vida e similaridade facial < 0,6 | 20 |
| Forja por IA (0% → 2%) | 2+ sinais de forja assistida por IA no documento | 20 |
| Documento forjado (50% em 2024) | 2+ sinais de adulteração | 18 (+4 se for carteira de identidade, os 72%) |
| Roubo de identidade (28%) | mesmo documento em 3+ tentativas | 18 |
| ATO (19%) | dispositivo novo + 2+ redefinições de senha + geografia incompatível | 20 |
| Teste de cartão (17%) | 5+ transações pequenas em uma hora | 16 |
| Engenharia social (16%) | sessão de acesso remoto ativa | 16 |
| Bots (12%) | 20+ tentativas/hora a partir de emulador | 16 |
| Mula (11%) | conta com menos de 7 dias, depósito e saque em menos de 1 hora | 18 |
| Abuso de bônus (63,8% dos operadores) | 3+ resgates de bônus e IP com 3+ contas | 14 |
| Rede fraudulenta (4%) | mesma impressão de dispositivo em 5+ identidades | 14 |
| Fraude pós-KYC (76%) | conta antiga com pico de 10+ transações/hora | 14 |
| Horário de ataque (iGaming) | conta nova ativa entre 4h e 8h | 6 |
| Etapa de depósito (41,9%) | 5+ tentativas na etapa de depósito | 6 |

### 3.3 De onde saíram os pesos e o prior por setor

- **Prior por setor (pontos-base):** todo caso começa com a taxa pública de fraude do setor convertida em pontos (taxa × 2, arredondado). Serviços financeiros 2,7% → 5 pontos; mídia/dating 6,3% → 13; cripto 2,2% → 4; iGaming 1,39% → 3. Setor sem taxa mapeada usa a global, 2,2%. A ideia: antes de olhar qualquer sinal, um caso em dating já nasce mais arriscado que um em iGaming, porque é o que os dados dizem.
- **Pontos das regras:** heurísticos e declarados como tal. Tipologias com maior participação e sinais mais específicos valem mais (deepfake e ATO, 20); sinais comportamentais fracos valem pouco (horário e etapa, 6) e nunca decidem sozinhos. Não é probabilidade calibrada — sem dados rotulados próprios, seria falsa precisão. O score serve para **ordenar uma fila de revisão humana**.
- **Bônus de ataque combinado (+10):** quando 3+ tipologias distintas disparam no mesmo caso, soma 10 pontos extras. É a tradução direta da "virada da sofisticação": ataques em múltiplas etapas foram de 10% para 28% da fraude.

### 3.4 Exemplo narrado 1 — caso legítimo típico (score 5/100, baixo)

Uma pessoa abre conta num serviço financeiro às 18h — horário típico de usuário legítimo. E-mail e telefone têm 900 dias, conta com 400 dias, documento sem nenhum sinal de adulteração, prova de vida aprovada de primeira com similaridade facial de 0,95, uma única tentativa, dispositivo conhecido. O motor soma só os 5 pontos-base do setor e **nenhuma regra dispara**. Recomendação: fluxo normal, com monitoramento. É o comportamento esperado para a imensa maioria dos casos reais — lembrando que a taxa de fraude do setor é 2,7%, ou seja, 97,3% das verificações são legítimas.

### 3.5 Exemplo narrado 2 — ataque combinado sintético + deepfake (score 93/100, crítico)

Às **5h da manhã**, alguém tenta abrir conta em serviço financeiro com e-mail e telefone criados **ontem**, duas inconsistências nos dados de identidade, documento com dois sinais de forja assistida por IA, duas falhas de prova de vida e similaridade facial de apenas 0,5. Passo a passo do motor:

1. Pontos-base do setor: **+5**.
2. E-mail e telefone novos → identidade sintética: **+18**.
3. Inconsistências de dados → identidade sintética: **+14**.
4. Falhas de prova de vida + rosto que não bate → deepfake: **+20**.
5. Sinais de forja por IA no documento: **+20**.
6. Conta nova ativa entre 4h e 8h → sinal comportamental: **+6**.
7. Três tipologias distintas no mesmo caso → bônus de ataque combinado: **+10**.

Total: **93/100, faixa crítica**, com recomendação de revisão humana prioritária — e cada ponto explicado, com a fonte e com a explicação legítima possível (câmera ruim, iluminação, troca recente de número). Nenhum sinal sozinho condenaria o caso; é a **combinação** que conta a história — exatamente o padrão que o relatório 2025–2026 diz estar crescendo.

---

## 4. Limites — o que isso não prova

- **Viés de amostra de um fornecedor.** Todos os números vêm da base de verificações da Sumsub: clientes dela, setores e países onde ela opera, tentativas que os sistemas dela detectaram. Não é estatística nacional, não é o mercado inteiro, e fraude que ela não detecta não aparece. Taxas por país refletem também onde ela tem volume, não só onde há fraude.
- **Relatório de fornecedor é também material comercial.** A Sumsub vende a solução para o problema que descreve. Isso não invalida os dados — são milhões de verificações reais —, mas as teses ("democratização", "sofisticação") são enquadramentos dela, e as pesquisas de opinião (300 profissionais, 1.200 usuários) são amostras pequenas e autorrelatadas.
- **Participação não é probabilidade.** Dizer que identidade sintética é 21% da fraude de primeira parte não diz qual a chance de um caso específico ser sintético. Os pesos do motor são heurísticos, derivados dessas participações de forma transparente — não calibrados com dados rotulados.
- **O motor não detecta nada sozinho.** Ele não analisa documento, rosto ou transação de verdade: ele recebe sinais já extraídos por outros sistemas (ou inventados, nos exemplos) e aplica regras. Um detector real exigiria os extratores de sinal, validação com dados próprios, medição de falso positivo/negativo e revisão humana — nada disso está no repositório, e o README declara isso.
- **Sinais fracos punem gente legítima se mal usados.** Horário da madrugada e IP compartilhado descrevem também trabalhador noturno e família dividindo rede. Por isso esses sinais têm peso baixo e cada regra lista explicações legítimas: o desenho é para triagem com humano no circuito, nunca bloqueio automático.
- **Dados sintéticos provam funcionamento, não eficácia.** Os 41 casos e os 11 testes mostram que o código faz o que promete e que as regras disparam onde devem. Não dizem nada sobre desempenho contra fraudadores reais.

**Em resumo:** o repositório é uma peça de portfólio educacional e defensiva — demonstra transformar taxonomia pública de fraude em sistema de decisão explicável e auditável, com fontes citadas e limites declarados. Não é produto, não é serviço, não promete detecção e não usa dado real de ninguém.

---

## Fontes

- Identity Fraud Report 2025–2026 — https://sumsub.com/fraud-report-2025/ · resumo oficial: https://sumsub.com/newsroom/sumsubs-annual-report-fraud-shifts-to-complex-multi-step-schemes-in-2025-agentic-ai-scams-poised-to-surge-in-2026/
- Identity Fraud Report 2024 — https://sumsub.com/fraud-report-2024/ · resumo: https://sumsub.com/blog/fraud-trends-sumsub-fraud-report/
- Crypto Industry Report 2025 — https://sumsub.com/lp/crypto-report/
- State of Identity Verification in the iGaming Industry 2025 — https://sumsub.com/igaming-report-2025/ · resumo oficial: https://sumsub.com/newsroom/four-in-five-igaming-operators-faced-increased-fraud-in-the-past-year-sumsub-global-report/
- APAC Identity Fraud Report 2024 — https://sumsub.com/files/apac_identity_fraud_report_2024.pdf
- Crypto Fraud and AML/CTF Compliance Guide — https://sumsub.com/blog/crypto-aml-guide/
- Crypto Transaction Monitoring Guide — https://sumsub.com/blog/how-to-handle-transaction-monitoring/
