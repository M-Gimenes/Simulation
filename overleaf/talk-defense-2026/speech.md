# Fala corrida da defesa final

Para ler antes, não para decorar. É a mesma história do `slides.html`, slide a slide, na sua voz: as frases da fala de 21/10 onde o slide continua o mesmo, e as notas do apresentador transformadas em fala onde ele é novo. Cada título é o título que aparece na tela, então ao ver o slide você lembra o que vem. Os números são os das notas, que são os da monografia.

## A história em uma frase por bloco

1. **Introdução (1–4).** Equilibrar um elenco é caro, manual e nunca termina. Há dois erros: um personagem dominar, ou todos ficarem iguais. A pergunta é se um AG equilibra sem apagar as identidades, e ela se divide em QP1, QP2 e QP3.
2. **Referencial (5–7).** Equilibrar não é igualar. Somar os objetivos fixa o compromisso; comparar por dominância mantém a fronteira. Uma aptidão simulada tem ruído. Ninguém mediu se a identidade sobrevive.
3. **Metodologia (8–13).** A aptidão diz o que cada arquétipo é, nunca quem deve vencer. Duas réguas de identidade, três algoritmos com custos diferentes, execuções pareadas, controles e pisos medidos.
4. **Resultados (14–26).** QP1: o AG equilibra e replica fora do laço. QP2: a identidade que sobra se deve ao termo, mas a política se perde. QP3: nenhum domina o outro, mas o escalar fica longe do próprio ótimo por dois estágios, e o híbrido recupera identidade sem custo de equilíbrio, também com o mesmo custo. O ciclo proposto não existia nem no canônico.
5. **Conclusão (27–29).** Sim, desde que haja pressão explícita por identidade e uma busca que mantenha a diversidade sob ruído.

## Fala

### 1. Capa (0:20)

Bom dia (ou boa tarde), professores. Meu nome é Matheus Gimenes, e vou apresentar o meu trabalho de conclusão de curso, orientado pelo professor Everson. O trabalho aplica algoritmos genéticos ao balanceamento de personagens em jogos de luta e pergunta se é possível equilibrar um elenco sem apagar o que torna cada personagem único.

### 2. Equilibrar um elenco é caro, manual e nunca termina (0:40)

Os jogos digitais faturaram 188,8 bilhões de dólares em 2025, segundo a Newzoo, com 3,58 bilhões de jogadores, e sobre essa base cresceram os esports. Quando há competição, o equilíbrio entre personagens deixa de ser só uma questão de design: se poucos são viáveis, o jogo perde profundidade estratégica. Hoje, equilibrar é um ciclo manual: ajustar números, testar partidas, observar quem domina, corrigir e repetir. É caro, porque depende de jogadores que levem o sistema ao limite, e continua depois do lançamento, a cada atualização. Há cerca de duas décadas, a computação evolutiva estuda como automatizar parte desse ciclo, usando a simulação como avaliação. Mas automatizar tem uma armadilha.

### 3. Há duas formas de errar no balanceamento de um elenco (0:40)

A mais conhecida é deixar um personagem forte demais, e todos passam a escolhê-lo. A segunda aparece justamente ao corrigir a primeira: os números são ajustados até ninguém dominar, mas os personagens ficam parecidos. No limite, cinco cópias idênticas dão equilíbrio perfeito, e a escolha deixa de importar. Esse elenco espelho é a solução trivial, e no trabalho ele serve de referência. O desafio fica entre os dois erros: equilibrar preservando a diferença.

### 4. Pergunta de pesquisa (0:45)

Daí a pergunta: um algoritmo genético consegue equilibrar cinco arquétipos de um jogo de luta sem destruir as suas identidades funcionais? Funcional quer dizer o modo como o personagem se comporta em luta, e não só os números dele. A pergunta se divide em três. QP1: o elenco fica equilibrado, e esse equilíbrio se sustenta fora das condições em que foi otimizado? QP2: a identidade sobrevive além do que sobreviveria se a aptidão não tivesse nenhum termo de identidade? QP3: onde ficam o AG escalar, o NSGA-II e um híbrido dos dois no compromisso entre equilíbrio e identidade? Os resultados vêm nessa ordem.

### 5. Equilibrar não é igualar: as vantagens formam um ciclo (0:40)

O equilíbrio competitivo tem duas leituras. Na simetria estatística, cada personagem tem 50% contra cada outro. Nas vantagens recíprocas, de Adams e de Elias e colegas, cada um vence alguns confrontos e perde outros, sem que nenhum domine. Gingold mostra, nas ações de um jogo de luta, que para nenhuma escolha ser imbatível as vantagens precisam formar um ciclo, como no pedra-papel-tesoura. Eu levo o argumento aos personagens: cinco arquétipos são o menor elenco em que cada um vence dois e perde dois. Essa transposição é minha, então o ciclo é hipótese, e só é medido no fim. Para a aptidão, o que fica é isto: equilibrar é impedir que alguém domine o elenco, e não forçar 50% em cada confronto.

