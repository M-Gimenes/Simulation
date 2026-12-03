# Guia de estudo: o que mudou para a defesa final

Este guia complementa o `overleaf/talk-committee-2026/study-guide.md`, de 21/10/2026, e trata **só do que
é novo** desde então:

- o custo de busca e os braços de mesmo custo, de 02/12/2026;
- as mudanças da monografia na revisão do orientador;
- o deck da defesa final.

Todo o resto do guia anterior continua valendo: nenhum número da bateria de 23/09 mudou.

A fala e o tempo de cada slide estão em `script.md`, e as perguntas prováveis também; as marcadas com
**(nova)** são as deste guia. Os números vêm da monografia (`overleaf/TCC/valores.tex`, Protocolo e
Resultados). Onde há uma conta feita só para entender, o texto avisa.

## Sumário

1. [O que mudou, em uma página](#1-o-que-mudou-em-uma-página)
2. [Mesmas gerações não são mesmo custo](#2-mesmas-gerações-não-são-mesmo-custo)
3. [Os braços de mesmo custo](#3-os-braços-de-mesmo-custo)
4. [O que os braços de mesmo custo mostram](#4-o-que-os-braços-de-mesmo-custo-mostram)
5. [As outras mudanças na monografia](#5-as-outras-mudanças-na-monografia)
6. [O deck novo](#6-o-deck-novo)
7. [O que não afirmar: acréscimos](#7-o-que-não-afirmar-acréscimos)
8. [Glossário: acréscimos](#8-glossário-acréscimos)

## 1. O que mudou, em uma página

**A bateria ganhou cinco passos (20 a 24), em 02/12/2026:**
- dois braços de mesmo custo: o AG escalar com 226 gerações e o NSGA-II com 75;
- as duas comparações que eles permitem;
- uma tabela de custo por braço.

Nenhum número anterior se mexeu. Os braços novos rodam com as mesmas sementes e repetem, bit a bit,
as gerações que têm em comum com a bateria; só param em outro ponto.

**A pergunta que eles respondem:** as vantagens de identidade do NSGA-II e do híbrido sobre o AG
escalar vêm de gastar mais avaliações? **Não.** As duas se mantêm com o mesmo número de avaliações.

**A monografia mudou em cinco lugares:**
- o objetivo 4 fala em "mesma população e mesmo número de gerações", e não mais em "mesmo orçamento
  computacional";
- o Protocolo ganhou a subseção **Custo computacional** e a tabela de custo;
- os Resultados ganharam **Comparações com o mesmo custo**, e a Discussão e a Conclusão passaram a
  citá-las;
- o Referencial ganhou sete referências novas (seção 5);
- o resumo foi reescrito, e "simetria perfeita" virou o número (1,6 ponto de 50% contra 0,7 de ruído).

**O deck:** 25 minutos, 30 slides, metade do tempo nos resultados, uma ideia por slide. Entraram os
slides 11, 12 (refeito com o custo), 15, 17, 19, 22, 25 e 26, e as reservas R1, R16 e R17 (seção 6).

## 2. Mesmas gerações não são mesmo custo

### 2.1 Por que os custos diferem

Os sorteios das lutas mudam a cada geração (o *stream* rotaciona). Uma avaliação feita em sorteios
antigos não pode ser comparada com uma feita nos novos, então todo elenco que disputa a seleção é
avaliado de novo na geração em curso.

- **AG escalar:** a seleção olha a população atual, de 300 elencos, e avalia 300 por geração.
- **NSGA-II:** a ordenação em frentes junta pais e filhos, e avalia 600 por geração.
- **Híbrido:** metade das gerações em cada regime, por isso fica no meio.

Conta para entender, coerente com a tabela: o AG avalia a população inicial e mais 300 por geração,
300 + 150 × 300 = 45.300. O NSGA-II faz 300 + 150 × 600 = 90.300. Cada avaliação de elenco são
10 pares × 150 lutas = 1.500 lutas.

### 2.2 A tabela (Protocolo, tabela de custo; reserva R16)

| Braço | Gerações | Avaliações de elenco | Confirmações por execução | Lutas (milhões) | Relação ao AG |
|---|---|---|---|---|---|
| AG escalar | 150 | 45.300 | 3,50 | 68,19 | 1,00 |
| NSGA-II | 150 | 90.300 | — | 135,45 | 1,99 |
| Híbrido | 75 + 75 | 68.100 | 5,15 | 102,28 | 1,50 |
| AG escalar de mesmo custo | 226 | 68.100 | 3,50 | 102,50 | 1,50 |
| NSGA-II de mesmo custo | 75 | 45.300 | — | 67,95 | 1,00 |

As lutas incluem dois custos próprios das fases escalares:
- a reavaliação do melhor elenco a cada geração, que alimenta o teste de convergência;
- as confirmações desse teste, de 200 lutas por par cada.

Juntos, não passam de **0,35%** de uma execução. Os controles sem o termo e sem semente custam o mesmo
que o AG escalar, salvo pelas confirmações (3,05 e 2,70 por execução). A contabilidade é derivada da
estrutura dos laços e conferida contra eles por um teste automatizado, que conta os elencos que de
fato passam pela simulação.

### 2.3 A regra de leitura

Uma vantagem medida com as mesmas gerações pode estar medindo custo. O teste é quem venceu:

| Quem vence | Exemplo | O que fazer |
|---|---|---|
| O braço **mais barato** | AG escalar contra NSGA-II em equilíbrio | Nada: a diferença de custo só reforça o resultado. O AG equilibra mais com **metade** das lutas. |
| O braço **mais caro** | NSGA-II e híbrido contra o AG escalar em identidade | Refazer a comparação com o mesmo número de avaliações. |

**Ravber et al. (2022)**, citado no Referencial (seção de elitismo e critério de parada), é o apoio:
a escolha do critério de parada pode produzir diferenças significativas na ordem entre algoritmos. Com
limite de gerações, um algoritmo que consumia 50 vezes mais avaliações por geração obteve vantagem
considerável.

## 3. Os braços de mesmo custo

Cada braço roda um algoritmo com as gerações que igualam **exatamente** as avaliações de outro braço:

- **AG escalar com 226 gerações:** 300 + 226 × 300 = 68.100, as avaliações do híbrido. Testa a
  vantagem de identidade do híbrido.
- **NSGA-II com 75 gerações:** 300 + 75 × 600 = 45.300, as avaliações do AG escalar. Testa a vantagem
  de identidade do NSGA-II.

Três detalhes que a banca pode cobrar:

1. **Mesmas sementes.** Cada braço repete as gerações iniciais do braço correspondente da bateria e
   muda só o ponto de parada. O AG de 226 gerações é o AG da bateria seguindo por mais 76 gerações; o
   NSGA-II de 75 é o NSGA-II da bateria parado na metade.
2. **Pareados pelas avaliações.** O teste é o mesmo das outras comparações (Wilcoxon pareado, Â₁₂,
   Holm sobre as seis métricas), com os braços pareados pelo número de avaliações.
3. **Lutas quase iguais, sempre contra quem está sendo testado.** As lutas diferem em menos de 0,4%,
   porque as reavaliações do melhor elenco e as confirmações variam entre braços:
   - o AG de 226 gerações simula um pouco **mais** que o híbrido (102,50 contra 102,28 milhões);
   - o NSGA-II de 75 simula um pouco **menos** que o AG (67,95 contra 68,19).

   Nos dois casos, a pequena diferença favorece o algoritmo cuja vantagem se põe à prova.

## 4. O que os braços de mesmo custo mostram

Resultados, tabela de comparações com o mesmo custo (reserva R17). Medianas; Â₁₂ é a probabilidade de
o AG escalar dar valor maior.

| Métrica | AG (150) | NSGA-II (75) | p Holm | Â₁₂ | AG (226) | Híbrido | p Holm | Â₁₂ |
|---|---|---|---|---|---|---|---|---|
| Desequilíbrio | 0,0355 | 0,0729 | 1,1·10⁻⁵ | 0,08 | 0,0325 | 0,0287 | 0,81 | 0,53 |
| Hard counters | 0 | 2 | 0,0023 | 0,11 | 0 | 0 | 0,63 | 0,45 |
| Desvio | 0,2473 | 0,1742 | 1,1·10⁻⁵ | 0,95 | 0,2362 | 0,1663 | 1,1·10⁻⁵ | 0,96 |
| Genes (de 18) | 11 | 14 | 0,0052 | 0,19 | 12 | 15 | 0,0041 | 0,14 |
| Comportamento (de 5) | 3 | 3,5 | 0,021 | 0,29 | 2 | 4 | 0,0042 | 0,22 |
| Concordância τ | 0,28 | 0,53 | 0,0025 | 0,15 | 0,31 | 0,52 | 0,0010 | 0,17 |

### 4.1 NSGA-II com metade das gerações

- **A divisão continua inteira:** as seis diferenças seguem significativas (p corrigido ≤ 0,021). O
  AG vence nas duas de equilíbrio, e o NSGA-II nas quatro de identidade.
- **Só a Camada 3 enfraquece:** o efeito cai de grande para médio (Â₁₂ = 0,29).
- **Metade das gerações custou pouca identidade:** desvio de 0,174 com 75 gerações, contra 0,145 com
  150.
- **Continua desequilibrado:** 2,5 hard counters por execução e 3 de 20 elencos equilibrados.

**Leitura:** a identidade do NSGA-II não é efeito de avaliar mais. O AG escalar, por sua vez, já
vencia em equilíbrio com metade das lutas.

### 4.2 AG escalar com 226 gerações contra o híbrido

As 76 gerações a mais quase não mudam o AG escalar:

| | 150 gerações | 226 gerações |
|---|---|---|
| Desvio | 0,2473 | 0,2362 |
| Concordância τ | 0,28 | 0,31 |
| Elencos equilibrados | 16 de 20 | 18 de 20 |

A vantagem do híbrido mantém o tamanho:
- equilíbrio não se separa (p corrigido ≥ 0,63);
- as quatro métricas de identidade favorecem o híbrido, todas com efeito grande (p corrigido ≤ 0,0042;
  desvio com Â₁₂ = 0,96, contra 0,97 com 150 gerações).

**Leitura, nas palavras da monografia:** o que distingue os dois braços é o modo de empregar as
avaliações, e não a quantidade delas. É a frase do banner do slide 25.

### 4.3 Uma evidência nova para o segundo estágio

A Discussão usa o AG de 226 gerações como mais um apoio ao segundo estágio da perda de identidade
(slide 23). Depois da convergência, a seleção gasta pressão com o ruído do desequilíbrio, e a
identidade perdida quase não volta:
- na mediana das 20 execuções, o desvio do melhor elenco vai de 0,29 na geração 30 a 0,25 ao
  fim;
- 76 gerações extras levam a mediana final só de 0,2473 a 0,2362.

Se o problema fosse falta de gerações, mais gerações devolveriam a identidade, e não devolvem.

### 4.4 O que eles **não** mostram

- **Não separam os dois estágios.** O híbrido continua sendo evidência consistente com a explicação,
  não prova dela.
- **Não calibram o híbrido.** A divisão metade e metade continua vindo do desempate por simplicidade.
- **Mesmo custo é mesmo número de avaliações de elenco, não o mesmo tempo de relógio.** O tempo
  depende da máquina e do paralelismo, e não entra em nenhuma medida.

## 5. As outras mudanças na monografia

### 5.1 As referências novas

A banca pode perguntar por qualquer uma delas. Saiba o que cada uma sustenta no texto, e só isso.

| Referência | Onde | O que a monografia usa | Cuidado |
|---|---|---|---|
| **Infil (2021)**, glossário da comunidade | Referencial, arquétipos | O *zoner* e o *grappler* como arquétipos; *rushdown* e *turtling* como estilos; o *combo*. A grade de *matchups*: 6-4 é vantagem contra a qual o lado desfavorecido "ainda pode vencer sem grande dificuldade"; 7-3, vantagem com que o favorecido vence "sem precisar correr muitos riscos", entre jogadores experientes. Base da tolerância de 0,15. | É fonte da comunidade, não acadêmica. O recorte de cinco e os valores canônicos continuam sendo construção sua. |
| **Sirlin (2014)** | Referencial, ciclo canônico | A pior falha de um jogo competitivo é uma opção dominante, seja golpe ou personagem, e toda opção precisa de uma resposta. Justifica que cada arquétipo também perca confrontos. | Sirlin **já** aplica o princípio a personagens. O que continua sendo proposta sua é transpor o princípio **cíclico** de Gingold das ações para os personagens. |
| **Rudolph (1994)** | Referencial, elitismo | Num problema estático, o AG canônico sem elitismo nunca converge para o ótimo global; as variantes elitistas convergem com probabilidade 1 quando as gerações tendem ao infinito. | Não contradiz o AG escalar longe do próprio ótimo: aqui a aptidão é ruidosa e o orçamento é finito. |
| **Ravber et al. (2022)** | Referencial, critério de parada | O critério de parada pode mudar a ordem entre algoritmos; sob limite de gerações, quem gastava 50× mais avaliações por geração levou vantagem. | Motiva os braços de mesmo custo (seção 2.3). |
| **Miettinen (1999)** | Referencial, multiobjetivo | Critérios conflitantes não têm ótimo único, e sim um conjunto de compromissos; a fronteira descreve o compromisso sem exigir pesos. | |
| **Marler e Arora (2010)** | Referencial, escalarização | Os pesos da soma fixam *a priori* o ponto do compromisso. | |
| **Das e Dennis (1997)** | Referencial, escalarização | A soma ponderada não alcança, com peso algum, pontos em regiões não convexas da fronteira. | Não afirme que a fronteira deste problema é não convexa: isso não foi investigado. |

Eiben e Smith (2015), que já estava na bibliografia, ganhou mais citações nas definições básicas do AG
(cromossomo, aptidão, seleção, elitismo); é o livro-texto, sem afirmação específica a defender.

### 5.2 Mudanças de redação que você deve repetir igual

- **"Mesma população e mesmo número de gerações"**, nunca "mesmo orçamento computacional". O orçamento
  computacional só é igual nos pares de mesmo custo.
- **"Perto da simetria, sem alcançá-la: 1,6 ponto de 50%, contra 0,7 de ruído num elenco espelho"**,
  nunca "simetria perfeita".
- O resumo agora abre pelo problema prático (equilibrar é caro e manual) e fecha com os **dois
  fatores medidos**: pressão explícita por identidade e uma busca que mantenha a diversidade sob
  avaliação ruidosa. É a frase do banner do slide 27; use as mesmas palavras.

## 6. O deck novo

### 6.1 Estrutura e tempo

| Bloco | Slides | Tempo-alvo |
|---|---|---|
| Introdução | 1–4 | 2:25 |
| Referencial | 5–7 | 2:00 |
| Metodologia | 8–13 | 5:00 |
| Resultados | 14–26 | 11:40 |
| Conclusão | 27–30 | 2:10 |
| **Total** | | **23:15** |

Os tempos deixam 1:45 de folga até os 25 minutos. Em 21/10 você levou cerca de 52 segundos por slide
sem roteiro; aqui a média é 48. Os pontos de controle e os cortes estão em `script.md`.

**O que saiu do corpo:**
- os objetivos específicos viraram R1;
- a arquitetura detalhada e a implementação viraram R2 e R6;
- o slide de fala longa sobre algoritmos genéticos e aptidão ruidosa foi fundido ao de escalarização
  e NSGA-II (slide 6).

### 6.2 Os slides novos: o que dominar em cada um

**Slide 11. Duas réguas de identidade.**
- **Afirmação:** a pergunta fala em identidade *funcional*; a régua estrutural (desvio e 18 asserções
  de genes) mede o mesmo eixo da aptidão e é parcialmente endógena; a funcional (5 asserções de
  comportamento e τ) nenhum termo da aptidão vê.
- **Pergunta provável:** "então a funcional é independente?" Não: é *held-out*, mas cada asserção de
  comportamento é consequência próxima de um gene definidor.

**Slide 12. Três algoritmos, as mesmas gerações, custos diferentes.**
- **Números:** 1,00× / 1,99× / 1,50× nas lutas; 68 / 135 / 102 milhões por execução.
- **Afirmação:** o banner diz a regra da seção 2.3.

**Slide 15. Converge rápido, mas o laço engana.**
- **Números:** 20 de 20 convergem, na geração 31 em média (entre 13 e 56); 50 das 70 vezes em que o
  melhor elenco pareceu equilibrado no laço não sobreviveram a sorteios inéditos; 16 de 20 terminam
  equilibrados.
- **Afirmação:** convergir é o primeiro sucesso confirmado, não um estado estável.

**Slide 17. O acaso já tem identidade.**
- **Figura:** as barras mostram quantos dos 30 elencos sorteados atingem cada número de asserções de
  comportamento: 6 com zero, 18 com uma, 5 com duas, 1 com três.
- **Afirmação:** o elenco da semente 42 (3 de 5; τ = 0,31) empata com o melhor sorteado (3 de 5;
  τ = 0,32), com p empírico de 0,03 e 0,06. Um elenco isolado não tem resolução para concluir; por
  isso a evidência é o controle (slide 18).

**Slide 19. O Rushdown continua rápido, mas deixa de pressionar.**
- **Números:** é o mais rápido e o de menor intervalo entre golpes em 16 de 20 execuções; o que mais
  avança, em 5 de 20; o que mais conecta golpes, em 3 de 20. A chance de avançar cai de 86% no
  canônico para 39% no AG (48% no NSGA-II, 47% no híbrido, 35% sem o termo).
- **Afirmação:** a estrutura sobrevive enquanto a função se perde, e por isso a pergunta exige a
  medida funcional. A asserção de avançar falha em três quartos das execuções de **todos** os braços:
  não é defeito só do AG escalar. Os cinco personagens se aproximam de um perfil comum, que recua
  pouco.

**Slide 22. O AG escalar não chega ao ótimo da própria função.**
- **Números:** na soma desequilíbrio + desvio, a fronteira do NSGA-II tem um ponto melhor que o do AG
  em 20 de 20 sementes no laço (medianas 0,205 contra 0,266), e em 18 de 20 com os elencos
  reavaliados.
- **Pergunta provável:** Rudolph (seção 5.1).

**Slide 25. Com o mesmo custo, tudo se mantém.** Seção 4 inteira.
- **Como ler a figura:** o eixo x é o custo em milhões de lutas; as faixas cinza marcam os pares de
  mesmo custo (68 e 102); as setas mostram o AG indo de 150 a 226 gerações e o NSGA-II de 75 a 150.

**Slide 26. O ciclo proposto não existia nem no ponto de partida.** Era a reserva R1 do deck
anterior; o conteúdo está no guia antigo, seção 12.6.
- **Números:** o canônico é uma hierarquia (Rushdown 100% global, Grappler 59%, Combo Master 50%,
  Zoner 41%, Turtle 0%), com 6 das 10 arestas e 1 tríade circular. No AG, 56,5% das arestas decididas
  seguem o ciclo (p = 0,091), com 3,7 tríades contra 0,4 dos sorteados; Grappler contra Turtle cai de
  100% para 52%.
- **Afirmação:** ciclos, sim; o ciclo proposto, não. A aptidão nunca viu a direção das vantagens.

### 6.3 As reservas novas

- **R1, objetivos específicos:** os cinco da Introdução, em cartões.
- **R16, custo de busca por braço:** a tabela da seção 2.2.
- **R17, comparações com o mesmo custo:** a tabela da seção 4.

As demais são as reservas de 21/10, renumeradas; a lista completa está em `script.md`.

## 7. O que não afirmar: acréscimos

| Não diga | Diga |
|---|---|
| "Os braços usam o mesmo orçamento computacional" | "Mesma população e mesmas gerações; as vantagens do braço mais caro foram refeitas com o mesmo número de avaliações" |
| "O NSGA-II só ganha em identidade porque avalia o dobro" | "Com o mesmo número de avaliações, as seis diferenças se mantêm" |
| "O híbrido é melhor porque gasta mais" | "Contra um AG com as mesmas avaliações, a vantagem tem o mesmo tamanho: é o modo de usar as avaliações, não a quantidade" |
| "Mesmo custo é mesmo tempo de execução" | "Mesmo número de avaliações de elenco; as lutas diferem menos de 0,4%" |
| "Com mais gerações, o AG escalar recuperaria a identidade" | "76 gerações a mais quase não a mudam (desvio 0,247 → 0,236)" |
| "Os braços de mesmo custo provam os dois estágios" | "São mais uma observação consistente com o segundo estágio" |
| "Rudolph garante que o AG elitista chega ao ótimo" | "Em problemas estáticos e no limite de infinitas gerações; aqui a aptidão é ruidosa e o orçamento é finito" |
| "A fronteira deste problema é não convexa" | Não afirme: não foi investigado. Das e Dennis entram só como limite da soma ponderada em geral |
| "Transpus o princípio da opção dominante para personagens" | "Sirlin já o aplica a personagens; a transposição proposta é a do princípio cíclico de Gingold" |
| "O Rushdown deixa de avançar por culpa do AG escalar" | "A asserção falha em três quartos das execuções de todos os braços" |

## 8. Glossário: acréscimos

- **Avaliação de elenco:** uma passagem de um elenco pelo simulador, nos 10 pares × 150 lutas. É a
  unidade de custo da busca.
- **Custo de busca:** avaliações de elenco e lutas simuladas por execução, incluindo as reavaliações
  do melhor elenco e as confirmações de convergência.
- **Braço de mesmo custo:** um algoritmo rodado com as gerações que igualam exatamente as avaliações
  de outro braço, com as mesmas sementes.
- **Critério de parada:** o que encerra a execução (número de gerações, de avaliações, estagnação). Aqui
  é sempre um número fixo de gerações; o de avaliações só é igual nos pares de mesmo custo.
- **Confirmação de convergência:** a reavaliação, com 200 lutas por par em sorteios que a busca nunca
  viu, do melhor elenco que passou no predicado de equilíbrio dentro do laço. São 3,50 por execução,
  em média, no AG escalar.
