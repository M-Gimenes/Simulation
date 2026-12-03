# 07 — Achados, limitações e o que falta

**Entra em**: Resultados / Discussão / Limitações.

## Achados

- **O modelo representa os arquétipos — depois da reforma de 2026-09-10** (auditoria do
  combate, [`../reference/11-combat-review.md`](../reference/11-combat-review.md)). Uma
  revisão anterior concluíra o mesmo medindo no canônico saturado, onde nenhuma mecânica
  parece quebrada; a auditoria achou quatro defeitos que atingiam justamente os genes de
  identidade do Zoner e do Combo Master, e os corrigiu. No motor atual o canônico passa
  nas 23 asserções do validador, inclusive nas 5 comportamentais — Rushdown pressiona,
  Turtle guarda, Zoner segura distância, Combo Master trava, Grappler quebra guarda.
  **Achado positivo, com a ressalva de método**: auditar mecânica exige um ponto
  não-saturado do espaço.
- **O ciclo canônico não é trivialmente preservado no modelo quase-determinístico (baseline):**
  sem combo chaining / variância, muitos matchups do canônico ficam binários (100/0).
  Interpretação (ver [02](02-canonical-cycle.md)): a estrutura FGC depende parcialmente
  de mecânicas estocásticas que foram removidas — é **achado, não falha**. *Cuidado*:
  distinguir esta quebra **do baseline** da quebra **pós-balanceamento** — esta última
  era forçada pelo objetivo antigo (WR por-matchup) e deixou de ser sob a reformulação
  **C2** (ver abaixo e [02](02-canonical-cycle.md)).
- **`LAMBDA_DRIFT` alto prende o AG no canônico**: com 6.0, o melhor indivíduo
  ficava colado no canônico (drift ≈ 0) e desbalanceado, porque mover-se custava ~6× o
  ganho em equilíbrio. Daí a decisão de `LAMBDA_DRIFT = 1.0` e o foco no NSGA-II (ver
  [04](04-design-decisions.md)).
