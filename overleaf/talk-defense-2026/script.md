# Roteiro da defesa final do TCC

Defesa final à banca em 10/12/2026 (Prof. Dr. Flávio Izo e Prof. Dr. Rafael Silva Guimarães; orientador Prof. Dr. Everson Scherrer Borges): **25 minutos de fala**, seguidos da arguição.

O deck é `slides.html` (abre no Chrome, funciona sem internet). A estrutura é a do deck de 21/10, com metade do tempo nos resultados, o referencial curto e uma ideia por slide. Você fala pelos slides, sem ler: cada slide traz, nas notas da janela do apresentador, os pontos-chave (a afirmação, os números exatos e a transição). Este arquivo repete as notas e dá o tempo-alvo.

Todo número vem da monografia (`overleaf/TCC/valores.tex` e o capítulo de Resultados), isto é, da bateria de 23/09/2026, estendida em 02/12/2026 pelos braços de mesmo custo. As figuras novas (`figs/convergencia_ag.png`, `nulos.png`, `controle.png`, `otimo.png`, `mesmo_custo.png`, `pareto_esquema.png`) foram desenhadas a partir dos artefatos de `results/`; as demais vêm do deck de 21/10.

## Tempo

Os tempos-alvo somam **23:15**, deixando folga até os 25 minutos. Na apresentação de 21/10 você levou cerca de 52 segundos por slide; aqui a média é de 48.

| Bloco | Slides | Tempo-alvo |
|---|---|---|
| Introdução | 1–4 | 2:25 (10%) |
| Referencial | 5–7 | 2:00 (9%) |
| Metodologia | 8–13 | 5:00 (22%) |
| Resultados | 14–26 | 11:40 (50%) |
| Conclusão | 27–30 | 2:10 (9%) |

Marcos para conferir no relógio (tempo acumulado ao **terminar** o slide):

| # | Slide | Alvo | Acumulado |
|---|---|---|---|
| 1 | Capa | 0:20 | 0:20 |
| 2 | O contexto | 0:40 | 1:00 |
| 3 | Duas formas de errar | 0:40 | 1:40 |
| 4 | Pergunta de pesquisa | 0:45 | 2:25 |
| 5 | Equilíbrio competitivo e o ciclo | 0:40 | 3:05 |
| 6 | Escalarização, NSGA-II e aptidão ruidosa | 0:45 | 3:50 |
| 7 | Trabalhos relacionados | 0:35 | 4:25 |
| 8 | Arquitetura | 0:50 | 5:15 |
| 9 | Representação e simulador | 0:55 | 6:10 |
| 10 | A aptidão: premissa, nunca resposta | 0:55 | 7:05 |
| 11 | As duas réguas de identidade | 0:50 | 7:55 |
| 12 | Três algoritmos e o custo | 0:45 | 8:40 |
| 13 | Protocolo | 0:45 | 9:25 |
| 14 | QP1: da hierarquia ao equilíbrio | 0:50 | 10:15 |
| 15 | QP1: convergência e confirmação | 0:50 | 11:05 |
| 16 | QP1: fora do laço | 0:55 | 12:00 |
| 17 | QP2: o acaso já tem identidade | 0:45 | 12:45 |
| 18 | QP2: o controle sem o termo | 1:00 | 13:45 |
| 19 | QP2: estrutura fica, comportamento se perde | 0:55 | 14:40 |
| 20 | QP2: por que a política se perde | 0:55 | 15:35 |
| 21 | QP3: a fronteira | 0:55 | 16:30 |
| 22 | QP3: o AG longe do próprio ótimo | 0:45 | 17:15 |
| 23 | QP3: os dois estágios | 1:00 | 18:15 |
| 24 | QP3: o híbrido | 0:55 | 19:10 |
| 25 | QP3: o mesmo custo | 1:00 | 20:10 |
| 26 | O ciclo proposto | 0:55 | 21:05 |
| 27 | As três respostas | 0:45 | 21:50 |
| 28 | Contribuições | 0:45 | 22:35 |
| 29 | Limites e próximos passos | 0:40 | 23:15 |
| 30 | Obrigado | 0:00 | 23:15 |

Dois pontos de controle: ao terminar o slide 13 (fim da metodologia), o alvo é 9:25; ao terminar o slide 20 (fim da QP2), 15:35. Se estiver mais de um minuto atrás em qualquer um deles, use os cortes de "Se o tempo apertar", abaixo.

## Se o tempo apertar

Do menos ao mais custoso. Cada corte reduz o slide à afirmação do título e ao número grande.

1. **Slide 7** (trabalhos relacionados): diga só a lacuna, a última linha da tabela (~20 s).
2. **Slide 15** (convergência): só "20 de 20 convergem, mas 50 de 70 equilíbrios do laço não sobreviveram a sorteios novos; 16 terminam equilibrados" (~25 s).
3. **Slide 20** (por quê a política): só "o passo dos pesos é 4× menor, e cada mutação some no ruído; com o passo dos atributos, eles pesam mais que o atordoamento" (~25 s).
4. **Slide 13** (protocolo): só os quatro números grandes (~20 s).
5. **Slide 28** (contribuições): leia só os cinco títulos (~25 s).

Não corte: o slide 10 (sem ele a identidade na aptidão parece circular), o 18 (o controle é a evidência da QP2), o 22 e o 23 (sem eles o híbrido aparece sem motivo) e o 25 (o mesmo custo responde à primeira objeção ao híbrido).

## Código de cores

A cor só codifica o braço, como nas figuras da monografia: **azul** é o AG escalar, **laranja** o NSGA-II, **verde-água** o híbrido e **cinza-escuro** o controle sem o termo de identidade. O único outro tom é o **vermelho**, reservado a "frágil" e ao piso de ruído. Todo o resto é preto e cinza. O rótulo acima do título (QP1 · Equilíbrio, QP2 · Identidade, QP3 · Compromisso) diz a qual questão o slide responde.

## Pontos-chave por slide