### 6. Dois objetivos em conflito: somar ou comparar por dominância (0:45)

Equilíbrio e identidade estão em conflito, então não há um ótimo único. A escalarização soma os dois com pesos, e o peso fixa de antemão o ponto do compromisso. A alternativa é a dominância de Pareto: uma solução domina outra se não é pior em nada e é melhor em algo, e as não dominadas formam a fronteira. O NSGA-II, de Deb e colegas, ordena a população em frentes e mantém a fronteira inteira. E Knowles mostrou que separar os termos de uma soma preserva diversidade: é a ideia do híbrido. Um último ponto, que volta nos resultados: aqui a aptidão vem de lutas sorteadas, então é uma variável aleatória. Como discutem Jin e Branke, o mais bem avaliado é, em parte, o mais sortudo. As defesas são dar os mesmos sorteios a todos e reavaliar o resultado final.

### 7. Trabalhos relacionados: nenhum mede se a identidade sobrevive (0:35)

Esse tipo de busca é aplicado ao balanceamento há duas décadas, no que Togelius e colegas chamam de geração de conteúdo baseada em busca. Hom e Marks evoluíram regras de jogos de tabuleiro; Browne e Maire, jogos inteiros, avaliados por medidas externas à aptidão, princípio que adoto na validação externa. O mais próximo é Chen e colegas, que equilibraram raças de um MMORPG em combate por turnos, e Volz e colegas usaram otimização multiobjetivo num jogo de cartas. Nenhum trata luta em tempo real, nenhum formula o problema como equilíbrio contra identidade, e nenhum mede se a identidade sobrevive. É nessa lacuna que o trabalho entra.

### 8. A busca usa a simulação como caixa-preta (0:50)

O sistema tem duas camadas: a simulação decide as lutas sem conhecer os objetivos, e a otimização a usa como caixa-preta. Os perfis canônicos são a premissa: a referência do desvio e, no AG escalar, a semente da geração zero, ao lado de 299 elencos sorteados. Numa geração, todos os elencos enfrentam os mesmos sorteios, semeados luta a luta, e os sorteios mudam de uma geração para outra, para a busca não se ajustar a eles. A seleção usa elitismo de 10% e torneio de três; o cruzamento passa cada personagem inteiro de um pai; e a mutação gaussiana atinge 5% dos genes, com passo quatro vezes menor nos pesos. Esse passo menor volta nos resultados. E tudo o que é medido no fim fica fora do laço: nada volta à busca.

### 9. Um simulador em que cada gene muda o resultado (0:55)

Cada personagem tem onze genes: oito atributos, como vida, dano, alcance, velocidade e agarrão, que dizem o que ele pode fazer, e três pesos, que dizem o que ele tende a fazer. A decisão central do simulador é separar dois canais. A postura, entre avançar, recuar e guardar, é sorteada com probabilidade proporcional aos pesos e mantida por um tick, de cinco sub-ticks; esse sorteio é a única fonte de aleatoriedade. O ataque é uma regra: sai quando a recarga terminou, o oponente está ao alcance e o personagem não está guardando. É isso que faz do controle de distância uma estratégia: o Zoner ataca recuando. A guarda reduz o dano em 40%, e o agarrão rompe a guarda, só contra quem está guardando. O indivíduo do AG é o elenco inteiro: 55 genes, avaliados em 10 confrontos de 150 lutas, 1.500 lutas por avaliação.

### 10. A aptidão diz o que cada arquétipo é, nunca quem deve vencer (0:55)

Esse é o ponto central da formulação. A aptidão pode conter o que cada arquétipo é, a premissa, mas nunca quem deve vencer quem, a resposta. Se eu dissesse na aptidão que o Zoner deve vencer o Grappler, estaria respondendo a pergunta com ela mesma. O desequilíbrio tem três termos. O principal é a distância de cada taxa de vitória global a 50%. Os secundários barram confrontos acima de 65%, entre o 6-4 saudável e o 7-3 de um counter, e lutas decididas por massacre. Todos usam a distância a 50%, nunca a direção. O desvio mede a distância de cada gene ao canônico, normalizada pela faixa, com peso três nos genes que definem o arquétipo, como o alcance do Zoner e o agarrão do Grappler. E é penalidade, não restrição: pode perder a disputa, e perde; o AG termina com 11 das 18 asserções sobre genes. O AG escalar soma os dois termos com pesos iguais, o joelho de uma varredura; o NSGA-II os minimiza separados. Quem vence quem, o comportamento e as regras novas ficam só para depois.

### 11. Duas réguas de identidade: os genes e o comportamento (0:50)

Como a pergunta fala em identidade funcional, uso duas réguas. A estrutural pergunta se os genes ainda são reconhecíveis: o desvio e 18 asserções sobre genes, como "o Rushdown é o mais rápido". Ela mede o mesmo eixo do termo de desvio, então é parcialmente endógena: superar elencos sorteados nela já é esperado. A funcional pergunta se o personagem ainda joga como ele: cinco asserções de comportamento, como "o Zoner luta mais longe" e "o Rushdown conecta mais golpes", em que empate conta contra; e a concordância τ, o τ-b de Kendall entre a ordem canônica e a do elenco nas 10 métricas de luta, em que 1 é a ordem canônica e 0 é o acaso. Nenhum termo da aptidão vê essa régua, e é ela que responde a pergunta. Ela é held-out, não independente: cada asserção de comportamento é consequência próxima de um gene definidor.