- **`recovery` era evolutivamente neutro → removido (2026-06-27):** o gene funcionava
  mecanicamente (Turtle resistia a stun), mas drifava para o piso 0 — em lutas que são
  blowouts, resistir ao stun **não muda o desfecho**, logo não havia pressão seletiva.
  Foi um dos motivos para **removê-lo** do modelo (junto de `defense`) na simplificação
  do combate. O achado vira ilustração ("um gene sem efeito no desfecho não é
  otimizado"), não uma pendência.

### Achados da auditoria de 2026-09-16 (A, B, E, C)

Cinco resultados que **precisam** aparecer na redação — os quatro primeiros são sobre
método, o último é sobre o objeto.

- **A linha premissa/resposta é o que sustenta a não-circularidade.** O fitness pode
  codificar **o que cada arquétipo é** (valores canônicos, genes definidores); nunca
  **quem vence quem** nem **se equilíbrio e identidade são compatíveis**. É essa
  distinção que responde à objeção óbvia ("se identidade está no fitness, você não está
  forçando o resultado?"). O argumento decisivo é empírico: com `LAMBDA_DRIFT = 1.0`
  ligado o run inteiro, o AG **mesmo assim** trocou identidade por equilíbrio (8/21 no
  validador). Penalidade não é restrição — o termo existe e pode perder. Detalhe em
  [03](03-fitness-formulation.md).
- **Identidade precisou de duas réguas, e uma delas não pode ser citada como prova.** O
  `drift_penalty` (estrutural, no fitness) e o validador discordavam: 0,261 lido como
  "preservada" contra 8/21 lido como "destruída". Não era homogeneização, era **troca de
  papéis** — distância euclidiana é cega a **ranking**. Corrigido normalizando pelo range
  do bound e ponderando os genes definidores. Consequência a declarar: as **Layers 1-2 do
  validador ficaram parcialmente endógenas** (medem o eixo que o fitness otimiza) e valem
  como diagnóstico, não como prova; quem pode sustentar uma leitura de identidade
  preservada são as réguas **funcionais** — a Layer 3 e, desde 2026-09-18, a concordância
  de ranking comportamental. O ciclo não serve: o próprio canônico só realiza 6/10 dele. A
  pergunta da tese diz *"functional identities"* — comportamento, não valor de gene.
- **Duas premissas do fitness não sobreviveram à medição.** (i) O piso de decisividade
  existia para punir "lutas que não acontecem", mas **100% das lutas terminam em KO** no
  motor reformado (70 pares, rosters aleatórios inclusive) — decisividade baixa é KO no
  fio, a melhor luta possível. O piso empurrava contra o termo primário e era ele, um
  termo secundário de peso 0,5, quem decidia a comparação entre algoritmos. (ii) O
  `cap_term` era exatamente 0 no motor antigo e **voltou a morder** no reformado (0,0160),
  porque a reforma abriu espaço para vantagem par-a-par.
- **O critério de convergência era código morto, e consertá-lo revelou ajuste ao stream.**
  O gate `dominance_penalty ≤ 1e-9` era insatisfazível *por construção* (RMS sobre
  contagens discretas: o menor valor não-nulo é ~0,0015). E a "reavaliação independente"
  rodava **no mesmo stream de RNG do treino**, então não podia discordar do gate. Com a
  confirmação fora do stream: em 60 gerações o gate dispara **16×** e a confirmação
  rejeita **as 16** — o ajuste ao stream, quantificado. O que quebra é sempre o
  **par-a-par**, nunca a WR global.
- **A leitura da comparação AG × NSGA-II inverteu, e o motivo é instrutivo.** O seed
  canônico é **imortal** no NSGA-II: `drift` tem piso 0 *alcançável*, então dominar o
  canônico exigiria `drift < 0`. Resultado medido: 40 dos 78 pontos da fronteira eram
  rosters tão desequilibrados quanto o canônico intocado, comendo um terço da população.
  Enquanto a fronteira estava contaminada, toda comparação media sub-convergência do
  NSGA-II, não trade-off. Removendo o seed (só do NSGA-II — no escalar ele ajuda), o mapa
  do trade-off passou a existir, e no orçamento de produção os dois ficam **mutuamente
  não-dominados**: na bateria de 2026-09-21 isso vale em 18 das 20 sementes, com uma
  semente para cada lado. O que **não** vale é o escalar vencer na própria função: na
  soma `dominance + drift` (λ = 1/1) a fronteira do NSGA-II tem um ponto melhor em
  **20/20** sementes no stream do laço (medianas 0,2658 contra 0,2052) — ver
  "O AG escalar perde na própria função" abaixo. Vale como lição de método na
  Discussão: **um detalhe de inicialização pode inverter a conclusão de uma comparação
  entre algoritmos** — e, no mesmo item, o orçamento também inverteu (a pop 120 a leitura
  era 0,2115 contra 0,2945, a favor do NSGA-II), o que é a razão de a comparação de
  qualidade só ser feita sobre a bateria.

### Nenhuma métrica do projeto tinha piso (2026-09-16)

Achado de método com consequência direta em toda leitura de resultado. As três réguas de
identidade eram lidas contra o **teto**, como se o piso fosse zero. Medido com 35 rosters
nulos (5 espelhos + 30 aleatórios), bateria de 2026-09-18:

| métrica | piso médio | pior nulo | teto |
|---|---|---|---|
| validador (L1-L3) | 6,4/23 (5,97 com o empate contado contra a asserção) | **10/23** | 23/23 |
| `drift_penalty` | 0,377 (espelho) · 0,415 (aleatório) | 0,327 | 0,000 |
| arestas do ciclo ⚠ | 5/10 (cada aresta é cara-ou-coroa) | 8/10 | 10/10 |
| concordância de ranking (τ, desde 2026-09-18) | +0,001 | +0,338 | 1,000 |

> ⚠ **A linha do ciclo foi refeita em 2026-09-22.** O piso de 5/10 segue válido (os nulos
> aleatórios têm arestas decididas), mas o "pior nulo 8/10" e qualquer valor de alvo medidos
> a 200 lutas por par são ruído: a margem mediana das arestas de um roster equilibrado é
> 0,048 contra σ = 0,035. A métrica saiu do `baselines` para
> `src.experiments.cycle_structure` — ver «O ciclo era medido numa resolução em que não
> funcionava», abaixo. As outras três linhas da tabela não são afetadas.

Consequências para a redação:

- **Nunca citar valor cru.** Reportar `posição = (valor − piso)/(teto − piso)` e o
  p-valor empírico. O indivíduo evoluído de antes da reforma do fitness, lido como "8/21 =
  identidade destruída", estava **no piso** (p = 0,46) — indistinguível de um roster
  aleatório.
- **O espelho é a objeção com números.** Cinco personagens idênticos são a solução trivial
  do equilíbrio e perdem identidade por apenas ~0,04 de drift, então a tese precisa
  responder isso medindo, não argumentando. Na bateria de 2026-09-18 o `dominance` do
  roster evoluído (0,026) ficou **no mesmo nível** do dos espelhos (0,025–0,037, fora o do
  Zoner, que o piso de decisividade penaliza) — e esse nível é o piso de ruído amostral de
  200 lutas. A leitura certa é *tão equilibrado quanto a simetria perfeita, dentro do
  ruído*; a frase anterior, "mais equilibrado que o espelho (0,026 contra 0,025)", tinha o
  sinal trocado. Na identidade, o evoluído supera os 35 nulos em drift e nas Layers 1-2 —
  as réguas endógenas —, mas não na funcional (ver abaixo).

  > **Nota de revisão (2026-09-30): a régua de 1000 lutas derrubou o "dentro do ruído".**
  > No termo global, os espelhos dão 0,014 (puro ruído a 1000 lutas) e o AG escalar 0,032
  > na mediana: WRs globais a 1,6 pp de 50% (RMS) contra 0,7 pp de ruído. Perto da simetria
  > perfeita, não nela. A média de `dominance` dos espelhos (0,033) não serve de teto de
  > ruído: 0,085 dos 0,106 do espelho do Zoner vêm do piso de decisividade. Ver
  > [04](04-design-decisions.md), «Duas leituras corrigidas na revisão da monografia».
- **O ciclo autoral não serve de régua — mas não por ser "loteria".** Com arestas
  decididas, realizar as 10 teria p = 1/1024; o argumento da loteria de 1/24 estava errado.
  O motivo real é que **o próprio canônico realiza só 6/10** do ciclo no motor: não se
  preserva o que a premissa não tinha. E contra as direções que o canônico **realiza**, o
  evoluído mantém 5/10 (2000 lutas por par) — o acaso: o favorito de cada confronto não
  sobreviveu ao equilíbrio.
- **A não-transitividade existe, mas é em boa parte favorecida pelo objetivo.** Numa
  ordem estrita o primeiro personagem fica acima de 50% global e o último abaixo, então o
  termo global só se anula quando as vantagens se compensam em ciclos. *(Corrigido em
  2026-09-30: a versão anterior dizia que o equilíbrio com pares decididos **força** a
  intransitividade; uma ordem estrita com margens de 5 pp fica toda dentro da banda.)* As "4,0 tríades
  com pares em 43%–55%" citadas antes não mostravam isso: a 200 lutas por par, esse
  espalhamento é o do puro ruído, e um espelho chega às mesmas 4,0 tríades. A evidência
  que existe é a de 5000 lutas por par (validação externa): os 10 pares decididos
  (|z| ≥ 3,6, WR de 42,0% a 57,8%) formando um torneio **regular** (5 tríades). O que é
  achado — não implicado — é os pares **seguirem decididos** sob o equilíbrio; a
  intransitividade vem junto.

### Achados da bateria de 2026-09-23 (n = 20, dois controles + o braço híbrido)

> **Esta seção foi refeita sobre a bateria de 2026-09-23.** Ela re-executa a de 2026-09-21
> com os cinco consertos adiados aplicados e `MULTI_RUN_SIMS` = 1000 (era 200). Os
> indivíduos são **os mesmos** — 40 de 40 execuções com semente saíram bit a bit idênticas
> —, então **nenhum número de identidade mudou**. Mudou só o que a régua mede, e com ele
> **duas leituras viraram de lado**, ambas marcadas ⚠. Ver [04](04-design-decisions.md),
> «A política de adiar conserto inerte foi verificada».

Estes são os achados citáveis. Os números completos estão nos artefatos de `results/`
(extraídos por `py -m diagnostics.battery_numbers`) e o porquê de cada um em
[04](04-design-decisions.md), a partir de «O controle `λ_drift = 0`».

- **A identidade não custou equilíbrio mensurável, e o termo é o que a segura — este é o achado que
  responde à pergunta de pesquisa.** O controle `λ_drift = 0`, mesmo AG, mesma amostra,
  mesmo orçamento, **sem** o termo de identidade, **zera a identidade nas quatro réguas**:
  drift 0,4055 contra 0,2473, validador L1+L2 6 contra 11, Layer 3 1 contra 3, τ
  **−0,0304 contra 0,2811**, todas com p_Holm ≤ 0,0045 e efeito grande. Na média das 20
  execuções o braço sem drift dá τ = +0,007 ± 0,151: o acaso com três casas decimais.
  > ⚠ **Correção de 2026-09-23: o efeito no EQUILÍBRIO caiu de significativo para não
  > significativo.** A 200 lutas por par esta linha dava `dominance` 0,0534 contra 0,0399,
  > p_Holm = 0,038, e sustentava a frase "a identidade não custa equilíbrio — **melhora**".
  > A 1000 lutas, com os **mesmos indivíduos**, dá 0,0432 contra 0,0355, **p_Holm =
  > 0,059**. Sobrevivem a direção, o tamanho de efeito (Â₁₂ = 0,30, médio, inalterado) e o
  > p bruto (0,030); o que cai é a sobrevivência à correção de Holm sobre a família de 6.
  > *Revisto em 2026-09-29:* o viés para cima da régua grossa **não** explica a inversão.
  > Ele é maior nos rosters mais equilibrados e, pelo modelo binomial, deveria ter
  > *aproximado* os braços (inflação prevista 200 → 1000 lutas: +0,014 no AG, +0,011 no
  > λ = 0; observada +0,008 e +0,010). A significância a 200 lutas foi erro de medição de um
  > único stream, da ordem da diferença entre os braços, que o pareado converteu em
  > p < 0,05 — não um viés sistemático contra o braço λ = 0. A frase
  > defensável é *"tirar a identidade está associado a pior equilíbrio, com efeito médio
  > que não alcança significância"*. Os hard-counters também não separam (p = 0,180).
- **A identidade funcional está acima do acaso, e a régua que mostra isso é o controle —
  não os modelos nulos.** No indivíduo da seed 42 a Layer 3 dá 3/5 (p = 0,03, empatando
  com o melhor nulo) e τ = 0,314 (p = 0,06, um fio abaixo do melhor nulo, 0,316): um
  único roster contra 35 nulos não tem resolução para concluir. Contra o braço λ = 0, com
  20 execuções de cada lado, as duas separam com efeito grande. **Isto corrige a leitura
  preliminar de 2026-09-18**, que dava a identidade funcional no piso (L3 1/5, p = 0,74;
  τ = 0,19, p = 0,14).
- **A semente canônica não explica a diferença entre os algoritmos.** O segundo controle
  separa só no drift (0,2703 contra 0,2473, p_Holm 0,0073) e em mais nada.
- **Cada algoritmo ocupa um extremo, agora com seis métricas.** As seis da família de Holm
  são significativas com efeito grande, divididas exatamente nas duas metades da pergunta:
  o AG escalar vence as duas de equilíbrio (`dominance` 0,0355 contra 0,0759, Â₁₂ 0,07;
  hard-counters 0 contra 3, Â₁₂ 0,03) e o NSGA-II as quatro de identidade (drift Â₁₂ **1,00** — separação total —,
  L1+L2 0,05, Layer 3 0,24, τ 0,09). Fora da família, o contraste mais duro: **o AG termina
  com o roster equilibrado em 16/20 sementes e o NSGA-II em 0/20**.
- **A vantagem do AG em equilíbrio é quase toda de counters duros.** `global_term` 0,0318
  contra 0,0401 (perto), `cap_term` 0,0032 contra 0,0736 (longe). A frase certa é "os dois
  equilibram o roster globalmente parecido, e o NSGA-II deixa pares passarem do teto".
- **Equilibrar os cinco globalmente deixou de discriminar.** `n_chars_balanced` dá 5/5 em
  **80 de 80 execuções** — os dois algoritmos e os dois controles, inclusive o braço sem
  termo de identidade. O que discrimina são os pares.
- **Só o AG escalar replica fora do laço.** Único dos quatro rótulos ROBUSTO na replicação
  (`dominance` 0,033 fora contra 0,025 dentro — degradação de 1,3×, contra 21× na
  bateria pré-rotação), robusto a 4 das 8 regras perturbadas, 2 inconclusivas, 2 frágeis.
  *(Desde 2026-09-29 o `dominance` de cada condição sai da amostra somada de 5000 lutas;
  pela média das 10 sementes, como antes, lia 0,0373 — a média de medições pequenas o
  inflava. Vereditos e WRs saíram bit a bit iguais.)*
  Canônico, NSGA-II `scalar_optimum` e `knee_point` falham a replicação e as 8 regras.
- **O ciclo autoral não sobrevive ao equilíbrio** — e o objetivo é cego à direção por
  construção. O Grappler × Turtle, aresta canônica forte (100% no canônico), é achatado a
  51% ± 6% nas 20 sementes. **O número desta linha foi refeito em 2026-09-22** (era "5/10,
  posição 0%, p = 0,63", medido a 200 lutas por par, onde a direção de cada aresta é
  sorteio): ver «O ciclo era medido numa resolução em que não funcionava», abaixo.
- **Convergência é regra, não exceção — mesmo com a confirmação fora do stream.** O AG
  convergiu em 20/20 sementes, na geração 31,3 ± 13,2, embora a confirmação tenha recusado
  71% dos disparos do gate (50 de 70). Convergir é o **primeiro** sucesso de um teste
  repetido a cada geração, não equilíbrio estável: das 20 convergidas, 16 terminaram com o
  roster equilibrado na reavaliação — eram 14 a 200 lutas por par, e duas delas eram ruído
  da régua.
- **O AG quase não enxerga a política pelo equilíbrio — por causa do passo, não do peso
  da política no combate.** Na sensibilidade citável (11 genes, janela 2σ do próprio σ de
  mutação, piso medido em 3,5%), `w_defend` 2,9% e `w_aggressiveness` 3,0% são os únicos
  genes abaixo do piso, e `w_retreat` 4,8% fica no limiar junto com `knockback` 4,3% e
  `speed` 3,5%, contra `range` 30,8% no topo. Mas a janela dos pesos é 4× mais estreita
  (σ 2,5% contra 10% da amplitude). Medido em 2026-09-29 com a janela relativa dos
  atributos (`--sigma-mult 4`, medição avulsa; o artefato citável foi restaurado): os três
  pesos movem a WR global 12,4–16,5%, acima de `stun` (10,4%). A política pesa como um
  atributo intermediário; o σ de mutação é que põe cada passo dela no nível do ruído. O
  gradiente do drift sobre os pesos é exato, mas pequeno por passo, e na soma escalar o
  ruído do `dominance` o encobre — o controle λ = 0 mostra o que acontece sem ele.
- **Os três sweeps testaram os valores vigentes e os três se mantiveram**, mas duas
  conclusões mudaram de forma: λ = 1,0 deixou de empatar com os λ menores e passou a
  **dominá-los** (mesmo `dominance`, drift 0,10–0,13 melhor, τ dez vezes maior), e o
  default de elitismo/torneio deixou de ser o melhor em counters e em `cap_term` — é
  mantido por ter o melhor drift e a melhor concordância de ranking dos oito braços, e a
  afirmação passou de "nenhum braço os supera" para "**nenhum braço os domina**".
- **O stun era um gene de platô para o atacante rápido.** Até a correção dos timers, variar
  o stun do Rushdown evoluído em 31 valores dava 5 WR distintas; agora, 27.

### Achados da redação da monografia (2026-09-29)

Medidos sobre os genes gravados na bateria de 2026-09-23, sem nenhuma execução nova do AG.
Os números estão em `overleaf/TCC/valores.tex` e nas tabelas do capítulo de Resultados.

- **A perda de identidade se concentra na política.** Reaplicado o validador aos genes das
  80 execuções (reproduz os totais gravados em 80/80), a asserção "Rushdown com a maior
  P(FRENTE)" passa em **4–5 de 20** execuções em **todos** os braços — AG 5, híbrido 4,
  NSGA-II 5, λ = 0 4 —, inclusive nos que preservam o resto da identidade. As medianas das
  probabilidades de intenção se afastam do canônico rumo a um perfil comum que recua pouco
  (uma política sorteada daria 1/3 a cada intenção): o
  Rushdown avança em 0,39 (AG), 0,47 (híbrido), 0,48 (NSGA-II) e 0,35 (λ = 0), contra 0,86 no
  canônico; o Zoner recua em 0,33 / 0,45 / 0,46 / 0,19 contra 0,55. No controle λ = 0 as
  políticas dos cinco são indistinguíveis (todas ~0,37 FRENTE / ~0,2 RECUAR / ~0,4 GUARDA
  na mediana; o 0,19 do Zoner é a propensão a recuar comum aos cinco). A leitura: a mutação
  move os pesos com σ 4× menor, e nesse passo cada mutação fica no nível do ruído (ver
  acima); na soma escalar, o sinal do drift que devolveria a política ao canônico é
  encoberto pelo ruído do `dominance`, e o NSGA-II, com o mesmo σ, preserva mais. A
  política não fica parada: no λ = 0 os cinco recuam 0,19–0,28, abaixo do 1/3 de uma
  política sorteada, o que indica que a busca por equilíbrio a desloca ao longo das
  gerações. A inércia pretendida não a devolveu ao canônico. O Combo Master, cuja P(FRENTE) canônica (0,74) já é próxima da do
  Rushdown, avança mais que ele em 10/20 execuções do AG, 13/20 do NSGA-II e 14/20 do
  híbrido: é boa parte das falhas daquela asserção.
- **A diferenciação não mede homogeneização pelo equilíbrio.** Mediana da distância média
  entre os 5 (atributos normalizados + probabilidades de intenção): canônico 1,35,
  aleatórios 1,20, AG escalar 1,09, **controle λ = 0 1,16**, híbrido 1,20, NSGA-II 1,22.
  Se o equilíbrio aproximasse os personagens, o braço que só otimiza equilíbrio teria o
  menor valor; ele fica acima do AG. E um roster sorteado é tão diferenciado quanto um
  evoluído sem ter identidade. Leitura só descritiva.
- **O controle λ = 0 fica no acaso asserção por asserção**, não só no total: as asserções de
  Camada 1 e 3 passam em 2–8 de 20, em torno das 4 que o acaso dá.
- **A diferenciação não é régua de identidade.** Mediana 1,09 no AG escalar, **abaixo** da
  média dos elencos sorteados (1,20); híbrido 1,20, NSGA-II 1,22, λ = 0 1,16, canônico 1,35.
  Elencos sorteados são dispersos sem identidade nenhuma; o que a métrica mostra é que o
  equilíbrio do AG escalar aproxima os personagens.
- **O controle λ = 0 termina equilibrado em 19/20**, contra 16/20 do AG escalar (sem semente:
  18/20), embora tenha `dominance` mediano pior (0,0432 contra 0,0355). Nenhuma métrica de
  equilíbrio separa os dois no teste; a frase continua sendo "a identidade não custa
  equilíbrio", nunca o contrário.
- **O híbrido nunca é dominado pela fronteira do NSGA-II da mesma semente** (0/20, no stream
  da última geração) e domina algum ponto dela em 5/20.
- **A régua grossa é enviesada, não só ruidosa.** Os elencos finais das sementes 42–44
  medidos em 30 streams: `dominance` médio 0,050 a 150 lutas por par contra 0,038 a 1000
  (desvio 0,017 contra 0,006). Como `dominance` é função de `|WR − 0,5|`, o ruído o infla
  em média — é o mecanismo por trás da correção da comparação com o controle λ = 0.

### O AG escalar não é ótimo na própria função (2026-09-22)

Investigação sobre os artefatos da bateria de 2026-09-21, scripts e dados em
`diagnostics/` (fora de `src/`, sem carimbo de proveniência; ver
[`../reference/08-tools.md`](../reference/08-tools.md)). Os braços abaixo usam as sementes
42–46, que são as da bateria, e por isso não escolheram configuração; o híbrido foi medido
depois, na bateria de 2026-09-23 («O híbrido responde o achado do AG escalar»).

- **O NSGA-II vence o AG escalar na soma que o escalar otimiza.** Em `dominance + drift`
  (λ = 1/1), a fronteira tem um ponto melhor em **20/20** sementes no stream do laço
  (medianas 0,2658 contra 0,2052), o `scalar_optimum` vence em **18/20** na reavaliação e
  em **5/5** a 1000 lutas × 8 streams. Isso **não** contradiz a relação de Pareto: os dois
  seguem mutuamente não-dominados em 18/20, porque o ponto do AG fica *além* da ponta de
  menor dominance da fronteira em **19/20** (0,017 contra 0,05). Ele não está atrás da
  fronteira — está num extremo dela, e o extremo não é o ótimo de λ = 1/1.
- **A causa age em dois estágios** *(leitura revista em 2026-09-29; antes o texto atribuía
  tudo ao ruído depois da convergência, o que contradizia a morte da linhagem fiel na
  geração 7, abaixo)*. **Cedo**, as diferenças verdadeiras de `dominance` são grandes e a
  soma escalar elimina os rosters próximos do canônico junto com a diversidade de drift —
  pressão real de equilíbrio, não ruído. **Depois da geração ~31** — exatamente a geração
  média de convergência —, `drift` é determinístico e `dominance` é amostrado, com desvio
  0,015–0,028 a 150 lutas (mesmo roster, 30 streams): o gradiente verdadeiro de
  `dominance` acabou, e o que sobra é ruído ~60× maior que o ganho de drift por geração
  (0,0003). A seleção escalar gasta a pressão em sorte e não recupera o que perdeu cedo.
- **Sobreajuste ao stream, quantificado** (`dominance` no laço → reavaliado, medido a
  1000 lutas por par): AG escalar 0,0172 → 0,0355 (**1,80×**, pior em 17/20); controle
  λ = 0 0,0184 → 0,0432 (**2,33×**); NSGA-II 0,0559 → 0,0759 (1,25×). *(A 200 lutas as
  mesmas razões liam 2,58× / 3,21× / 1,52× — a régua grossa inflava todas. A ordenação
  entre os três, que é o achado, não muda. O controle sem semente, com a mesma aptidão do
  AG, dá 1,95×, e o híbrido 1,67×: a relação com o peso do termo ruidoso é tendência, não
  ordenação exata.)* **Quanto mais a seleção se concentra no termo ruidoso,
  mais a execução compra sorte** — e o braço sem identidade, que só tem o termo ruidoso,
  é o pior dos três. Casa com os 71% de disparos do gate recusados pela confirmação.
- **A linhagem fiel morre na geração 7.** Réplica instrumentada da seed 42
  (`diagnostics/data/base42.json`, reproduz o artefato bit a bit): o drift mínimo da
  população sai de 0,0000 (g0–g2, a semente canônica) para 0,17 em **g7** e 0,24 em g20,
  quando `dominance` ainda tinha 1,13 dos seus 1,35 por entregar. Em g20 a população é um
  aglomerado de largura 0,045 (mínimo 0,2406, mediana 0,2861): não sobrou diversidade de
  drift para recombinar, e as 130 gerações seguintes rendem 0,05. É o primeiro estágio:
  acontece antes da convergência, quando a diferença de `dominance` ainda é muito maior
  que o ruído. O canônico em si sai na geração 3; na geração 0 ele está entre os 11
  melhores dos 300 em todas as 20 sementes da bateria (mediana 5º, o melhor na semente
  55), sempre na elite — com drift zero, a aptidão dele (−1,28) empata com a dos melhores
  sorteados. No NSGA-II nenhum dos dois estágios ocorre — `drift` é objetivo separado e
  sem ruído, e o extremo de drift baixo fica protegido no rank 0 pela crowding infinita. É
  **multi-objetivização** (Knowles, Watson & Corne 2001) protegendo a diversidade de
  drift contra a pressão inicial de equilíbrio e contra o ruído depois; o híbrido é
  consistente com isso, mas não separa os dois estágios.
- **Consequência para a pergunta de pesquisa: o trade-off medido é um teto do custo da
  identidade, não o custo.** Um híbrido NSGA-II 75 gerações → AG escalar 75 (**mesmas
  gerações**, 300 × 150 no total — não as mesmas lutas: o híbrido simula 1,5× as do AG
  escalar, ver "Com o mesmo custo" abaixo) reavaliado a 1000 lutas em 4 sorteios novos:

  | braço | dom | hard counters | drift | L1+L2 | L3 | τ | soma |
  |---|---|---|---|---|---|---|---|
  | AG escalar | 0,0380 | 0,30 | 0,2396 | 12,2 | 2,40 | +0,284 | 0,2776 |
  | NSGA-II `scalar_optimum` | 0,0835 | 3,50 | 0,1487 | 15,4 | 4,00 | +0,593 | 0,2322 |
  | **híbrido, mesmas gerações** | **0,0254** | **0,30** | **0,1664** | **15,2** | **4,40** | **+0,551** | **0,1918** |
  | híbrido com o dobro de gerações | 0,0364 | 0,30 | 0,1492 | 15,0 | 4,00 | +0,606 | 0,1856 |

  Contra o AG escalar, por semente: melhor em `dominance` **4/5**, em drift **5/5**, em τ
  **5/5**, empate em hard counters e em elencos equilibrados (14/20 contra 16/20 medições,
  dentro do ruído). Boa parte do que hoje se lê como "o AG troca identidade por
  equilíbrio" é **falha de busca sob avaliação ruidosa**, não trade-off da função — o que
  torna a resposta à pergunta de pesquisa mais afirmativa, não menos.
- **`MULTI_RUN_SIMS = 200` não tem resolução para ranquear rosters.** O veredito acima
  **inverteu** entre 200 sims (um stream) e 1000 sims (quatro): a 200, o híbrido parecia
  pagar equilíbrio pela identidade. Serve de alerta de método: o ruído de medição é
  simétrico entre braços e a média de n = 20 o dilui, então os agregados da bateria
  seguem válidos — mas **nenhuma leitura por semente, nem nenhuma comparação em amostra
  pequena, pode ser feita a 200**. Ver [04](04-design-decisions.md) e
  [09](09-values-and-choices.md).

### O híbrido responde o achado do AG escalar (2026-09-23)

O achado de 2026-09-22 dizia que a escalarização direta perde a linhagem fiel sob
avaliação ruidosa, e que o trade-off medido era um **teto** do custo da identidade. A
bateria de 2026-09-23 mediu a correção com n = 20 e orçamento inteiro.

| métrica | AG escalar | híbrido | p (Holm) | Â₁₂ |
|---|---|---|---|---|
| `dominance_penalty` | 0,0355 | 0,0287 | 1,00 | 0,51 (desprezível) |
| hard-counters | 0 | 0 | 1,00 | 0,49 (desprezível) |
| `drift_penalty` | 0,2473 | **0,1663** | **1,1 × 10⁻⁵** | 0,97 (grande) |
| validador L1+L2 | 11 | **15** | **0,0026** | 0,12 (grande) |
| validador L3 | 3 | **4** | **0,0058** | 0,24 (grande) |
| concordância τ | 0,2811 | **0,5215** | **0,00084** | 0,15 (grande) |

- **O custo da identidade era mesmo um teto, e o teto era alto.** Repartir as mesmas 150
  gerações entre 75 de NSGA-II e 75 do AG escalar recupera a identidade do
  NSGA-II **sem mover nenhuma das duas métricas de equilíbrio** — Â₁₂ 0,51 e 0,49, e
  16/20 rosters equilibrados nos dois braços. Boa parte do que a tese lia como "o AG troca
  identidade por equilíbrio" era **falha de busca sob avaliação ruidosa**, não trade-off
  da função.
- **O híbrido pega a metade boa de cada algoritmo.** Contra o NSGA-II: mesma identidade
  (drift 0,1708 contra 0,1484; τ +0,484 contra +0,521; Layer 3 3,70 contra 3,65) com
  **0,25 hard-counters contra 2,80** e **16/20 rosters equilibrados contra 0/20**.
- **O mecanismo se confirmou em três lugares**, e não só no resultado: o drift do híbrido
  para onde o NSGA-II para (a linhagem fiel sobreviveu à fase 1); o sobreajuste ao stream
  cai para **1,67×** contra 1,80× do escalar e 2,33× do controle λ = 0, na ordem que a
  teoria prevê; e a convergência chega tarde — geração **98,3 ± 20,2** contra 31,3 ± 13,2,
  com 81% dos disparos do gate recusados contra 71%. **Em equilíbrio, nada é cobrado**; o
  preço é a velocidade, esperada porque as 75 primeiras gerações são de Pareto e não
  perseguem o predicado de equilíbrio, e o custo: com as mesmas gerações, o híbrido simula
  1,5× as lutas do AG escalar — o que não explica a vantagem, como mostra a seção seguinte.
- **O que isso muda na resposta à pergunta de pesquisa.** "Dá para equilibrar sem destruir
  as identidades funcionais?" fica mais afirmativa: com as mesmas gerações, τ sobe de
  +0,281 para +0,522 e a Layer 3 de 3 para 4, sem perder equilíbrio. A régua funcional —
  a que a pergunta nomeia — quase dobra, e continua bem acima com o mesmo custo (+0,313 do
  AG escalar com as lutas do híbrido).
- **Ressalva:** a configuração (split 0,5, carregando a fronteira inteira) veio do
  desempate de simplicidade, não de evidência; no orçamento reduzido nenhum braço passou
  no filtro de equilíbrio e a ordenação entre splits não transferiu. Afirmar que 0,5 é o
  **melhor** split exigiria um sweep no orçamento inteiro, que não foi feito. O que está
  medido é que **este** split não cobra equilíbrio pela identidade que entrega.

### Com o mesmo custo, as duas vantagens de identidade ficam (2026-12-02)

Achado da revisão do orientador: os braços eram igualados por população e gerações, não por
custo, e o texto dizia "mesmo orçamento computacional". Com a rotação do stream, o NSGA-II
simula **1,99×** as lutas do AG escalar e o híbrido **1,50×** (`search_cost`). Uma vantagem
do braço mais barato não é afetada — o AG escalar vence o NSGA-II em equilíbrio gastando
metade —, mas as duas vantagens de **identidade** eram do braço mais caro. Os braços de mesmo
custo (`equal_cost`) as refizeram com o mesmo número de avaliações da população, na amostra
da bateria (n = 20, sementes 42–61). Cada braço repete, bit a bit, o trecho comum do braço
da bateria (conferido no `history` das 20 sementes) e muda só o ponto de parada.

| métrica | AG (150) | NSGA-II (75) | p (Holm) | Â₁₂ | AG (226) | híbrido | p (Holm) | Â₁₂ |
|---|---|---|---|---|---|---|---|---|
| `dominance_penalty` | 0,0355 | 0,0729 | 1,1 × 10⁻⁵ | 0,08 | 0,0325 | 0,0287 | 0,81 | 0,53 |
| hard-counters | 0 | 2 | 0,0023 | 0,11 | 0 | 0 | 0,63 | 0,45 |
| `drift_penalty` | 0,2473 | 0,1742 | 1,1 × 10⁻⁵ | 0,95 | 0,2362 | 0,1663 | 1,1 × 10⁻⁵ | 0,96 |
| validador L1+L2 | 11 | 14 | 0,0052 | 0,19 | 12 | 15 | 0,0041 | 0,14 |
| validador L3 | 3 | 3,5 | 0,021 | 0,29 (médio) | 2 | 4 | 0,0042 | 0,22 |
| concordância τ | 0,281 | 0,530 | 0,0025 | 0,15 | 0,313 | 0,521 | 0,0010 | 0,17 |

- **NSGA-II com as lutas do AG escalar (75 gerações):** a divisão se mantém inteira — as seis
  diferenças significativas, AG escalar nas duas de equilíbrio, NSGA-II nas quatro de
  identidade. Só a Layer 3 cai de efeito grande para médio. Metade das gerações custou ao
  NSGA-II pouco de identidade (drift 0,1742 contra 0,1445) e ele segue desequilibrado: 2,50
  hard-counters por execução, 3/20 rosters equilibrados.
- **AG escalar com as lutas do híbrido (226 gerações):** a vantagem do híbrido fica com o
  mesmo tamanho — equilíbrio sem diferença, as quatro de identidade com efeito grande,
  p_Holm ≤ 0,0042. As 76 gerações adicionais quase não movem o AG escalar: drift 0,2473 →
  0,2362, τ +0,281 → +0,313, Layer 3 3 → 2 na mediana; em equilíbrio, 18/20 rosters
  equilibrados ao fim contra 16/20.
- **Leitura.** O que separa o híbrido do AG escalar é **como** as avaliações são gastas, não
  quantas. E o AG-226 é evidência independente do **segundo estágio**: passada a
  convergência (geração ~31 nos dois braços), mais busca escalar não recupera a identidade
  perdida no primeiro.

### O ciclo era medido numa resolução em que não funcionava (2026-09-22)

Achado de método com consequência direta numa afirmação da tese. `cycle_edges_kept` vivia
no `baselines`, medido a `MULTI_RUN_SIMS` = 200 lutas por par — e a margem mediana das
arestas de um roster **equilibrado** é 0,048, contra um desvio binomial de 0,035 a 200
lutas. Nessa resolução a direção de cada aresta é cara-ou-coroa.

O que expôs isso foram os **espelhos**: cinco cópias do mesmo arquétipo, estrutura de
torneio zero por construção, marcavam **5,40/10 "mantidas" com 1,00/10 decididas**. Uma
métrica que dá acima do piso num roster sem nenhuma estrutura está medindo sorteio. E o
mesmo roster do dossiê lê **5/10 a 200 lutas e 8/10 a 16.000**.

Refeito em `src/experiments/cycle_structure.py` (16 × 1000 = 16.000 lutas por par,
σ = 0,0040), contando só as arestas **decididas** (`|WR − 0,5| > 2σ`):

| grupo | n | mantidas | decididas | mantidas **E** decididas | margem mediana | tríades |
|---|---|---|---|---|---|---|
| canônico | 1 | 6,00/10 | 10,00/10 | 6,00/10 | 0,5000 | **1,00** |
| AG escalar | 20 | 5,60/10 | 9,30/10 | 5,25/10 | 0,0481 | 3,71 |
| NSGA-II | 20 | 4,95/10 | 9,85/10 | 4,90/10 | 0,1037 | 4,17 |
| espelhos (controle de ruído) | 5 | 5,40/10 | **1,00/10** | 0,60/10 | 0,0033 | 2,59 |
| aleatórios (piso) | 30 | 4,97/10 | 10,00/10 | 4,97/10 | 0,4909 | 0,40 |

- **O veredito não mudou de sinal, mudou de qualidade.** O AG mantém **105 de 186 arestas
  decididas — 56,5%, binomial p = 0,091**; os 30 nulos ficam em 49,7% (p = 0,128,
  Â₁₂ = 0,63); o NSGA-II dá 4,90/10. A frase certa não é "destruído" nem "preservado", é
  **indistinguível do acaso**, com inclinação fraca e não significativa na direção autoral.
- **Achado novo que a resolução antiga escondia: o canônico também não tem um ciclo.**
  Realiza 6/10, e as 4 arestas que quebra são **inversões totais** (Combo Master >
  Grappler 0,002; Grappler > Rushdown 0,006; Turtle > Rushdown 0,000; Turtle > Combo
  Master 0,000). Lidas juntas: o Rushdown ganha de todos e a Turtle perde para todos —
  hierarquia, não pedra-papel-tesoura. As tríades confirmam: **1,00 de 5** no canônico
  contra 3,71 do AG e 0,40 dos aleatórios. **A estrutura cíclica não foi destruída pelo
  equilíbrio; ela nunca existiu no motor.** Isso reforça o argumento já registrado em
  [02](02-canonical-cycle.md): não se preserva o que a premissa não tinha.
- **Quem produz não-transitividade é o AG**, com ressalva: minimizar o termo global
  **favorece** intransitividade (numa ordem estrita o primeiro personagem fica acima de 50%
  global), então as 3,71 tríades são em boa parte consequência do objetivo, não evidência
  independente dele. O que o objetivo não implica é as arestas seguirem
  decididas — e 9,3/10 decididas a 16.000 lutas é o que mostra isso.
- **Consequência de instrumentação:** as duas métricas saíram do `baselines` (que mede 36
  rosters a 200 lutas e não podia subir de resolução junto) para um experimento próprio,
  passo 17 da bateria. O campo `beats` fica no código: é premissa declarada e a parte
  verificável da não-circularidade. Ver [04](04-design-decisions.md), «O ciclo saiu do
  `baselines`».

## Limitações conhecidas

- O modelo de combate é uma **simplificação** de FGCs reais — sem frames de
  startup/recovery por golpe, mix-ups, neutral game, oclusão.
- **5 arquétipos** bastam para um ciclo; FGCs reais têm 10+.
- O fitness combina identidade e equilíbrio numa **soma ponderada** (escalar) ou
  **Pareto 2D** (NSGA-II) — outras formulações do trade-off são possíveis.
- O **round-robin** assume todos os arquétipos jogados igualmente — não modela
  matchmaking onde jogadores escolhem matchups favoráveis.
- **Inicialização assimétrica entre os dois algoritmos** (2026-09-16): o AG escalar
  inicia com `[canônico] + aleatórios`, o NSGA-II com população 100% aleatória. Não é
  descuido — é consequência medida da assimetria dos objetivos (ver Achados). Precisa
  ser declarado explicitamente ao comparar os dois.
- **O drift protege as cinco identidades com rigor desigual.** `defining_genes` tem 1
  gene no Combo Master (`stun`) e 4 na Turtle. Como os definidores pesam 3,0 e a RMS
  normaliza pela soma dos pesos, o Combo Master concentra **23%** do peso no gene que o
  define e a Turtle **63%** nos seus quatro. "Identidade preservada" é medida com
  exigência diferente por arquétipo — consequência de as definições terem cardinalidades
  diferentes, não erro de cálculo, mas precisa ser declarada ao comparar drift **entre**
  personagens.
- **As Layers 1-2 do validador são parcialmente endógenas** — medem o mesmo eixo
  estrutural que o `drift_penalty` otimiza. As réguas funcionais (Layer 3 e concordância)
  são *held-out*, não causalmente isoladas: cada asserção da Layer 3 é consequência quase
  direta de um gene definidor, e comportamento é downstream dos genes que o fitness move.
  A Layer 3 tem ainda só 5 bits; a concordância de ranking existe para isso.
- **A política é o que o AG menos enxerga — na escala da mutação.** Com o σ de mutação,
  dois dos três pesos ficam abaixo do piso de ruído da sensibilidade e o terceiro no
  limiar; com a janela relativa dos atributos, os três são visíveis (12–17%). A limitação
  é do passo de mutação, que é valor de projeto (ver acima). A análise é local, e muda com o indivíduo. Ver
  [05](05-methodological-validation.md).
- **Convergir não é ficar equilibrado.** `converged_at` é o primeiro disparo do gate que
  sobrevive à confirmação, num teste repetido a cada geração; a fração que termina
  equilibrada é outra métrica, e as duas vão juntas.
- **O híbrido passou por menos instrumentos que o AG escalar.** Não entrou na validação
  externa (que roda sobre `results/single_run/`, semente 42) nem no `cycle_structure`
  (grupos: canônico, AG escalar, NSGA-II, espelhos, aleatórios). As conclusões sobre ele
  vêm da família de testes e da relação de Pareto; robustez fora do laço e estrutura de
  vantagens não foram medidas. Declarado em `discussao.tex` (Limitações) desde a passada
  de 2026-11-24.

## O que ainda falta

**A base experimental está rodada.** A bateria de 2026-09-21 cobriu os 16 passos que
existiam então, sobre o motor atual e com os dois controles; o passo 17
(`cycle_structure`) foi criado e rodado em 2026-09-22, à parte. `py -m
src.tests.test_provenance` marca todo `results/` como *atual* ou *braço de experimento*, e
os achados acima são desses artefatos. Em
[`../reference/10-known-issues.md`](../reference/10-known-issues.md) restam **uma pendência
acionável** (o híbrido, abaixo), **cinco consertos adiados** que só valem junto da próxima
re-execução, e os limites estruturais, que são escopo declarado e vão para a Discussão.

**A decisão que estava em aberto foi fechada em 2026-09-23:** o híbrido NSGA-II → AG
escalar foi medido com n = 20 no orçamento inteiro e **adotado como terceiro braço do
protocolo** — mesma balança, identidade muito maior. Ver «O híbrido responde o achado do AG
escalar», acima, e [04](04-design-decisions.md) para a decisão. O que sobrou de aberto
dali é uma pergunta menor e declarada: **qual o melhor split**, que exigiria um sweep no
orçamento inteiro. O 0,5 atual veio do desempate de simplicidade.

A monografia foi reescrita em 2026-09-29 sobre essa bateria; o que falta da redação está em
[`../status/HANDOFF.md`](../status/HANDOFF.md). Os números a citar saem de `results/` e, na
monografia, de `overleaf/TCC/valores.tex` — nunca de rodadas anteriores ao motor atual, que
foram geradas sob outro modelo.