### 1. Capa (0:20)

- Bom dia/boa tarde, professores. Matheus Gimenes; orientação do professor Everson.
- O trabalho aplica algoritmos genéticos ao balanceamento de personagens em jogos de luta e pergunta se é possível equilibrar um elenco sem apagar o que torna cada personagem único.

### 2. O contexto (0:40)

- Jogos digitais: US$ 188,8 bi em 2025 (Newzoo), 3,58 bi de jogadores; sobre essa base cresceram os esports.
- Com competição, o equilíbrio deixa de ser só design: se poucos personagens são viáveis, o jogo perde profundidade estratégica.
- Hoje é um ciclo manual: ajustar, testar, observar quem domina, corrigir. Caro (depende de jogadores que levem o sistema ao limite) e não termina com o lançamento.
- Há cerca de duas décadas, a computação evolutiva estuda automatizar parte desse ciclo, usando a simulação como função de avaliação.
- Transição: automatizar tem uma armadilha.

### 3. Duas formas de errar (0:40)

- Erro 1, o conhecido: um personagem forte demais, e todos passam a escolhê-lo.
- Erro 2, que aparece ao corrigir o primeiro: ajustar até ninguém dominar, e os personagens ficam parecidos.
- No limite, cópias idênticas dão equilíbrio perfeito e a escolha deixa de importar. Esse elenco espelho é a solução trivial que uso como referência.
- O desafio está entre os dois erros: equilibrar preservando a diferença.

### 4. Pergunta de pesquisa (0:45)

- Pergunta: um AG consegue equilibrar cinco arquétipos sem destruir as identidades funcionais? Funcional = como o personagem se comporta em luta, não só os números dele.
- QP1: o elenco fica equilibrado, e o equilíbrio se sustenta fora das condições em que foi otimizado?
- QP2: a identidade sobrevive além do que sobreviveria se a aptidão não tivesse nenhum termo de identidade?
- QP3: onde ficam o AG escalar, o NSGA-II e um híbrido dos dois no compromisso entre equilíbrio e identidade?
- Objetivos específicos seguem a ordem do trabalho (modelar, simular, formular a aptidão, comparar, medir fora da busca): reserva R1.

### 5. Equilíbrio competitivo e o ciclo (0:40)

- Duas leituras de equilíbrio: simetria estatística (50% em cada par) e vantagens recíprocas (Adams; Elias et al.): cada um vence alguns e perde outros.
- Gingold mostra, nas ações de um jogo de luta, que para nenhuma escolha ser imbatível as vantagens têm de formar um ciclo, como no Pedra-Papel-Tesoura.
- Levo o argumento aos personagens: cinco arquétipos, o menor elenco em que cada um vence dois e perde dois. A transposição é minha; o ciclo é hipótese, medida só no fim (slide 26).
- Para a aptidão, equilibrar é impedir que alguém domine, e não forçar 50% em cada par.

### 6. Escalarização, NSGA-II e aptidão ruidosa (0:45)

- Dois objetivos em conflito (equilíbrio e identidade): não há um ótimo único.
- Escalarização: somar com pesos fixa de antemão o ponto do compromisso. Dominância: A domina B se não é pior em nada e é melhor em algo; os não dominados formam a fronteira.
- NSGA-II (Deb et al., 2002): ordena em frentes, prefere pontos isolados, pais e filhos na mesma disputa. Knowles: separar os termos de uma soma preserva diversidade, a ideia do híbrido.
- Aptidão por simulação é variável aleatória: a seleção passa a premiar sorte (Jin e Branke). Defesas: números aleatórios comuns e reavaliar o resultado final.

### 7. Trabalhos relacionados (0:35)

- Busca aplicada ao balanceamento há duas décadas (geração de conteúdo baseada em busca, Togelius et al.).
- Hom e Marks: regras de jogos de tabuleiro. Browne e Maire: jogos inteiros, avaliados por medidas externas à aptidão, princípio que adoto.
- Mais próximo: Chen et al., raças de um MMORPG em combate por turnos. Volz et al.: multiobjetivo num jogo de cartas.
- Lacuna: nenhum trata luta em tempo real, formula equilíbrio contra identidade, nem mede se a identidade sobrevive.

### 8. Arquitetura (0:50)

- Duas camadas: a simulação decide as lutas sem conhecer os objetivos; a otimização a usa como caixa-preta.
- Perfis canônicos são a premissa: referência do desvio e, no AG escalar, semente da geração zero ao lado de 299 elencos sorteados.
- Na mesma geração, todos os elencos enfrentam os mesmos sorteios, semeados luta a luta; os sorteios mudam a cada geração, para a busca não se ajustar a eles.
- Operadores: elitismo de 10%, torneio de 3, cruzamento que passa cada personagem inteiro de um pai, mutação gaussiana em 5% dos genes, com passo 4× menor nos pesos (isso volta nos resultados).
- Tudo o que é medido no fim nunca volta ao laço.

### 9. Representação e simulador (0:55)

- Cada personagem tem 11 genes: 8 atributos (vida, dano, intervalo entre golpes, alcance, velocidade, atordoamento, repulsão, agarrão), o que ele pode fazer, e 3 pesos, o que ele tende a fazer.
- Decisão central: dois canais. A postura (avançar, recuar, guardar) é sorteada com probabilidade proporcional aos pesos e mantida por um tick de 5 sub-ticks; é a única fonte de aleatoriedade.
- O ataque é uma regra: sai quando a recarga terminou, o oponente está ao alcance e o personagem não está guardando. Isso faz do controle de distância uma estratégia: o Zoner ataca recuando.
- A guarda reduz o dano em 40%; o agarrão rompe a guarda (só contra quem guarda).
- O indivíduo do AG é o elenco inteiro: 55 genes, avaliado em 10 confrontos de 150 lutas.

### 10. A aptidão: premissa, nunca resposta (0:55)