### 12. Três algoritmos, as mesmas gerações, custos diferentes (0:45)

O AG escalar soma os dois termos e tem o canônico na geração zero. O NSGA-II trata os dois como objetivos, por dominância, e começa de uma população sorteada, porque o canônico, com desvio zero, ficaria imortal na primeira frente. Nos testes, ele entra pelo ponto da fronteira que minimiza a mesma soma do escalar, escolhido antes da bateria. O híbrido roda 75 gerações de NSGA-II e depois 75 de AG escalar, semeado com a fronteira. Os três têm a mesma população e as mesmas gerações, mas não o mesmo custo: o NSGA-II reavalia pais e filhos e faz 1,99 vez as lutas do escalar, 135 contra 68 milhões por execução, e o híbrido faz 1,5 vez. Por isso, toda vantagem do braço mais caro é refeita com o mesmo número de avaliações.

### 13. Protocolo: execuções pareadas, controles e réguas com piso (0:45)

São 20 execuções por braço, com as sementes 42 a 61, as mesmas em todos. A mesma semente fixa a população inicial, os operadores e os sorteios, então o desenho é pareado; 20 é o menor n com pelo menos 80% de poder para um efeito grande. São sete braços: os três algoritmos; dois controles do AG escalar, um sem o termo de identidade, que é o contrafactual da QP2, e um sem a semente canônica; e dois braços de mesmo custo. O teste é o Wilcoxon pareado, com tamanho de efeito Â12 e correção de Holm sobre uma família fixa: duas métricas de equilíbrio e quatro de identidade. Os elencos finais são reavaliados com mil lutas por par, em sorteios inéditos, e lidos contra 35 elencos nulos, que dão o piso de cada métrica. Agora, os resultados, na ordem das três questões.

### 14. O AG escalar leva uma hierarquia ao equilíbrio (0:50)

Começo pela QP1. O canônico, à esquerda, é uma hierarquia: o Rushdown vence praticamente tudo, o Turtle não vence nada, 9 dos 10 pares são hard counters, e o desequilíbrio é 1,28, nível de elenco sorteado. À direita, a média das 20 execuções do AG escalar: todos os confrontos entre 46% e 54%, e o desequilíbrio mediano cai para 0,036, reavaliado com mil lutas por par. É perto da simetria, mas não nela: as taxas globais ficam a 1,6 ponto de 50%, contra 0,7 de puro ruído num elenco espelho.

### 15. Converge rápido, mas o laço engana (0:50)

Para convergir, o melhor elenco precisa estar equilibrado no laço e também numa reavaliação com sorteios que a busca nunca viu. Equilibrado quer dizer todo personagem entre 40% e 60% de vitória global e nenhum par além de 65%. O desequilíbrio do melhor elenco cai mais de uma ordem de grandeza em 30 gerações, de 0,68 para 0,030, e depois oscila num patamar, o esperado com os sorteios mudando a cada geração. As 20 execuções convergem, em média na geração 31. Mas o laço engana: das 70 vezes em que o melhor elenco pareceu equilibrado no laço, 50 não sobreviveram aos sorteios inéditos. A busca se ajusta aos sorteios que viu, e por isso existe a confirmação. E convergir é o primeiro sucesso confirmado, não um estado estável: no fim, 16 de 20 estão equilibrados.

### 16. Fora do laço, o equilíbrio se repete, mas depende das regras (0:55)

Equilibrar no laço não basta, então fiz uma validação externa com o elenco da semente 42: dez sementes inéditas, cinco mil lutas por par, e cada taxa de vitória classificada pelo intervalo de Wilson de 95% contra a faixa. Nas regras do treino, ele replica: desequilíbrio de 0,033 fora do laço, contra 0,025 dentro. Dos quatro elencos testados, o do AG escalar, dois pontos do NSGA-II e o canônico, é o único que replica. Depois, mudei uma regra do combate por vez. Ele é robusto em 4 das 8 condições, inconclusivo em 2 e frágil em 2: no campo menor, o Zoner vence o Turtle em 68,8%, e na persistência maior, o Combo Master vence o Turtle em 69,4%. É um equilíbrio real, mas ajustado à escala de tempo da política. Para a QP1, a resposta é sim.

### 17. O acaso já tem identidade (0:45)

Na QP2, o primeiro cuidado é que nenhuma métrica de identidade tem piso zero. Medi esse piso com 35 elencos nulos: 5 espelhos e 30 sorteados. O sorteado médio satisfaz 1 de 5 asserções de comportamento e tem τ perto de zero, mas o melhor dos 30 chega a 3 de 5 e τ de 0,32. O elenco do AG da semente 42 tem 3 de 5 e τ de 0,31: empata com o melhor nulo. Ou seja, um elenco sozinho, contra os nulos, não tem resolução para concluir. A evidência precisa vir de um controle otimizado: o mesmo AG, sem o termo de identidade.