- A linha que evita a circularidade: a aptidão pode conter o que cada arquétipo é (premissa); nunca quem deve vencer quem nem se equilíbrio e identidade são compatíveis (resposta).
- Desequilíbrio, três termos: principal, a distância de cada taxa global a 50% (RMS); secundários, confrontos acima de 65% (entre o 6-4 saudável e o 7-3 de um counter) e lutas decididas por massacre. Todos cegos à direção.
- Desvio: distância de cada gene ao canônico, normalizada pela faixa, com peso 3 nos genes definidores (ex.: alcance do Zoner, agarrão do Grappler).
- É penalidade, não restrição: pode perder a disputa, e perde (o AG termina com 11 de 18 asserções estruturais).
- AG escalar soma com pesos iguais (λ = 1, o joelho de uma varredura); NSGA-II minimiza os dois separados.

### 11. As duas réguas de identidade (0:50)

- A pergunta fala em identidade funcional, então são duas réguas, uma de cada lado da linha premissa/resposta.
- Estrutural: o desvio e 18 asserções sobre genes (13 entre personagens, 5 no mesmo personagem). Mede o mesmo eixo do termo de desvio, então é parcialmente endógena: superar os nulos nela é esperado.
- Funcional: 5 asserções de comportamento (Zoner luta mais longe, Rushdown conecta mais golpes, Turtle escolhe mais defesa, Combo Master atordoa mais, Grappler causa mais dano através da guarda). Empate conta contra.
- Concordância τ: τ-b de Kendall entre a ordem canônica e a do elenco nas 10 métricas de comportamento; 1 é a ordem canônica, 0 é o acaso.
- É held-out, não independente: cada asserção de comportamento é consequência próxima de um gene definidor.

### 12. Três algoritmos e o custo (0:45)

- AG escalar: soma dos dois termos; o canônico entra na geração 0.
- NSGA-II: dois objetivos por dominância; população inicial sorteada (o canônico, com desvio zero, ficaria imortal na primeira frente). Entra nos testes pelo ponto da fronteira que minimiza a mesma soma (scalar_optimum), escolhido antes da bateria.
- Híbrido: metade das gerações em NSGA-II, depois AG escalar semeado com a fronteira. Ideia de Knowles: separar os termos protege a diversidade no início.
- Mesma população e gerações, mas não o mesmo custo: o NSGA-II reavalia pais e filhos (1,99× as lutas; 135 contra 68 milhões por execução) e o híbrido faz 1,50×.
- Por isso, toda vantagem do braço mais caro é refeita com o mesmo número de avaliações (slide 25).

### 13. Protocolo (0:45)

- 20 execuções por braço, sementes 42 a 61, as mesmas em todos: a mesma semente fixa população inicial, operadores e sorteios, então o desenho é pareado. 20 é o menor n com ≥ 80% de poder para efeito grande.
- Teste: Wilcoxon pareado, tamanho de efeito Â12 e correção de Holm sobre uma família fixa (desequilíbrio, hard counters, desvio, asserções de genes, de comportamento e τ).
- Controles: o AG escalar sem o termo de identidade (λ = 0) e sem a semente canônica; um fator trocado de cada vez. Mesmo custo: NSGA-II com 75 gerações e AG com 226.
- Elencos finais reavaliados com 1.000 lutas por par em sorteios inéditos, e lidos contra 35 modelos nulos (5 espelhos e 30 sorteados).
- Transição: os resultados, na ordem das três questões.

### 14. QP1: da hierarquia ao equilíbrio (0:50)

- O canônico, à esquerda, é uma hierarquia: o Rushdown vence praticamente tudo, o Turtle nada; 9 de 10 pares são hard counters, desequilíbrio 1,28 (nível de elenco sorteado).
- À direita, a média das 20 execuções do AG escalar: todos os confrontos entre 46% e 54%. Desequilíbrio mediano 0,036, reavaliado com 1.000 lutas por par.
- Perto da simetria, mas não nela: as taxas globais ficam a 1,6 ponto de 50%, contra 0,7 de puro ruído num elenco espelho.

### 15. QP1: convergência e confirmação (0:50)

- Convergir exige o predicado de equilíbrio (todo personagem entre 40% e 60% global, nenhum par além de 65%) no laço E numa reavaliação com sorteios que a busca nunca viu.
- O desequilíbrio do melhor elenco cai mais de uma ordem de grandeza em 30 gerações (0,68 → 0,030) e oscila num patamar, como esperado com a rotação dos sorteios.
- Todas as 20 convergem, em média na geração 31 (entre 13 e 56).
- Mas das 70 vezes em que o melhor elenco pareceu equilibrado no laço, 50 não sobreviveram aos sorteios inéditos: a busca se ajusta aos sorteios que viu. Por isso a confirmação.
- Convergir é o primeiro sucesso confirmado, não um estado estável: ao fim, 16 de 20 estão equilibrados.

### 16. QP1: fora do laço (0:55)

- Equilibrar no laço não basta. Validação externa do elenco da semente 42: 10 sementes inéditas, 5.000 lutas por par, cada taxa classificada pelo intervalo de Wilson de 95% contra a faixa.
- Replica: desequilíbrio 0,033 fora do laço (0,025 dentro). É o único dos 4 elencos testados que replica (scalar_optimum e joelho do NSGA-II e o canônico falham).
- Mudando uma regra de combate por vez: robusto em 4 de 8, inconclusivo em 2, frágil em 2: campo 80 (Zoner vence Turtle em 68,8%) e persistência 6 (Combo Master vence Turtle em 69,4%).
- Leitura: equilíbrio real, ajustado à escala de tempo da política. Resposta à QP1: sim.

### 17. QP2: o acaso já tem identidade (0:45)

- Nenhuma métrica de identidade tem piso zero. Medi o piso com 35 elencos nulos: 5 espelhos e 30 sorteados.
- O sorteado médio satisfaz 1 de 5 asserções de comportamento e tem τ próximo de zero; mas o melhor dos 30 chega a 3 de 5 e τ de 0,32.
- O elenco do AG da semente 42 tem 3 de 5 e τ de 0,31: empata com o melhor nulo (p = 0,03 e 0,06).
- Diante de nulos, um elenco isolado não tem resolução para concluir. A evidência tem de vir de um controle otimizado: o mesmo AG, sem o termo de identidade.

### 18. QP2: o controle sem o termo (1:00)

- O mesmo algoritmo, a mesma amostra e as mesmas gerações, sem o termo de desvio.
- Perde identidade nas 4 métricas, todas com efeito grande e p corrigido ≤ 0,0044, e cai na linha dos sorteados: desvio 0,41 (sorteado 0,42), 6 asserções de genes, 1 de comportamento, τ de −0,03 (média +0,007).
- No equilíbrio, os braços não se separam: 0,036 contra 0,043, p bruto 0,030, p de Holm 0,059. A identidade não custou equilíbrio mensurável; não digo que ela melhore o equilíbrio.
- Se perguntarem: com 200 lutas por par essa diferença aparecia significativa; com 1.000, os mesmos elencos deixaram de separar (reserva R12).
- A identidade que sobrevive se deve ao termo, mas é parcial: 3 de 5. O que se perde?

### 19. QP2: estrutura fica, comportamento se perde (0:55)

- Olhando asserção por asserção: o AG preserva o ritmo do Rushdown, que é o mais rápido e o de menor intervalo entre golpes em 16 de 20 execuções.
- Mas ser o que mais avança vale em só 5 de 20, e em todos os braços fica em 4 ou 5 de 20; o Combo Master passa a avançar mais que ele em 10 das 20 execuções do AG.
- O Rushdown canônico avança em 86% das intenções; no AG escalar, em 39% (48% no NSGA-II, 47% no híbrido). Os cinco personagens se aproximam de um perfil comum, que recua pouco.
- Consequência funcional: ele é o que mais conecta golpes em só 3 de 20. A estrutura sobrevive enquanto a função se perde, e por isso a pergunta exige a medida funcional.

### 20. QP2: por que a política se perde (0:55)

- Análise de sensibilidade no elenco da semente 42: desloca cada gene um desvio de mutação para cada lado. O alcance move a taxa global em 30,8 pontos; o piso de ruído medido é 3,5.
- No passo atual, os três pesos movem de 2,9 a 4,8 pontos: FRENTE e GUARDA ficam abaixo do ruído, RECUAR no limite.
- Com a mesma janela relativa dos atributos (10% da faixa), os pesos movem de 12 a 17 pontos, acima do atordoamento (10,4). A política pesa no combate.
- O passo 4× menor, escolhido para dar inércia à estratégia, faz cada mutação sumir no ruído; o termo de desvio, exato mas pequeno a cada passo, é encoberto pelo ruído do equilíbrio.
- Lição prática: calibrar o passo de cada parâmetro contra o ruído da avaliação. Fecha a QP2: em parte, e graças ao termo.

### 21. QP3: a fronteira (0:55)

- Cada linha cinza é a fronteira final de uma execução do NSGA-II; azul, o AG escalar; laranja, o scalar_optimum; X, o controle sem o termo; estrela, o canônico.
- Teste pareado contra o scalar_optimum: as 6 métricas significativas, todas com efeito grande (p corrigido ≤ 0,0027). O AG vence o equilíbrio (0,036 contra 0,076; 0 contra 3 counters); o NSGA-II, a identidade (desvio 0,14 contra 0,25; τ 0,54 contra 0,28).
- O NSGA-II deixa 2,8 counters por elenco e nenhum elenco equilibrado; o AG fica além da ponta de equilíbrio da fronteira em 19 de 20, e faz isso com metade das lutas.
- Por semente, os dois são mutuamente não dominados em 18 de 20. Mas não ser dominado é diferente de ser ótimo…

### 22. QP3: o AG longe do próprio ótimo (0:45)

- Na soma desequilíbrio + desvio, que é exatamente a aptidão do AG escalar, a fronteira do NSGA-II tem um ponto melhor que o dele em 20 das 20 sementes (medianas 0,205 contra 0,266, no laço).
- Como o laço favorece o AG, refiz com os elencos reavaliados: o scalar_optimum é melhor em 18 de 20.
- O AG termina num extremo do compromisso, longe do ponto que a própria função preferiria. Por quê?

### 23. QP3: os dois estágios (1:00)

- Réplica instrumentada da execução de semente 42, que registra o desvio de toda a população a cada geração.
- Estágio 1, sem ruído envolvido: no início as diferenças de equilíbrio são grandes e a soma privilegia esse termo. O canônico e os vizinhos, desequilibrados, perdem; o canônico sai na geração 3, e o menor desvio da população sobe a 0,17 na geração 7 e 0,24 na 20, num aglomerado de 0,045.
- Estágio 2, depois da convergência (~geração 30): o desvio é exato, o desequilíbrio é amostrado, e o ruído dele é ~60× o ganho de identidade por geração. É a aptidão ruidosa do referencial: a seleção premia sorte e a identidade perdida quase não volta.
- Duas observações a favor: a degradação laço → reavaliação acompanha o peso do termo ruidoso (2,33 sem o termo, 1,80 no AG, 1,25 no NSGA-II), e a confirmação recusou 71% dos equilíbrios.
- Se a explicação vale, proteger a identidade no início deveria ajudar: é o híbrido.

### 24. QP3: o híbrido (0:55)

- Na fase de Pareto, o elenco de menor desvio nunca é dominado, então nunca é descartado (a multiobjetivização de Knowles); a fase escalar recebe uma população de desvio baixo.
- Contra o AG escalar: equilíbrio igual (Â12 de 0,51 e 0,49, p corrigido 1,00; 16 de 20 equilibrados nos dois); identidade melhor nas 4 métricas, efeito grande, p corrigido ≤ 0,0058. A concordância quase dobra: 0,28 → 0,52.
- Chega perto da identidade do NSGA-II (desvio 0,17 contra 0,14) sem os counters dele (0,25 contra 2,80). E termina perto do ótimo da própria função: a fronteira só é melhor em 3 de 20 sementes.
- O preço é a velocidade: converge na geração 98 contra 31 (a fase escalar, depois de iniciada, leva ~23 gerações).
- E o custo: o híbrido faz 1,5× as lutas. A comparação justa é o próximo slide.