### 18. Sem o termo de identidade, ela cai ao nível do acaso (1:00)

É o mesmo algoritmo, a mesma amostra e as mesmas gerações, só sem o termo de desvio. Ele perde identidade nas quatro métricas, todas com efeito grande e p corrigido de no máximo 0,0044, e cai na linha dos elencos sorteados: desvio de 0,41, contra 0,42 de um sorteado; 6 asserções de genes; 1 de comportamento; e a concordância vai de 0,28 para −0,03, praticamente zero. No equilíbrio, os dois braços não se separam: 0,036 contra 0,043, com p de Holm de 0,059. Então a identidade não custou equilíbrio mensurável; não digo que ela melhore o equilíbrio. A identidade que sobrevive se deve ao termo, mas é parcial: 3 de 5. O que se perde?

### 19. O Rushdown continua rápido, mas deixa de pressionar (0:55)

Olhando asserção por asserção, o Rushdown mostra bem. O AG preserva o ritmo dele: é o mais rápido e o de menor intervalo entre golpes em 16 das 20 execuções. Mas ser o que mais avança vale em só 5 de 20, e em todos os braços fica em 4 ou 5 de 20; o Combo Master passa a avançar mais que ele em metade das execuções. O Rushdown canônico avança em 86% das intenções; no AG escalar, em 39%. Os cinco personagens se aproximam de uma política parecida, que recua pouco. A consequência funcional é que ele é o que mais conecta golpes em só 3 de 20. A estrutura sobrevive enquanto a função se perde, e é por isso que a pergunta exige a medida funcional.

### 20. Por quê? A busca mal enxerga a política (0:55)

A análise de sensibilidade desloca cada gene do elenco da semente 42 um desvio de mutação para cada lado e mede quanto a taxa de vitória se move. O alcance move 30,8 pontos; o piso de ruído medido é 3,5. No passo atual, os três pesos movem de 2,9 a 4,8 pontos: avançar e guardar ficam abaixo do ruído, recuar no limite. Com a mesma janela relativa dos atributos, os pesos movem de 12 a 17 pontos, mais que o atordoamento, que move 10,4. Então a política pesa no combate. O passo quatro vezes menor, escolhido para dar inércia à estratégia, faz cada mutação dela sumir no ruído, e o termo de desvio, exato mas pequeno a cada passo, é encoberto pelo ruído do equilíbrio. A lição prática é calibrar o passo de cada parâmetro contra o ruído da avaliação. Isso fecha a QP2: a identidade sobrevive em parte, e graças ao termo.

### 21. Nenhum domina: o AG equilibra, o NSGA-II preserva (0:55)

Na QP3, cada linha cinza é a fronteira final de uma execução do NSGA-II; os pontos azuis são o AG escalar, os laranja o ponto da fronteira que minimiza a mesma soma, o X é o controle sem o termo e a estrela, o canônico. No teste pareado, as seis métricas são significativas, todas com efeito grande. O AG vence o equilíbrio: 0,036 contra 0,076, e zero counters contra três. O NSGA-II vence a identidade: desvio de 0,14 contra 0,25, τ de 0,54 contra 0,28. Mas o NSGA-II deixa 2,8 counters por elenco e nenhum elenco equilibrado, enquanto o AG fica além da ponta de equilíbrio da fronteira em 19 de 20 sementes, e com metade das lutas. Semente a semente, nenhum domina o outro em 18 de 20. Mas não ser dominado é diferente de ser ótimo.

### 22. Mas o AG escalar não chega ao ótimo da própria função (0:45)

Na soma de desequilíbrio e desvio, que é exatamente a aptidão do AG escalar, a fronteira do NSGA-II tem um ponto melhor que o dele em 20 das 20 sementes. Como o laço favorece o AG, refiz com os elencos reavaliados, e a fronteira continua melhor em 18 de 20. O AG escalar termina num extremo do compromisso, longe do ponto que a própria função dele preferiria. Por quê?

### 23. Por quê? A soma escalar perde identidade em dois estágios (1:00)

Para responder, fiz uma réplica instrumentada da execução da semente 42, que registra o desvio de toda a população a cada geração. A soma perde identidade em dois estágios. O primeiro não envolve ruído: no início, as diferenças de equilíbrio entre elencos são grandes, e a soma privilegia esse termo. O canônico e os vizinhos dele, desequilibrados, perdem; o canônico sai na geração 3, e o elenco mais fiel que resta já tem desvio de 0,17 na geração 7 e de 0,24 na 20. O segundo vem depois da convergência: o desvio é exato, mas o desequilíbrio é amostrado, e o ruído dele é cerca de sessenta vezes o ganho de identidade por geração. É o problema da aptidão ruidosa do referencial: a seleção premia sorte, e a identidade perdida quase não volta. Há duas observações a favor: a degradação entre o laço e a reavaliação acompanha o peso do termo ruidoso, e a confirmação recusou 71% dos equilíbrios. Se essa explicação vale, proteger a identidade no início deveria ajudar. É o híbrido.