### 25. QP3: o mesmo custo (1:00)

- Faixas cinza = mesmo custo. NSGA-II com 75 gerações faz as mesmas 45.300 avaliações do AG: as 6 diferenças continuam significativas; τ 0,53 contra 0,28, e continua desequilibrado (2,5 counters, 3 de 20 equilibrados).
- AG escalar com 226 gerações faz as 68.100 avaliações do híbrido. As 76 gerações a mais quase não mudam nada: τ 0,28 → 0,31, desvio 0,247 → 0,236, 18 de 20 equilibrados.
- Híbrido contra esse AG: equilíbrio não se separa (p corrigido ≥ 0,63); identidade melhor nas 4 métricas, efeito grande, p corrigido ≤ 0,0042.
- As 76 gerações que não devolvem identidade são evidência independente do segundo estágio.
- As lutas dos pares diferem menos de 0,4%, sempre contra o algoritmo cuja vantagem se testa.

### 26. O ciclo proposto (0:55)

- Teste com 16.000 lutas por par, contando só arestas decididas (margem acima de 2σ); com 200 lutas, até os espelhos pareciam manter o ciclo.
- O canônico realiza só 6 das 10 arestas, e as 4 que quebra são inversões completas (o Grappler vence o Rushdown em 0,6%): Rushdown no topo, Turtle na base, 1 tríade circular. Uma hierarquia.
- Duas explicações: a calibração exigiu desequilíbrio, não um ciclo; e o modelo omite as mecânicas de várias vantagens clássicas (janelas de punição, combos), então a vantagem vira taxa de dano.
- Os elencos do AG são muito não transitivos (3,7 tríades, contra 0,4 dos sorteados), o que o termo global favorece; mas na direção proposta são 56,5% das arestas, sem diferença do acaso (p = 0,091).
- É o esperado de uma aptidão cega à direção e reforça que o ciclo não foi codificado: a busca não foi recompensada nem por produzi-lo nem por destruí-lo.

### 27. As três respostas (0:45)

- QP1: sim. Converge em todas as execuções, perto da simetria, e replica fora do laço; sensível a 2 de 8 regras.
- QP2: em parte, e graças ao termo. Sem ele, a identidade cai ao nível do acaso sem ganho de equilíbrio; com ele, a política é o que mais se perde.
- QP3: o compromisso é real, mas menor do que o AG escalar sugere. O híbrido recupera identidade sem custo de equilíbrio, inclusive contra um AG com o mesmo número de avaliações.
- Resposta geral: é possível equilibrar sem destruir as identidades, desde que haja pressão explícita por identidade e uma busca que mantenha a diversidade sob avaliação ruidosa.

### 28. Contribuições (0:45)

- 1. Formulação não circular: separa premissa de resposta; a identidade estrutural entra como penalidade que pode perder, e a funcional é medida por métricas que a busca não vê.
- 2. Evidência controlada: o contrafactual sem o termo mostra que a identidade preservada se deve a ele, sem custo mensurável de equilíbrio.
- 3. Uma falha da seleção escalar sob ruído, em dois estágios; o compromisso que ela mostra é um limite superior do custo da identidade, e o híbrido recupera boa parte com o mesmo custo.
- 4. A perda de identidade localizada na política, decidida pelo passo de mutação somado ao ruído, e não pela relevância do parâmetro.
- 5. Lições de método: piso medido para cada métrica, resolução à altura da margem e cada número rastreável até o artefato que o produziu.

### 29. Limites e próximos passos (0:40)

- O modelo ainda é simples: combate abstrato, sem animações, combos ou janelas de punição; o ciclo não se realiza nem no canônico.
- O equilíbrio foi medido contra uma política fixa: nenhum oponente tenta explorar o elenco. É a objeção mais forte, e coevoluir oponentes é o teste natural.
- Próximos passos saem dos achados: calibrar o passo da política contra o ruído, políticas que dependam do estado da luta, oponentes que coevoluem e calibrar o híbrido no orçamento completo.
- O código é aberto e está no GitHub. Obrigado.

### 30. Obrigado (0:00)

- Sem fala. O QR code fica na tela durante a arguição.

## Slides de reserva

Ficam depois do "Obrigado" e não contam no tempo. O slide **Reservas** é o índice: um botão por reserva, agrupado pela questão a que responde. Chega-se a ele pelo botão do "Obrigado" ou pela tecla **R** de qualquer slide. Em cada reserva, **Índice** volta à lista e **Voltar** (ou Backspace) refaz o caminho até o slide de onde você saiu: se uma pergunta chega no slide 18, R → R10 → Backspace → Backspace devolve você ao 18.

- **R1**: objetivos específicos
- **R2**: arquitetura em detalhe (laço evolutivo, operadores)
- **R3**: combate em detalhe
- **R4**: perfis canônicos (genes definidores em negrito)
- **R5**: as duas penalidades e as duas formulações
- **R6**: implementação (Numba, lutas por execução, rastreabilidade)
- **R7**: parâmetros e o que sustenta cada valor
- **R8**: convergência, medianas das 20 execuções
- **R9**: validação externa, 4 elencos em 9 condições
- **R10**: modelos nulos
- **R11**: as seis métricas da família por braço
- **R12**: lição de método: 200 contra 1.000 lutas por par
- **R13**: sensibilidade de todos os genes
- **R14**: AG escalar contra NSGA-II e híbrido (testes)
- **R15**: representantes da fronteira
- **R16**: custo de busca por braço
- **R17**: comparações com o mesmo custo
- **R18**: o ciclo em detalhe (arestas e tríades)

## Perguntas prováveis

As respostas usam o que a monografia sustenta. Onde ela não investiga, a resposta diz isso. As marcadas
com **(nova)** tratam do que entrou depois de 21/10: o custo de busca, os braços de mesmo custo e as
referências novas do Referencial. O `study-guide-update.md` explica esse material com mais calma.

### Custo e mesmo custo

**(nova) O NSGA-II não faz o dobro de avaliações? A comparação é justa?**
Faz: 1,99 vez as lutas do AG escalar (135 contra 68 milhões por execução), e o híbrido 1,50 vez.
Mesma população e mesmas gerações igualam o número de elencos novos que cada busca experimenta, mas
não o custo. Por isso a regra é esta:
- quando vence o braço mais barato, a diferença de custo só reforça o resultado (o AG escalar vence em
  equilíbrio com metade das lutas);
- quando vence o mais caro, refiz a comparação com o mesmo número de avaliações.

As duas vantagens de identidade se mantêm: a do NSGA-II com 75 gerações, e a do híbrido contra um AG
escalar com 226 gerações. Ravber et al. (2022) mostram que o critério de parada pode mudar a ordem
entre algoritmos, e é esse risco que os braços de mesmo custo afastam. (Slides 12 e 25; R16, R17.)

**(nova) Por que o NSGA-II reavalia os pais?**
Porque os sorteios mudam a cada geração. O NSGA-II ordena pais e filhos juntos, e eles só podem ser
comparados se avaliados nos mesmos sorteios. Assim, cada geração avalia 600 elencos (300 pais e 300
filhos), contra 300 do AG escalar. O AG escalar também reavalia a população a cada geração, pelo mesmo
motivo.

**(nova) De onde vêm 226 e 75 gerações?**
São as gerações que igualam exatamente as avaliações de elenco de outro braço:
- AG escalar com 226 gerações: 68.100 avaliações, as do híbrido;
- NSGA-II com 75 gerações: 45.300, as do AG escalar.

Com a mesma semente, cada um repete as gerações iniciais do braço correspondente da bateria e muda só
o ponto de parada.

**(nova) Por que igualar avaliações, e não lutas?**
A avaliação de um elenco é a unidade da busca: são sempre 10 pares × 150 lutas. As lutas diferem só
pelas reavaliações do melhor elenco e pelas confirmações de convergência, que somam no máximo 0,35% de
uma execução. Por isso os pares de mesmo custo diferem em menos de 0,4% das lutas, e sempre em
desfavor do algoritmo cuja vantagem está sendo testada. (R16.)

**(nova) Com mais gerações, o AG escalar não alcançaria o híbrido?**
Não. As 76 gerações a mais quase não mudam a identidade:
- desvio: 0,247 → 0,236;
- concordância: 0,28 → 0,31.

O híbrido continua melhor nas quatro métricas de identidade, com efeito grande (p corrigido ≤ 0,0042),
sem diferença de equilíbrio (p corrigido ≥ 0,63). Isso é também evidência independente do segundo
estágio: depois da convergência, a identidade perdida quase não volta. (Slide 25.)

**(nova) E o NSGA-II com metade das gerações?**
Mantém as seis diferenças significativas, com concordância de 0,53 contra 0,28 do AG escalar. Só o
efeito na Camada 3 cai de grande para médio (Â₁₂ = 0,29). A metade das gerações custou pouca
identidade (desvio 0,174 contra 0,145 com 150), e o NSGA-II continua desequilibrado: 2,5 counters por
elenco e 3 de 20 elencos equilibrados.

**(nova) O AG elitista não converge para o ótimo (Rudolph, 1994)? Como ele fica longe do próprio ótimo?**
O resultado de Rudolph vale para problemas estáticos e no limite de infinitas gerações. Aqui a aptidão
é amostrada, com um termo ruidoso, e o orçamento é finito; então não há contradição. O que a monografia
mostra é que, sob ruído e com 150 gerações, a seleção escalar termina num extremo do compromisso: a
fronteira tem um ponto melhor na soma em 20 de 20 sementes.

### Formulação e identidade

**A identidade está na aptidão. O resultado não é circular?**
A aptidão contém o que cada arquétipo *é* (os perfis canônicos), que é a premissa. Nunca contém quem
deve vencer quem, que é a resposta: os três termos do desequilíbrio usam só a distância a 50% e não
dizem qual lado deveria ganhar.

O termo de desvio é penalidade, não restrição, e perde boa parte das disputas: o AG escalar termina
com 11 das 18 asserções sobre genes, contra 18 do canônico. A identidade *funcional*, que responde à
pergunta, é medida por métricas de comportamento que nenhum termo da aptidão vê. (Slides 10 e 11, R5.)

**Então por que as asserções sobre os genes não bastam como evidência?**
São parcialmente endógenas: medem o mesmo eixo que o termo de desvio, e qualquer busca com esse termo
supera os nulos nelas. Por isso a evidência vem das asserções de comportamento e da concordância τ,
lidas contra o controle sem o termo, e não contra os nulos. Um elenco isolado empata com o melhor nulo
(3 de 5, e τ de 0,31 contra 0,32). (Slides 17 e 18.)

**O que são as asserções e o τ?**
O validador tem 23 asserções:
- 13 sobre genes entre personagens (o Rushdown é o mais rápido, o Turtle tem mais vida);
- 5 sobre genes de um mesmo personagem;
- 5 de comportamento: o Zoner luta mais longe, o Rushdown conecta mais golpes, o Turtle escolhe mais
  defesa, o Combo Master atordoa mais e o Grappler causa mais dano através da guarda.

Empate conta contra. O τ é o τ-b de Kendall entre a ordem canônica e a ordem do elenco nos 5
personagens, em cada uma das 10 métricas de comportamento, em média: 1 é a ordem canônica, 0 é o acaso.