### 24. O híbrido une a identidade do NSGA-II ao equilíbrio do AG (0:55)

Na fase de Pareto, o elenco de menor desvio nunca é dominado, então nunca é descartado, e a fase escalar recebe uma população de desvio baixo. Contra o AG escalar, o equilíbrio é igual: 16 de 20 elencos equilibrados nos dois, p corrigido de 1,00. A identidade é melhor nas quatro métricas, com efeito grande e p corrigido de no máximo 0,0058: o desvio vai de 0,25 para 0,17, e a concordância quase dobra, de 0,28 para 0,52. Ele chega perto da identidade do NSGA-II sem os counters dele, 0,25 por elenco contra 2,8, e termina perto do ótimo da própria função: a fronteira só é melhor em 3 de 20 sementes. O preço é a velocidade: converge na geração 98, contra 31. E o custo: o híbrido faz 1,5 vez as lutas, então a comparação justa é a do próximo slide.

### 25. Com o mesmo custo, as vantagens de identidade se mantêm (1:00)

As faixas cinza marcam o mesmo custo. O NSGA-II com 75 gerações faz as mesmas 45.300 avaliações do AG escalar, e as seis diferenças continuam significativas: τ de 0,53 contra 0,28, e ele continua desequilibrado, com 2,5 counters e 3 de 20 elencos equilibrados. Do outro lado, o AG escalar com 226 gerações faz as 68.100 avaliações do híbrido, e as 76 gerações a mais quase não mudam nada: τ de 0,28 para 0,31, desvio de 0,247 para 0,236. Contra esse AG, o híbrido não se separa no equilíbrio e continua melhor nas quatro métricas de identidade, com efeito grande. O que separa os braços é o modo de usar as avaliações, não a quantidade. E essas 76 gerações que não devolvem a identidade são evidência independente do segundo estágio.

### 26. O ciclo proposto não existia nem no ponto de partida (0:55)

Por fim, o ciclo proposto. Testei com 16 mil lutas por par, contando só as arestas decididas, porque com 200 lutas até os espelhos pareciam manter o ciclo. O canônico realiza só 6 das 10 arestas, e as 4 que quebra são inversões completas: o Rushdown no topo, o Turtle na base, uma tríade circular de cinco. É uma hierarquia. Vejo duas explicações: a calibração do canônico exigiu desequilíbrio, não um ciclo; e o modelo não tem as mecânicas de várias vantagens clássicas, como combos e janelas de punição, então a vantagem vira taxa de dano. Os elencos do AG têm bastante ciclo, 3,7 tríades contra 0,4 dos sorteados, o que o termo global favorece. Mas na direção proposta são 56,5% das arestas, sem diferença do acaso. É o esperado de uma aptidão cega à direção, e reforça que o ciclo não foi codificado: a busca não foi recompensada nem por produzi-lo nem por destruí-lo.

### 27. Sim: é possível equilibrar sem destruir as identidades (0:45)

Voltando às três questões. QP1: sim. Converge em 20 de 20 execuções, perto da simetria, e replica fora do laço, com sensibilidade a 2 de 8 regras. QP2: em parte, e graças ao termo. Sem ele, a identidade cai ao nível do acaso sem ganho de equilíbrio; com ele, o que mais se perde é a política. QP3: o compromisso é real, mas menor do que o AG escalar sugere. O híbrido recupera identidade sem custo de equilíbrio, também com o mesmo custo. Então, é possível equilibrar sem destruir as identidades, desde que haja pressão explícita por identidade e uma busca que mantenha a diversidade sob avaliação ruidosa.

### 28. Cinco contribuições, da formulação à medição (0:45)

Daí saem cinco contribuições. Primeira, uma formulação não circular: a premissa entra na aptidão, a resposta é só medida. Segunda, evidência controlada de que a identidade preservada se deve ao termo, sem custo mensurável de equilíbrio. Terceira, uma falha da seleção escalar sob ruído, em dois estágios, que deixa o AG longe do próprio ótimo, e um híbrido que a contorna com o mesmo custo. Quarta, a perda de identidade localizada na política, decidida pelo passo de mutação, e não pela relevância do gene. E quinta, lições de método: piso medido para cada métrica, resolução à altura da margem e cada número rastreável até o artefato que o produziu.

### 29. O modelo ainda é simples; os próximos passos saem dos achados (0:40)

O modelo ainda é simples: o combate é abstrato, sem animações, combos ou janelas de punição, e o ciclo proposto não se realiza nem no canônico. E o equilíbrio foi medido contra uma política fixa: nenhum oponente tenta explorar o elenco evoluído. Essa é a limitação mais forte. Os próximos passos saem dos próprios achados: calibrar o passo de mutação da política contra o ruído, políticas que dependam do estado da luta, oponentes que se adaptam ao elenco, por coevolução, e calibrar o híbrido no orçamento completo. O código é aberto e está no GitHub. Obrigado.