**Os arquétipos têm base na literatura?**
Os nomes e os planos de jogo vêm da comunidade competitiva: o glossário da Infil (2021) descreve o
*zoner* e o *grappler* como arquétipos, e o *rushdown* e o *turtling* como estilos. Não há uma
taxonomia acadêmica consolidada. O recorte de cinco e os valores canônicos são construção do autor e
funcionam como premissa (R4); o ciclo é hipótese, testada depois (slide 26, R18).

**O Gingold fala de personagens?**
Não. O ciclo dele é entre ações dentro da luta: golpe, defesa e o agarrão que vence a defesa. Sirlin
(2014) aplica a personagens o princípio de que a pior falha de um jogo competitivo é uma opção
dominante, e de que toda opção precisa de uma resposta. A extensão do ciclo de Gingold a cinco
arquétipos é deste trabalho. (Slide 5.)

**(nova) Por que a tolerância do hard counter é 65%?**
Vem da grade de *matchups* da comunidade (Infil, 2021):
- 6-4 é uma vantagem contra a qual o lado desfavorecido ainda vence sem grande dificuldade;
- 7-3 é uma vantagem com a qual o favorecido vence sem correr muitos riscos.

0,15 de distância a 50% fica entre os dois e fora de um ponto da grade. Com o ruído binomial da busca,
um 6-4 verdadeiro dispara o alarme em 10,6% das vezes, e um 7-3 verdadeiro é pego em 90,9%. (R7.)

**Por que λ = 1?**
Saiu de uma varredura da razão λ_drift/λ_dom em orçamento reduzido:
- até 1, o desequilíbrio fica estável (0,041 a 0,044 com λ de 0,25, 0,5 e 1) e a identidade melhora;
- acima de 1, a identidade melhora, mas o desequilíbrio sobe para 0,183 (λ = 2) e 0,356 (λ = 4).

É o joelho da curva. Só a razão importa, porque o torneio depende apenas da ordem entre as aptidões.
(R7.)

**Identidade e equilíbrio são antagônicos, então?**
No peso adotado, não de forma mensurável: tirar o termo de identidade não melhora o equilíbrio
significativamente (0,043 contra 0,036, p de Holm 0,059). O antagonismo aparece além desse peso, na
varredura, e na fronteira do NSGA-II. A frase defensável é "a identidade não custou equilíbrio
mensurável", não "a identidade melhora o equilíbrio". (Slide 18, R12.)

**(nova) O Rushdown que não avança mostra homogeneização?**
Na política, em parte, sim: os cinco personagens se aproximam de um perfil comum que recua pouco, e a
asserção "o Rushdown é o que mais avança" falha em três quartos das execuções de todos os braços. Os
genes estruturais sobrevivem (ritmo do Rushdown em 16 de 20). A diferenciação entre personagens, por
outro lado, não serve como evidência: elencos sorteados são dispersos sem ter identidade. (Slides 19
e 20.)

### Protocolo e medição

**Por que 150 lutas por par? Não é pouco?**
Para a busca, o desvio-padrão binomial perto de 50% é de cerca de 4 pontos, pequeno diante da
tolerância de 15 do hard counter. Para *medir* o resultado, 150 é grosseiro: o desequilíbrio de um
mesmo elenco varia 0,017 entre sorteios a 150 lutas e 0,006 a 1.000, e a régua grosseira ainda puxa o
valor para cima. Por isso a reavaliação usa 1.000 lutas por par. (R12.)

**Por que a convergência recusou tantos elencos?**
Das 70 vezes em que o melhor elenco pareceu equilibrado no laço, 50 não sobreviveram a sorteios
inéditos: a busca se ajusta aos sorteios que viu. Convergir é o primeiro sucesso confirmado de um teste
repetido a cada geração, e não um estado estável. Por isso o slide 15 mostra também os 16 de 20 que
*terminam* equilibrados.

**Por que o teste é pareado? Por que 20 execuções?**
A mesma semente fixa a população inicial, os sorteios dos operadores e os da avaliação nos dois braços,
então a execução i de um braço e a i do outro formam um bloco. O teste não pareado de Mann-Whitney dá
as mesmas conclusões. Vinte é o menor n com pelo menos 80% de poder para um efeito grande
(Â₁₂ = 0,80): 85,9%, contra 44,4% com 10.

**O AG começa com o canônico e o NSGA-II não. Isso não enviesa a comparação?**
No NSGA-II, o canônico tem desvio zero e ninguém o domina: ele e a vizinhança ficariam para sempre na
primeira frente, por mais desequilibrados que fossem. No AG, o efeito foi medido com um controle sem
semente: ele só difere no desvio (0,270 contra 0,247) e não explica a diferença entre AG e NSGA-II.

**Por que comparar com o scalar_optimum, e não com outro ponto da fronteira?**
É o ponto da fronteira que minimiza a mesma função do AG escalar, escolhido antes da bateria. Contra o
extremo de equilíbrio (best_dominance), as seis diferenças mantêm direção e significância. (R14, R15.)

**Se o NSGA-II dá a fronteira inteira, por que não basta ele?**
Nenhuma das 20 execuções termina com um elenco equilibrado: sobram 2,8 hard counters por elenco, em
média. O joelho e o ponto ideal preservam quase toda a identidade (τ de 0,70 a 0,80), mas não são
equilibrados em nenhuma execução. (R15.)

**A divisão do híbrido (metade e metade) é a melhor?**
Não foi medido. No orçamento reduzido das varreduras, nenhuma configuração passou no filtro de
equilíbrio, e a escolha caiu no desempate por simplicidade. Nesse orçamento, inclusive, a configuração
adotada preservou *menos* identidade que o AG escalar (desvio 0,255 contra 0,234). O efeito só
apareceu no orçamento da bateria. Calibrar é trabalho futuro.

**O híbrido prova a explicação dos dois estágios?**
Não: ele é consistente com ela, mas não separa os estágios. Há outras observações a favor:
- a degradação entre o laço e a reavaliação acompanha o peso que a seleção dá ao termo ruidoso (2,33
  sem o termo de identidade, 1,80 no AG, 1,25 no NSGA-II);