## Frases que não podem sair trocadas

Falando sem roteiro, é aqui que uma palavra a mais vira uma afirmação que a monografia não sustenta.

- **"A identidade não custou equilíbrio mensurável."** Nunca "a identidade melhora o equilíbrio": o p de Holm é 0,059.
- **"Perto da simetria, mas não nela."** 1,6 ponto de 50%, contra 0,7 de ruído num espelho.
- **"Convergir é o primeiro sucesso confirmado."** São 20 de 20 que convergem, mas 16 de 20 que terminam equilibrados.
- **A evidência da QP2 é o controle, não os nulos.** Sozinho, o elenco empata com o melhor nulo.
- **O ciclo é hipótese minha.** Gingold fala de ações dentro da luta, não de personagens.
- **A régua funcional é held-out, não independente.** Cada asserção de comportamento sai de um gene definidor.
- **O híbrido é consistente com os dois estágios, mas não os prova.** E a divisão metade e metade não foi medida como a melhor: veio do desempate por simplicidade.

## Por que esse valor?

A resposta tem sempre a mesma forma, e é a da tabela de parâmetros da metodologia (e da reserva **R7**): cada valor tem um tipo de sustentação.

- **Medido:** um experimento escolheu ou confirmou o valor.
- **Domínio:** vem de uma convenção de fora do sistema, como a grade de matchups da comunidade.
- **Coerência:** é derivado de outro valor ou de uma exigência do modelo.
- **Projeto:** nenhum experimento o escolheu.

A regra para responder: **comece dizendo o tipo.** Se for projeto, diga que é projeto, e em seguida diga o que você mediu sobre a consequência dele. Nunca diga "calibrado" nem "ótimo" para um valor de projeto, e nem para os varridos: o que as varreduras mostram é "testado, nenhuma alternativa o domina".

### Se perguntarem "por que você não calibrou tudo?"

Projeto não quer dizer sem controle. Varri os valores que definem a aptidão e a seleção: λ, os pesos do desequilíbrio, o elitismo e o torneio. Os parâmetros de combate que não calibrei são exatamente os que a validação externa perturba, então a dependência do resultado em relação a eles é medida, e não suposta. E o único parâmetro da busca cuja consequência eu medi, o passo de mutação dos pesos, virou um achado e o primeiro trabalho futuro. Isso está declarado como limitação na discussão.

### A busca

**Por que população de 300 e 150 gerações?**
Projeto, e está declarado assim na tabela. Duas verificações mostram que o orçamento sobra. O AG escalar converge entre as gerações 13 e 56, bem antes de 150, e o híbrido, cuja fase escalar só começa na 75, também converge em todas as execuções. E o braço de mesmo custo mostra que mais gerações quase não mudam nada: com 226, o desvio vai de 0,247 para 0,236 e o τ de 0,28 para 0,31. A população não foi variada. O que eu sei é que o orçamento importa para comparar algoritmos: com população de 120, a ordem entre o AG e o NSGA-II se inverte. Por isso nenhuma comparação entre algoritmos usa orçamento reduzido.

**Por que mutação de 5%, com passo de 10% da faixa nos atributos e 2,5% nos pesos?**
Projeto. Com 5% por gene, cada filho muda em média 2,75 dos 55 genes. O passo dos pesos é quatro vezes menor de propósito, para dar inércia à estratégia: o atributo é a capacidade, o peso é a estratégia. Nenhum dos três foi varrido, e um deles tem custo medido: é o slide 20. Nesse passo, cada mutação da política some no ruído. Calibrar o passo contra o ruído é o primeiro trabalho futuro.

**Por que torneio de 3 e elitismo de 10%?**
Medido, por varredura. Testei elitismo de 0, 5, 20 e 30% e torneio de 2, 5 e 7, um de cada vez, com 5 sementes em orçamento reduzido. Nenhuma alternativa domina o valor adotado, que tem o melhor desvio (0,245) e o melhor τ (0,42) dos oito braços. O torneio de 2 deixa menos counters (0,2 contra 0,4), mas paga em desvio e em τ. Então eu digo "testados, nada os domina", e não "ótimos": com 5 sementes, diferenças pequenas não se separam do ruído. O elitismo é uma fração da população, e não um número fixo de elencos.

**Por que o cruzamento troca personagens inteiros?**
Coerência. Capacidade e estratégia de um personagem são herdadas juntas: o Zoner do filho vem inteiro do pai A ou do pai B. O custo é que a recombinação dentro de um personagem fica só por conta da mutação.

**Por que o canônico entra no AG e não no NSGA-II?**
Medido. No NSGA-II, o canônico tem desvio zero e ninguém o domina, então ele fica para sempre na primeira frente. Numa execução de teste com a semente, 40 dos 78 pontos da fronteira final eram tão desequilibrados quanto o canônico. No AG escalar, a semente não causa isso, e o efeito dela foi medido com um controle sem semente: ele só difere no desvio (0,270 contra 0,247).