- a confirmação recusou 71% dos elencos que pareciam equilibrados;
- **(nova)** 76 gerações escalares a mais não devolvem a identidade.

**Por que o cruzamento troca personagens inteiros?**
Para que capacidade e estratégia de um personagem sejam herdadas juntas: o Zoner do filho vem inteiro
do pai A ou do pai B. O custo é que a recombinação dentro de um personagem fica só por conta da
mutação. (R2.)

**Por que a mutação dos pesos é quatro vezes menor?**
Para dar inércia à estratégia e evitar saltos de comportamento. O custo, descoberto nos resultados, é
que nesse passo cada mutação de política fica no nível do ruído. Com o mesmo passo relativo dos
atributos, os pesos movem a taxa de vitória em 12 a 17 pontos, acima do atordoamento (10,4).
(Slide 20, R13.)

### Ciclo, limites e reprodutibilidade

**Por que o ciclo de vantagens não aparece?**
Porque não havia ciclo a preservar. O canônico realiza só 6 das 10 arestas, e as 4 que quebra são
inversões completas: o Rushdown vence todos e o Turtle perde para todos, uma hierarquia com 1 tríade
circular de 5. Num modelo com dano fixo e sem animações nem combos, a vantagem vira taxa de dano, o que
tende a produzir hierarquias.

Nos elencos do AG, 56,5% das arestas decididas seguem a direção proposta, sem diferença do acaso
(p = 0,091). Como a aptidão é cega à direção, esse é o resultado esperado, e ele confirma que o ciclo
não foi codificado na busca. (Slide 26, R18.)

**Os elencos evoluídos são não transitivos?**
Sim, com 3,7 tríades circulares de 5, contra 0,4 dos aleatórios. Mas o termo global favorece isso,
porque numa ordem estrita o primeiro colocado fica acima de 50%; não é evidência independente.

**Qual é a principal limitação do equilíbrio?**
Ele é medido contra uma política fixa: os personagens não aprendem, e ninguém procura uma estratégia
que explore o elenco. Testar com oponentes que coevoluem é o próximo passo natural. Além disso, o
round-robin pesa os 10 pares igualmente, sem a escolha de personagens de um metagame real.

**Por que algoritmo genético, e não outro método?**
O simulador é estocástico e de caixa-preta, sem gradiente. Um método evolutivo só precisa avaliar
candidatos, e o NSGA-II estende o mesmo esquema a dois objetivos. O trabalho não compara com outras
famílias de métodos; isso está nas limitações.

**Por que NSGA-II, e não outro algoritmo multiobjetivo?**
É um dos algoritmos evolutivos multiobjetivo mais usados, e com dois objetivos a ordenação em frentes e
a aglomeração funcionam bem. O trabalho não compara algoritmos multiobjetivo entre si: compara somar
contra comparar por dominância, com os mesmos operadores de variação.

**Isso serve para um jogo real?**
Não diretamente: o combate é abstrato, são cinco arquétipos e a política é fixa. O que se transfere é
a formulação (premissa na aptidão, resposta só medida depois) e o protocolo de medição, com piso
medido, controle, mesmo custo e validação fora do laço.

**Como garantir que os números são reprodutíveis?**
Toda execução é reprodutível pela semente. Cada arquivo de resultado registra a configuração e
resumos do código do motor e da medição que o produziram. Carregar um artefato desatualizado gera
aviso, e gerar um novo a partir dele é recusado. (R6.)

**De onde vem o "150 vezes mais rápido"?**
É uma medição do projeto: o laço de combate compilado com Numba contra o mesmo laço em Python puro,
registrada em `docs/reference/09-reproducibility.md`. A monografia não cita esse número; diz só que o
laço é compilado para código de máquina. (R6.)

**Por que os números são diferentes dos do artigo da Latinoware?**
O artigo foi submetido antes da versão final do sistema: lá eram 10 genes por personagem, 21 asserções
e 10 execuções. A monografia tem o gene de agarrão (11 genes), 23 asserções, 20 execuções por braço, o
híbrido e os braços de mesmo custo. Os números citáveis são os da bateria de 23/09/2026, estendida em
02/12/2026.

## Como apresentar

Leve a pasta `talk-defense-2026` inteira: `slides.html` lê as fontes de `fonts/` e as figuras de `figs/`. Não precisa de internet.

1. Abra `slides.html` no Chrome. Clique uma vez na página e aperte **F** para tela cheia.
2. Aperte **S** para abrir a janela do apresentador. Na primeira vez, permita pop-ups para o arquivo. Arraste a janela para o notebook e deixe o deck no projetor (Windows + P → Estender). A janela mostra o slide atual e o próximo, as notas, os cortes e os pontos de controle, o cronômetro e o alvo do slide. O cronômetro começa no primeiro avanço. Quando você passa do previsto, o atraso aparece embaixo do alvo, em vermelho a partir de 1 min.
3. Teclas, nas duas janelas:
   - **→**, Espaço ou PageDown avançam; **←** ou PageUp voltam. O clicador comum funciona.
   - **número + Enter** vai ao slide (14 Enter).
   - **R** abre o índice das reservas; **Backspace** volta pelo caminho.
   - **Home** vai à capa e **End** ao Obrigado.
   - **B** apaga a tela; **?** lista os atalhos.
4. Cópia de segurança: no Chrome, Ctrl+P → Salvar como PDF, margens **Nenhuma**, **Gráficos de plano de fundo** ligado. Sai um PDF de 49 páginas, um slide por página, sem notas e sem botões.

Antes do dia, confira no projetor:

1. O deck ocupa a tela toda (ele se ajusta à resolução, com faixas brancas se a proporção não for 16:9).
2. A janela do apresentador abre e as notas aparecem.
3. O QR code do último slide abre `github.com/M-Gimenes/Simulation` (teste com o celular na tela).

Ajuste a saudação do slide 1 ao horário ("Bom dia" ou "Boa tarde").