**Por que igualar gerações, e não custo?**
Coerência. Mesmas gerações significam o mesmo número de elencos novos examinados. Como o custo difere, toda vantagem do braço mais caro foi refeita com o mesmo número de avaliações.

### A aptidão

**Por que λ = 1?**
Medido: é o joelho de uma varredura da razão entre os pesos. Com λ de 0,25, 0,5 e 1, o desequilíbrio fica igual (0,041 a 0,044), mas a identidade só aparece com 1: τ de 0,42, contra 0,02 e −0,05. Acima de 1, a identidade melhora, mas o desequilíbrio dispara: 0,183 com λ = 2 e 0,356 com λ = 4, com 4,2 e 7,8 counters. Só a razão importa, porque o torneio depende apenas da ordem entre as aptidões.

**Por que os pesos 1 / 0,5 / 0,5 nos três termos do desequilíbrio?**
Medido, com uma parte de projeto. Sem os dois secundários, o AG alcança o melhor termo global de todas as varreduras e mesmo assim deixa 8,6 dos 10 pares como hard counters. Tirando só o de massacre, sobram 2,6. Os secundários são necessários, então. Subir o peso deles zera os counters, mas paga em identidade: desvio de 0,30 a 0,35 e τ de 0,11 a 0,16, contra 0,245 e 0,42. A repartição exata, 0,5 e 0,5, não se separa das alternativas com 5 sementes; essa é a parte de projeto.

**Por que 65% como hard counter?**
Domínio e medido. Vem da grade de matchups da comunidade: 6-4 é uma vantagem saudável, 7-3 já é um counter. A tolerância de 0,15 fica entre os dois e fora de um ponto da grade. Com o ruído de 150 lutas, um 6-4 verdadeiro dispara o alarme em 10,6% das vezes, e um 7-3 verdadeiro é pego em 90,9%.

**Por que a faixa de decisividade de 0,02 a 0,20?**
O teto, 0,20, é coerência com uma parte de projeto. Numa vitória por nocaute, esse valor quer dizer que o vencedor termina, em média, com mais de 40% da vida, que é o limiar de massacre. Não foi varrido, mas foi verificado como ativo: ele dispara no canônico e nos sorteados. O piso, 0,02, é medido: fica acima do elenco degenerado, que tem 0% de nocautes, e abaixo de todo par de personagens distintos. Ele só protege contra degeneração; contra a solução trivial, a defesa é o desvio.

**Por que peso 3 nos genes definidores?**
Medido. Comparado com o desvio uniforme, o peso 3 ampliou de 0,017 para 0,043 a diferença de desvio entre dois elencos que o validador separa por três asserções. Pesos maiores pouco acrescentariam e deixariam quase de graça os desvios nos genes não definidores.

**Por que normalizar o desvio pela faixa do gene?**
Medido. Dividir pelo máximo subestima genes com piso alto: na vida, que vai de 250 a 450, um afastamento de 162 pontos percorre 81% da faixa, mas é só 36% do máximo. Com a normalização pela faixa, a ordem dos elencos por desvio passa a concordar com a do validador.

### Avaliação e medição

**Por que 150 lutas por par na busca? Não é pouco?**
Medido. Com 150 lutas, o desvio-padrão binomial de uma taxa perto de 50% é de cerca de 4 pontos, pequeno diante dos 15 pontos da tolerância. Dobrar as lutas reduziria esse ruído só por √2, ao dobro do custo. O problema maior era outro, reaproveitar a mesma sequência de sorteios em todas as gerações, e a rotação dos sorteios resolveu. Mas esse ruído é da mesma ordem das diferenças entre elencos já equilibrados: é o segundo estágio do slide 23.

**Por que 1.000 lutas por par na reavaliação final?**
Medido. O desequilíbrio de um mesmo elenco, medido em 30 sorteios diferentes, varia 0,017 com 150 lutas e 0,006 com 1.000. E a régua grosseira ainda puxa o valor para cima, porque o desequilíbrio é uma distância a 50%. Custa 10 mil lutas por execução, contra 68 milhões da busca. E foi ao subir de 200 para 1.000 que a diferença de equilíbrio do controle deixou de ser significativa (reserva R12).

**Por que 200 lutas por par na confirmação da convergência?**
Projeto. São mais lutas que na busca porque ali se mede, não se seleciona: cerca de 3,5 pontos de ruído por par. E a confirmação roda dentro do laço, a cada vez que o predicado dispara, então o custo dela conta.

**Por que equilibrado é entre 40% e 60% de vitória global?**
Projeto, com correspondência de domínio: 10 pontos de 50% são, na média contra o elenco, o 6-4 que a comunidade trata como vantagem saudável. Não foi varrido.

**Por que 20 execuções?**
Medido: é o menor número com pelo menos 80% de poder para um efeito grande (Â12 = 0,80), 85,9% contra 44,4% com 10. A ressalva é que essa simulação de poder foi feita com o teste não pareado; o pareado tende a ter mais poder, então leio o 85,9% como ordem de grandeza.

**Por que as sementes 42 a 61?**
O início é arbitrário. O que importa é que elas são as mesmas em todos os braços, o que faz o desenho pareado, e são disjuntas das sementes das varreduras (1000 a 1004). Assim, as execuções que escolhem uma configuração não são as que depois a avaliam.

**Por que 35 elencos nulos?**
Coerência. Os 5 espelhos, um por arquétipo, são a solução trivial do equilíbrio; os 30 sorteados são o piso absoluto. Com 30, o p-valor empírico tem resolução de cerca de 0,03.

**Por que 5.000 lutas por par na validação externa?**
São 10 sementes inéditas de 500 lutas, somadas: o intervalo de Wilson fica em cerca de ±1,4 ponto. As regras perturbadas são valores de projeto: um passo razoável para cada lado, uma regra por vez.

**Por que 16.000 lutas por par no ciclo?**
Medido. Com 200 lutas, a margem típica de um confronto de elenco equilibrado (0,048) era quase igual ao ruído (0,035), então a contagem de arestas era ruído: os espelhos, que não têm estrutura nenhuma, pareciam manter metade do ciclo. Com 16.000, o ruído cai para 0,004, e conto só as arestas decididas, com margem acima de duas vezes o ruído.

**Por que 200 lutas para a concordância τ?**
Medido em reteste: com 120 lutas, o τ de um mesmo elenco variava de 0,19 a 0,28; com 200, de 0,23 a 0,24.

### O combate

**Por que a intenção dura 5 sub-ticks?**
Coerência e medido. Cinco sub-ticks são um tick, que é também o intervalo entre golpes do atacante mais rápido. Então sortear guarda custa exatamente uma janela de ataque. Comparado com 10, o 5 melhorou a razão sinal-ruído da sensibilidade nos oito atributos, com ganhos de 25% a 81%. E a validação externa perturba esse valor: com 4 fica inconclusivo, com 6 fica frágil.

**Por que um tick tem 5 sub-ticks?**
Coerência. É a resolução do movimento e dos temporizadores. Como cada golpe arredonda carregando o resto para o próximo, recarga e atordoamento são exatos em média em qualquer resolução; o 5 ancora a persistência.

**Por que campo de 100 e distância inicial de 50?**
Coerência e projeto. A exigência é que todo alcance, no máximo 20, seja menor que a distância inicial, para ninguém atacar no primeiro tick. A escala em si é de projeto. A validação externa perturba os dois: com distância 40 ou 60 e campo 120, o equilíbrio se mantém; com campo 80, quebra.

**Por que a guarda reduz o dano em 40%?**
Projeto. Ajustei à mão durante o desenvolvimento, sem medição registrada. O que o modelo exige dela é qualitativo: guardar tem valor, porque reduz o dano, e tem custo, porque abre mão do golpe e o agarrão o pune. A validação externa perturba esse valor: com 0,65 fica robusto, com 0,55 inconclusivo.

**Por que o atordoamento vai só até 0,6 do intervalo entre golpes?**
Coerência. Com o teto abaixo de 1, o atordoamento é sempre menor que o intervalo do atacante, então sempre sobra uma janela livre: ninguém fica preso para sempre.

**Por que o agarrão vai de 0 a 1?**
Coerência. Ele se soma ao multiplicador da guarda: com 0, a guarda protege por completo; com 0,4, a proteção é anulada; com 1, defender é pior que não defender, 1,6 vez o dano. Contra quem não está guardando, ele não faz nada. Só o Grappler canônico, com 0,9, passa do ponto neutro.

**Por que esses limites dos genes?**
Na maioria, projeto: comportam os canônicos. Dois foram apertados por um motivo. A vida (250 a 450) eliminou o "tanque absurdo" que o AG explorava, e a repulsão, baixada de 5 para 3, fechou o zoning trivial de empurrar o oponente para fora do alcance. O alcance (5 a 20) é coerência com a distância inicial.

**Por que um limite de 2.500 sub-ticks?**
Projeto, e é só uma trava de segurança: todas as lutas medidas terminam em nocaute antes dele.

### Os arquétipos e o híbrido

**Por que cinco arquétipos?**
Domínio, com autoria minha. São categorias clássicas da comunidade de jogos de luta, e com cinco cada um pode vencer dois e perder dois, o menor elenco em que isso acontece. O recorte é uma operacionalização entre outras possíveis.

**De onde vêm os valores canônicos?**
São a premissa, construída por mim, e não algo a otimizar. O critério de aceitação foi escrito e medido: coerentes com as asserções (23 de 23 no validador), distintos entre si e desequilibrados de propósito. Foram declarados finais antes da bateria.

**Por que o híbrido divide as gerações ao meio?**
Projeto. O critério de escolha foi escrito antes da varredura, mas nenhuma das seis configurações passou no filtro de equilíbrio em orçamento reduzido, e venceu o desempate pela mais simples. Nesse orçamento, inclusive, ela preservou menos identidade que o AG escalar (desvio de 0,255 contra 0,234). Então não digo que 0,5 é a melhor divisão. Calibrar no orçamento completo é trabalho futuro.
