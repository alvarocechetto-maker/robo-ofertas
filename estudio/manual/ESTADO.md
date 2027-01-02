# Manual do Dia a Dia — fórmula e ajustes

> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## VISUAL REALISTA (pedido do dono em 01/01/2027, 11h15: "algo mais condizente com a realidade") — é o padrão dos próximos vídeos de casa, acima do VISUAL NOVO logo abaixo
Substitui a decisão de 13/12 de manter tudo ilustrado. No lugar do desenho: **filmagem real** (Pexels, grátis) onde existir e **cena 3D com cara de foto** onde não existir. Exemplo pronto: vaso entupido (manual/cenas3d/vaso_entupido.py). Não gasta crédito.
Preparar a máquina: `pip install bpy pycairo` (bpy é o Blender, 430 MB, Python 3.13) e fonte Poppins ExtraBold, SemiBold e Medium em ~/.fonts.
No roteiro:
- `"visual": 3`
- `"planos"`: para cada cena (0 = abertura), lista de [até que fração da cena, fonte]. Fonte `"3d"` ou `{"pexels": ID, "ini": segundo, "x": corte lateral 0 a 1, "y": 0 a 1, "zoom": 1.0, "vel": 1.0}`.
  Vaso entupido: {"0":[[1,"3d"]],"1":[[0.45,"3d"],[1,{"pexels":4238551,"ini":7,"x":0.5}]],"2":[[1,"3d"]],"3":[[1,"3d"]],"4":[[1,"3d"]],"5":[[0.5,"3d"],[1,{"pexels":7584762,"ini":1,"x":0.45}]],"6":[[1,{"pexels":4238551,"ini":13.3,"x":0.62}]]}
- Achar filmagem: WebSearch com allowed_domains pexels.com; o ID é o número no fim do link. Ver quadros do clipe antes de usar. Clipe deitado vira em pé cortando os lados, então o que importa precisa caber em um terço da largura. Nada de rosto reconhecível nem de marca. Clipe que não mostra o que a fala diz fica de fora: fazer em 3D.
- Cena 3D do tema: criar manual/cenas3d/<nome do slug sem data, com _>.py com montar(), pose(o,k,t,d) e etiqueta(k,t,d), copiando o modelo do vaso. Peças prontas em manual/pecas3d.py: privada, detergente, jarra, desentupidor, planta, banheiro_real, **ar_split (painel abre, filtro sai), gotas, balde, poça, lavadora (porta, gaveta, tambor, mofo na borracha), vinagre, pano**. Ver manual/cenas3d/mostruario.py.
- Ordem de trabalho: `--quadros --dest=/tmp` (prévia, 1 a 2 min), corrigir, e só então o vídeo inteiro (cerca de 7 s por quadro 3D a 15 quadros por segundo: 20 s de 3D levam uns 40 min; rodar em segundo plano; se parar, rodar de novo continua de onde estava).
- **Realismo nível 2 (01/01/2027, 23h30, o dono aprovou o estilo e pediu "se der pra melhorar, melhore")**, já dentro das peças: luz e reflexo de um apartamento de verdade (manual/texturas/sala.exr) e sol entrando pela janela com a sombra da esquadria. `P.luz_sala()` e `P.banheiro_real()` já trazem isso; em cena nova usar `sol(de,alvo)`.
  - Sujeira e mofo: `manchas(material)` + `zona(objeto,f)` fazem nascer no próprio material. Nunca usar bolinhas. Na lavadora: `mofo(p)`, `mofo_ate(angulo)` (limpa por onde o pano passa) e `crosta(p)` na gaveta.
  - Pano: `P.pano()` (tecido com dobras de verdade). Escova: `P.escova()` (cabo e cerdas). Texto em frasco: `letreiro_curvo`. Papel molhado e poça: `retalho`. Espuma: `P.bolhas`.
  - Proibido objeto feito de um bloco só (escova-tijolo, pano-estrela). Cada objeto precisa de pelo menos duas partes ou materiais, e de uma marca de uso.
  - O que limpa tem de limpar só por onde passa, na hora em que passa. Objeto apoiado tem de encostar na superfície (conferir se não está afundado nem voando).
- Objeto principal no meio da tela, entre o cartão do passo e a etiqueta. Cores neutras, sem cara de brinquedo.
- Se não der tempo na rodada, publicar com o VISUAL NOVO (sem o campo `visual`) em vez de deixar o dia vazio, e anotar.
- YouTube: as cenas 3D têm aparência real. Marcar "conteúdo alterado ou sintético" no envio quando o aplicativo permitir e não dizer que é gravação de verdade. Clipes do Pexels não exigem crédito.

## VISUAL NOVO (pedido do dono em 01/01/2027, 10h59: "Melhore os gráficos do perfil nos próximos vídeos") — vale para todo vídeo ilustrado com data a partir de 02/01/2027
Liga sozinho em `python3 manual/render.py <slug>` pela data do slug (código em manual/visual.py). Vídeos já publicados ou programados NÃO são refeitos; slugs antigos continuam saindo iguais. Para voltar ao visual antigo num vídeo: `"visual": 1` no roteiro.
O que muda: cômodo de verdade atrás do desenho, volume, luz e sombra nos desenhos, câmera que anda, cartão de passo com número grande e barra de progresso, etiqueta grande, legenda grande que acende na palavra falada. Voz, tempos, botão e música iguais.
No roteiro de cada vídeo:
- `"cenario"`: banheiro | cozinha | lavanderia | sala | garagem. Escolher o cômodo do problema (sem o campo sai banheiro). Ar-condicionado = sala; máquina de lavar = lavanderia; fogão = cozinha.
- `"fundo"`: [[r,g,b],[r,g,b]] de 0 a 1. A primeira cor tinge parede e armários. Trocar a cada vídeo para não parecerem o mesmo.
- `"foco"`: {"2":[x,y,1.4]} aproxima a câmera do ponto (coordenadas do desenho) na cena 2. Usar em 1 ou 2 cenas, no detalhe que importa. Nessa cena, conferir se nada importante sai da tela.
- Passo (faixa): uma ou duas frases curtas, até uns 45 letras. A 2ª frase sai em amarelo.
- `pill(...)` com y de 1230 para baixo vira etiqueta grande automática no pé do desenho; uma por cena, no máximo duas. As de cima continuam pequenas, presas ao desenho.
Desenhos novos em manual/cenas.py: usar as peças de kit.py (ganham volume sozinhas), ocupar x 110 a 970 e y 440 a 1330, e ter algo se mexendo durante a cena toda. Na cena "abre", o estrago tem de ser grande e claro.
Conferir sempre antes de programar: `--quadros --dest=/tmp` e olhar: nada atrás do cartão do passo, botão não cobre o que importa, legenda legível.
**Cuidado na leitura dos testes:** nº 1 e 2 saíram no visual antigo e nº 3 a 8 no novo. O A/B do pedido continua justo (os dois de cada par têm o mesmo visual). No teste "só problema de casa", se os nº 3 a 8 forem melhores, não dá para separar tema de visual: dizer isso ao dono.

## TESTE "SÓ PROBLEMA DE CASA" (aprovado pelo dono em 29/12/2026, 18h19) — vale acima de tudo sobre TEMA, TÍTULO e HORÁRIO dos próximos 8 vídeos novos
São os nº 1 a 8 da tabela do TESTE DO PEDIDO, logo abaixo. É teste, não conclusão. Não mexer nos já programados (29/12 pgV6itZ544w e 30/12 _inzVGBtvJY).
Por quê: o feed entregou 613 a 1.188 views aos vídeos de 17 a 21/12 e no máximo 377 aos de 22 a 26/12. Em 3 dias, problema de casa fez 275 a 1.228 (6 vídeos); celular e golpes, sem o do vírus, 33 a 211 (7 vídeos). Pista só: poucos vídeos, e o horário mudou junto.
- **Tema:** só problema que a pessoa tem em casa agora. Nestes 8, nada de celular, truque escondido nem golpe. A regra 80/20 de celular, a série Android e a pauta de celular ficam suspensas até o nº 8.
- **Título:** começa com o problema em pergunta, com as palavras que a pessoa digita ("Vaso entupido? ..."). A 1ª fala repete a mesma pergunta, em até 3 s, e o 1º quadro já mostra o estrago.
- **Horário:** 4 às 19:00 e 4 às 12:00, conforme a tabela, igual dentro de cada par. Um vídeo por dia.
- **Final A/B:** continua como na tabela. Nestes 8, o final A é sempre "Se inscreve para ver a próxima dica para casa."
- **Temas sugeridos, nesta ordem** (o admin pode trocar um que não dê para explicar com segurança; não repetir tema já publicado):
  1. Vaso entupido (desentupir vaso: 82 no Trends da tabela abaixo; o de 20/12 era vazamento, outro problema)
  2. ~~Chuveiro com pouca água~~ TROCADO pelo admin em 29/12 por Ralo com mau cheiro (chuveiro elétrico = risco elétrico, que a rotina do admin evita). Chuveiro foi para o fim da reserva.
  3. Ar-condicionado pingando dentro de casa (desligar no disjuntor)
  4. Máquina de lavar com mau cheiro (23 no Trends)
  5. ~~Ralo com mau cheiro~~ (feito como nº 2). No lugar: Porta rangendo (da reserva)
  6. Torneira pingando (fechar o registro antes)
  7. Descarga que não para de correr
  8. Boca do fogão com chama fraca (gás fechado e fogão frio; cheiro de gás = não mexer, chamar técnico)
  Reserva: parede descascando, chuveiro com pouca água (só se der para explicar sem abrir a parte elétrica).
  Nº 3 (ar-condicionado pingando): só o que não abre a parte elétrica (filtro e saída do dreno por fora), com o aparelho desligado no disjuntor; se não der, trocar pela reserva. Do 5 ao 8 e na reserva não há número de busca.
  Conferir cada passo em fonte confiável. Nunca misturar produtos de limpeza e nunca cortar o aviso de segurança.
- **Leitura:** views dos 3 primeiros dias, no Refine. Valeu se 5 dos 8 passarem de 384 (o melhor dos sete de 22 a 28/12). Senão, o tema provavelmente não era a causa. Comparar também 12:00 com 19:00, sabendo que são só 4 de cada.
- Depois do nº 8 voltam os tipos da tabela e o horário das 19:00, até o dono decidir.

## SHORT EXTRA DE CELULAR EM 04/01/2027, 19:00 (aprovado pelo dono em 31/12/2026, 14h50)
"Como tirar anúncios do celular que aparecem do nada" (manual/roteiros/2027-01-04-anuncio-do-nada). Exceção única à regra "nada de celular": fica FORA dos 8 de casa e FORA dos 16 do pedido; não entra na tabela nem muda a ordem A/B. PROGRAMADO, ID xLwnsF2lO6k (30,4 s, botão mudo, final "Manda pra quem"). Leitura em 19/01: views da BUSCA nos 14 primeiros dias contra as do YacLA0nV5V0 na mesma idade. Feito e enviado pela thread do Refine: a rodada do admin NÃO deve refazê-lo, nem pôr outro vídeo em 04/01. Os nº 3 e 4 seguem em 02 e 03/01 às 12:00 e os nº 5 e 6 a partir de 06/01.

## SHORT EXTRA EM 01/01/2027, PUBLICADO NA HORA (pedido do dono em 01/01/2027, 8h43)
"Etanol ou gasolina? A conta de 5 segundos no posto" (manual/roteiros/2027-01-01-etanol-gasolina), ID jayBeKmzRFM, 32,5 s, fundo roxo, botão mudo, final "Manda pra quem". FORA dos 8 de casa e dos 16 do pedido; não muda a ordem A/B nem a tabela. ATENÇÃO na leitura do teste de casa: saiu no mesmo dia do nº 2 (ralo, 19:00), então as views do nº 2 podem ter sido afetadas; anotar isso ao julgar. A rodada do admin NÃO deve refazê-lo. Leitura sugerida: views da BUSCA em 14 dias (15/01), contra YacLA0nV5V0 na mesma idade.
Fatos conferidos em 01/01/2027: gasolina comum E32 desde 01/08/2026; média do Inmetro nos flex = 70%, faixa de cerca de 65% a 73%; 73% a 75% é estimativa de especialistas, não dado oficial.

## SHORT EXTRA EM 05/01/2027, 19:00 (aprovado pelo dono em 01/01/2027, 22h36; data escolhida por ele às 22h38)
"Cheiro de esgoto no banheiro? Pode ser a vedação do vaso" (manual/roteiros/2027-01-05-vedacao-vaso), continuação do ralo (USPDndsvyp0). PROGRAMADO, ID 2TKvgta5Zr4 (31,4 s, 3D, botão mudo, final aponta para o vídeo do ralo). Leitura em 08/01: views em 48 h contra a mediana do canal (127, sete vídeos de 24 a 30/12). FORA dos 8 de casa e dos 16 do pedido: não entra na tabela nem muda a ordem A/B. Feito e enviado pela thread do Refine: a rodada do admin NÃO deve refazê-lo, nem pôr outro vídeo em 05/01. Os nº 5 e 6 seguem em 06 e 07/01 às 19:00.

## TESTE DO PEDIDO NA ÚLTIMA FALA (aprovado pelo dono em 27/12/2026, 18h13) — vale acima de tudo sobre a última fala e o momento do pedido
Vale para os próximos 16 vídeos NOVOS (a partir de 31/12). Não refazer os já programados (27 a 30/12). É teste, não conclusão.
Pergunta: terminar pedindo inscrição traz mais inscritos por 1.000 views engajadas do que terminar pedindo para salvar ou mandar para alguém?
- **Final A (inscrição):** a última fala é "Se inscreve para ver a próxima dica para casa." Em vídeo de celular, "Se inscreve para ver a próxima dica de celular." (só o final da frase acompanha o tema).
- **Final B (pedido atual):** a última fala é a de sempre: "Manda pra quem..." (celular) ou "Salva esse vídeo, e manda pra quem..." (casa).
- Alternar A, B, A, B, na ordem da tabela. Cada rodada produz um PAR (A e B) do mesmo tipo de tema. Não trocar a ordem nem escolher o final pelo tema.
- Tudo o mais igual nos dois: mesmo horário dentro do par (19:00; nos nº 1 a 8, o da tabela), um por dia, 27 a 31 s (até 2 s de diferença dentro do par), mesmo estilo dentro do par, descrição com o mesmo modelo.
- **Nenhuma outra fala pede inscrição.** Durante o teste sai a cena "Siga o canal: todo dia um truque do celular.", porque ela poria o pedido também nos vídeos B.
- **Palavras proibidas em TODAS as falas dos vídeos B:** "inscreva-se", "se inscreve", qualquer "inscrev...", "siga" e "segue", mesmo com outro sentido ("siga os passos", "segue a dica"). O Refine lê a fala inteira e contaria o vídeo como pedido de inscrição. Procurar essas palavras no roteiro antes de gerar a voz. Nos vídeos A, só a última fala pode ter.
- **Botão padrão (regra do dono de 27/12) continua nos 16 vídeos, MUDO e no mesmo lugar:** cerca de 2,5 s, logo depois da entrega principal, sem fala sobre ele. Celular: btnInscricao(t, at(k)+.3, y) sobre essa cena. Casa: campo "botao_em": número da cena (a primeira é 0) no roteiro; ele tira o botão da cena "fim". Escolher cena de pelo menos 2,8 s e conferir nos quadros que o botão não cobre o passo ("botao_y" muda a altura).
- No roteiro, pôr "teste": "pedido-final A" ou "pedido-final B". Preencher a tabela no envio.
- Este teste ocupa a vaga de teste do canal (exceção aprovada pelo dono em 29/12: o teste "SÓ PROBLEMA DE CASA", acima): não abrir outro (gancho, duração, horário, momento do pedido) até acabar.
- Se faltar um vídeo ou um sair errado, o próximo par recomeça em A e a falha fica anotada na tabela.
- Leitura: só quando os 16 tiverem 7 dias no ar, por inscritos por 1.000 views engajadas, no Refine. O canal ganha poucos inscritos: só uma diferença grande vai aparecer. Antes disso, nenhum dos finais vira padrão. Depois dos 16, volta a regra do botão com pedido falado, até o dono decidir.
- PEDIDO INCISIVO (regra do dono de 01/01/2027, em REGRAS_GERAIS.md): NÃO muda as falas destes 16, para o teste continuar válido. Vale a partir do vídeo seguinte ao nº 16 e em qualquer extra fora do teste que peça inscrição.

| Nº | Par | Tipo | Final | Data e hora | Slug | ID |
|---|---|---|---|---|---|---|
| 1 | 1 | casa | A | 31/12 19:00 | manual/2026-12-31-vaso-entupido (vaso entupido, 28,0 s) | zga3RwpYKCc |
| 2 | 1 | casa | B | 01/01 19:00 | manual/2027-01-01-ralo-mau-cheiro (ralo com cheiro de esgoto, 28,5 s; troca do chuveiro) | USPDndsvyp0 |
| 3 | 2 | casa | A | 02/01 12:00 | manual/2027-01-02-ar-pingando (ar pingando, 28,4 s, 3D) | C0ZhxsF8Xgk |
| 4 | 2 | casa | B | 03/01 12:00 | manual/2027-01-03-maquina-cheiro-v2 (máquina com mau cheiro, 27,5 s, 3D nível 2) | dFhGRzWFXPg (trocado em 02/01 com o sim do dono; o antigo X1kngWYsRF0 ficou privado, não reprogramar) |
| 5 | 3 | casa | A | às 19:00 | | |
| 6 | 3 | casa | B | às 19:00 | | |
| 7 | 4 | casa | A | às 12:00 | | |
| 8 | 4 | casa | B | às 12:00 | | |
| 9 | 5 | celular | A |  | | |
| 10 | 5 | celular | B |  | | |
| 11 | 6 | casa | A |  | | |
| 12 | 6 | casa | B |  | | |
| 13 | 7 | celular | A |  | | |
| 14 | 7 | celular | B |  | | |
| 15 | 8 | celular | A |  | | |
| 16 | 8 | celular | B |  | | |

## BOTÃO DE INSCRIÇÃO PADRÃO (pedido do dono, 27/12/2026) — vale acima de tudo sobre o visual do pedido
Todo vídeo NOVO do YouTube mostra o botão nas cores do YouTube: vermelho com letra branca, clique, INSCRITO e sininho. Os já programados ficam como estão. Conferir nos quadros finais antes de enviar.
- Estilo celular: na cena do pedido, incluir manual/celular/botao_inscricao.js no HTML e usar btnInscricao(t, início, y), no lugar do botão antigo desenhado à mão. Copiar o .js para a pasta do render.
- Faça você mesmo: automático na cena "fim" (manual/render.py). A última fala passa a pedir inscrição, com o motivo ("Se inscreve agora, antes do próximo problema aparecer"), no lugar de "salva esse vídeo". (Suspenso nos 16 vídeos do TESTE DO PEDIDO NA ÚLTIMA FALA, acima.)

Canal YouTube UCsPHHlizVxRgLQ2_Ycv912w. Este arquivo guarda a FÓRMULA (o que fazer e por quê).
Produção, calendário e IDs ficam em `manual/ESTADO.md` (pasta `manual/`: roteiros, voz, render). Leia os dois.
Diário do administrador: `estudio/manual/ADMIN.md`.

## PADRÃO DO PROMPT MASTER APLICADO AO CANAL (18/12, pedido do dono: "como melhorar, utilizando os prompts mestres")
Fonte: estudio/REGRAS_GERAIS.md v3 (prioridade nº 1: inscritos). Vale para todo Short novo, acima dos ajustes anteriores.
1. **Série numerada "Android sem mistério"**: vírus = nº 1, backup do WhatsApp = nº 2, Circule para Pesquisar = nº 3. Próximos: nº 4, 5...
   Número no fim da descrição ("Série Android sem mistério, nº X"). Quem quer a continuação se inscreve; Short solto, não.
2. **Promessa fixa do canal:** "todo dia um truque do celular". Usar igual na fala, na descrição e na página do canal.
3. **Pedido de inscrição COM MOTIVO logo depois da entrega principal** (não só no fim): "Siga o canal: todo dia um truque do celular." Cena curta com botão Inscrever-se ilustrado.
4. **Um único pedido no final:** compartilhar ("manda pra quem..."), emendando no começo (loop).
5. **Título:** curiosidade + termo de busca ("Seu Android tem uma busca escondida (Circule para Pesquisar)"). Os Shorts de celular que mais crescem usam "escondido / você não sabia / por isso".
6. **Comentário fixado com pergunta fácil**: o administrador não posta comentários; o texto vai pronto para o dono colar (ver ADMIN.md).
7. **80/20:** 8 em 10 repetem este padrão; 2 em 10 testam UMA coisa.
(Itens 3 e 4 suspensos nos 16 vídeos do TESTE DO PEDIDO NA ÚLTIMA FALA, no topo.)
TESTE da vez (até 03/01): pedido de inscrição no meio (nº 3, 27/12) contra sem pedido (nº 1 e nº 2). Métrica: inscritos por 1.000 views engajadas, na mesma idade (48 h e 7 dias). Vencendo, vira padrão; perdendo, sai.

## ORDEM DO ADMINISTRADOR GERAL (27/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, REGRAS e PEDIDOS DO DONO e AJUSTES vencem)
Números (28 dias até 24/12): 10 inscritos em 1.790 views engajadas = 5,6 por 1.000; 3 perdidos.
1. PADRÃO A REPETIR: problema URGENTE que a pessoa digita na busca. Vírus de propaganda: 1.520 views, quase metade vinda da busca, 97% assistido, 4 inscritos. Ar-condicionado não gela: 1.270 views, 3 inscritos. Os dois resolvem uma dor de agora.
2. O QUE NÃO REPETIR: tema de celular sem dor urgente. Backup do WhatsApp fez 150 views em 2 dias e meio e está bem abaixo da linha de 300 em 48 h definida em 25/12. Quem fecha essa leitura é o Admin sênior em 29/12. Até lá, pauta nova de celular só com termo de busca visto nos nossos vídeos.
(PAUSADO em 27/12 às 18h13: o dono aprovou o TESTE DO PEDIDO NA ÚLTIMA FALA, no topo deste arquivo; o de MOMENTO do pedido só volta depois dele.)
3. TESTE DA VEZ (mudou em 27/12: o dono quer o pedido em todos os vídeos, então acabou a comparação com vídeos sem pedido): MOMENTO do pedido. Tema de celular = botão no meio, logo depois da entrega; faça você mesmo = botão no fim. Avaliar em 24/01/2027 por inscritos por 1.000 views engajadas. O tema também muda entre os dois grupos: serve de pista, não de prova.
Mínimo para concluir (regra geral v6): inscritos = 4 vídeos e ~2.000 views engajadas de cada lado; gancho (views engajadas ÷ views) = ~1.000 views de cada lado.

## AJUSTES DA SEMANA (01/01/2027)
Valem acima dos de 29/12 para vídeos NOVOS; os testes do topo (SÓ CASA e PEDIDO NA ÚLTIMA FALA) e o VISUAL REALISTA valem acima destes. Base: nosso app (totais 01/01; por dia até 29/12).

1. **O feed parou de dar o pico do 1º dia a vídeo novo, em qualquer tema.** Vaso entupido (zga3RwpYKCc, nº 1): 52 views em ~1 dia; mofo (_inzVGBtvJY) 127 em 2 dias; DNS 74, menu 79, Circule 72. Os de casa de 18 a 25/12 fizeram 245 a 1.188 no 1º dia. Canal: 239 views em 29/12, contra 981 em 20/12.
   → O teste SÓ CASA continua igual (não mexer no meio), mas a linha de 384 views em 3 dias pode ficar alta para todos por causa da queda geral: na leitura, comparar também com o mofo (127 em 2 dias), o vídeo de casa mais recente fora do teste.
2. **Busca segue crescendo e é o que sustenta o canal.** Vírus (wgvTEXZZjUk): busca 1.096 → 1.679 views em 3 dias (~190 por dia), 2.645 no total. nº 4 (YacLA0nV5V0): 142 das 219 views pela busca, 163% assistida.
   → Mantido: título e 1ª frase da descrição com o termo exato. Termos do canal agora: "como tirar virus do celular" 351, "como tirar vírus do celular" 98, "como tirar anuncios do celular" 83.
3. **Visual realista começa nos nº 3 e 4 (02 e 03/01), 100% em 3D.** A nuvem não acessa o Pexels (bloqueado pela rede da sessão), então nada de filmagem nas rodadas do admin: tudo em cena 3D. Render de ~28 s leva cerca de 1 h 10 com 2 núcleos: um vídeo de cada vez.
   Leitura: % assistida e queda nos segundos 3 a 10 dos nº 3 e 4 (3D) contra nº 1 e 2 (desenho), em 7 dias. É pista, não prova (tema muda junto).
4. **Concorrência (ar pingando):** o topo da busca do YouTube para "ar condicionado pingando dentro de casa" é de vídeos longos de técnicos; há poucos Shorts. Chance de ficar na busca com o termo exato no título. vidIQ com 4 créditos (pesquisa custa 5; renova 17/01): sem volume medido.
5. **Fila:** 02, 03 e 04/01 ocupados; 05/01 fica vazio (a regra de 2 vídeos por rodada não deixa cobrir). Rodada de 05/01: produzir nº 5 (A) e nº 6 (B) para 06 e 07/01 às 19:00.

## AJUSTES DA SEMANA (29/12) — mantidos, exceto onde os de 01/01 mudam
Valem acima dos ajustes de 25/12, para vídeos NOVOS; o teste SÓ PROBLEMA DE CASA (topo) vale acima destes. Base: nosso app (totais e tráfego 29/12 09:17; por dia até 26/12).

1. **Hipótese "celular no estilo novo repete o vírus" CAIU.** Backup do WhatsApp (eM19VpiZkyA): 148 views em 48 h (92 + 56), abaixo da linha de 300. Série de curiosidade sem termo de busca: Circule para Pesquisar (qribSmnQTag) 61 views em ~1,5 dia, menu escondido (NqFu_872tf0) 28 em ~14 h.
   → O que puxa o canal é o PROBLEMA QUE A PESSOA DIGITA, não o estilo. Reforça o teste SÓ PROBLEMA DE CASA. A série "Android sem mistério" fica parada até o fim do teste; quando o celular voltar (par 5), só com termo de busca nosso.
2. **Busca é o motor que dura, e continua crescendo.** Vírus (wgvTEXZZjUk): busca 601 → 1.096 views em 4 dias; 103, 113 e 131 views por dia no 8º, 9º e 10º dia. Backup: 74 das 162 views vieram da busca, com 112% assistida (o feed deu só 78, a 55%).
   → Mantida a regra: 1ª frase da descrição = termo exato; 7 a 9 tags de busca. Título começa pelo problema em pergunta (já é a regra do teste).
3. **Faça você mesmo segue pegando feed e morrendo no 2º dia.** Furo (XdztdWvDGxI): 245 views no 1º dia, 23 no 2º; broca 1 a 3 views por dia na 2ª semana. O que fica é a busca: ar 103, furo 38, pia 38.
   → Os 8 de casa saem com o termo de busca no título e na 1ª fala ("Vaso entupido?", "Ralo com cheiro de esgoto?"), para viver da busca depois do pico.
4. **Par 1 do teste pronto e programado** (vaso entupido A, 31/12 19:00; ralo B, 01/01 19:00): 28,0 e 28,5 s, mesmo estilo, botão mudo em 470 px logo depois da entrega, final B sem nenhuma palavra de inscrição. Nº 2 trocado (chuveiro elétrico = risco elétrico).
5. **Ideia guardada para o par de celular (nº 9 e 10):** "como tirar vírus do celular" segue a busca nº 1 do canal (232 + 44 views); "como tirar anúncio do celular realme" apareceu em 2 vídeos (6 + 3). Recorte por marca é o próximo ângulo.

## AJUSTES DA SEMANA (25/12) — mantidos, exceto onde os de 29/12 mudam
Valem acima dos ajustes de 22/12 e 18/12, para vídeos NOVOS. Base: nosso app (tráfego e totais até 25/12 09:17; por dia até 22/12).

1. **Descrição com termo de busca FUNCIONOU: vira regra fixa.** Vírus (wgvTEXZZjUk): busca 395 → 601 views em 3 dias depois da descrição nova de 22/12; views por dia 25 → 77 → 112 (subindo no 6º dia, quando os faça você mesmo já estão em 4 a 16 por dia). Ar-condicionado: busca 70 → 102.
   → Todo envio sai com: 1ª frase da descrição = termo exato que a pessoa digita; 7 a 9 tags de busca; marcas citadas quando couber. Feito também na pia (vVGCNxH1eLU, 25/12).
2. **Golpe solto não funciona neste canal: 2 vídeos, 64 e 62 views, 43% a 65% assistida, 0 inscritos.** "Banco nunca liga" (MZwxVQ6D1Ik) teve a pior % do canal (43%).
   → Golpe só dentro de tutorial de celular (passo a passo na tela), nunca como aviso solto. Fica fora da fila até ter ângulo de busca.
3. **Faça você mesmo segue como os 2 em 10, abrindo no estrago e com o resultado no 1º quadro.** Broca 628 e vaso 636 (63% e 56%) morrem no 2º dia (16 e 9 views); busca só 10 e 21. Geladeira: 383 em ~21 h.
   Teste da vez: mofo (30/12) abre na parede manchada sendo limpa, sem a cena de "por quê".
4. **Série celular nasce dos termos de busca do vírus.** "como tirar virus do celular" 112, "como tirar anuncios do celular" 19, "...realme" 6, "como colocar adblock no celular" 3 → nº 6 (29/12): bloqueio de anúncios pelo DNS privado.
5. **Backup do WhatsApp (teste de 18/12): 92 views em ~14 h, contra 634 do vírus em 11 h.** Ainda sem dado por dia; julgar em 29/12. Se ficar abaixo de 300 em 48 h, a hipótese "todo tema de celular repete o vírus" cai: o que puxou o vírus foi a BUSCA (problema urgente que a pessoa digita), não o estilo sozinho. Pauta de celular só com termo de busca forte.

## AJUSTES DA SEMANA (22/12) — mantidos, exceto onde os de 25/12 mudam
Valem acima dos ajustes de 18/12, para vídeos NOVOS. Base: nosso app (dados até 19/12 por dia; totais e tráfego até 22/12 09:17).

1. **Estilo celular confirmado pela retenção (era o que faltava em 18/12).** Vírus (wgvTEXZZjUk): 95% assistida, e 73% das pessoas ainda estão lá no último segundo.
   Faça você mesmo no estilo antigo: ar-condicionado 56% (21% no fim), pia 66% (26% no fim), air fryer 57% (23% no fim). A queda deles é entre 10% e 30% do vídeo (segundos 3 a 10).
   → Temas de celular: estilo celular, sem mudança. Série "Android sem mistério" segue (nº 4 em 26/12, nº 5 em 28/12).
2. **Busca é o motor que dura; feed é o pico.** Vírus: 395 de ~1.040 views vieram da busca do YouTube (110% assistida) e ainda fez 92 views no 3º dia. Ar-condicionado: 951 do feed e 70 da busca; caiu de 972 para 51 views no 2º dia.
   → Toda pauta nova começa por um termo que as pessoas já digitam ("como tirar...", "celular ... toda hora", "não gela"). Pauta nova sai dos termos de busca dos nossos próprios vídeos (yt_video_search_terms) antes de ideia solta.
   Ex.: o nº 4 (anúncio de site pelo Chrome) nasceu de "como tirar anúncios do celular" (12 buscas), "celular aparecendo anúncio toda hora" (3) e parecidos, no vírus.
3. **Faça você mesmo pega feed: volta como os "2 em 10", com o 1º quadro mostrando o estrago (REGRA DO DONO).** Ar 1.264 e pia 1.214 views em 1 dia, vaso 634 e broca 607 em 1 a 2 dias: o feed entrega.
   O problema é a saída nos segundos 3 a 10: no próximo faça você mesmo, abrir JÁ no estrago (sujeira, vazamento) com a solução aparecendo antes da metade, e cortar a cena de "por quê" (a 2ª cena).
4. **Descrição com os termos reais da busca.** Feito em 22/12 no vírus e no ar-condicionado (antes/depois no ADMIN.md). Medir em 29/12: views da busca nesses dois por dia.
5. Inscritos até 19/12: 6 ganhos (3 no vírus, 3 no ar-condicionado), 1 perdido; 3 compartilhamentos no canal todo. Prioridade nº 1 continua: TESTE do pedido de inscrição no meio (27/12) e também no nº 4 (26/12) e nº 5 (28/12).

## AJUSTES DA SEMANA (18/12) — mantidos, exceto onde os de 22/12 mudam
Valem acima das instruções gerais e dos ajustes de 16/12, para vídeos NOVOS.
Base: 4 vídeos públicos com número (dados do app até 18/12 06:17). Ainda poucos dados, mas um sinal forte.

1. **O estilo "celular em tela cheia" venceu o 1º round: vira PADRÃO para temas de celular.** Vírus de propaganda (wgvTEXZZjUk, estilo novo, 34 s):
   634 views e 7 curtidas em cerca de 11 h. Air fryer (estilo antigo, 28 s): 122 views em 42 h. Golpe "Oi mãe" (antigo, 19 s): 50 views em 3 dias, parado.
   Cerca de 5x mais views em 1/4 do tempo. Falta a % assistida (o YouTube ainda não liberou): confirmar em 22/12.
2. **Regra 80/20 neste canal:** ~8 de cada 10 Shorts novos em tema de celular (Android, WhatsApp, golpe pelo celular, serviço pelo celular) no estilo novo;
   ~2 de cada 10 testam outro tema ou o estilo antigo (casa e faça você mesmo já programados até 25/12 cumprem essa parte).
   A mistura de 16/12 (2 faça você mesmo a cada 5) fica suspensa até o placar ter 8 vídeos por tema.
3. **Busca funciona para tutorial:** o scanner do iPhone tem 25 de 32 views recentes vindas da busca do YouTube, com 167% a 206% assistidos. Título com o termo exato no começo continua obrigatório.
4. **Golpe batido no feed não rende:** "golpe da taxa dos Correios" tem dezenas de Shorts recentes de canais pequenos, todos perto de 1 mil views (vidIQ, 18/12). Golpe só com ângulo novo ou junto de tutorial no celular.
6. **Pedido do dono (18/12): divulgar o grupo de ofertas.** Em TODO vídeo novo, antes das hashtags da descrição, acrescente a linha:
   "🛒 Gosta de economizar? Grupo grátis no WhatsApp com achados e promoções conferidas da Shopee: https://afiliou.pro/g/achadosdogarimpo (contém links de afiliado)".
   Vídeos já publicados não puderam ser editados (o app tem só permissão de envio e o vidIQ não tem acesso a este canal).
5. **TESTE em andamento:** backup do WhatsApp (24/12, estilo novo, 32 s, fundo verde em vez de azul). Hipótese: repete o vírus (≥ 300 views em 24 h). Avaliar em 29/12.

## AJUSTES DA SEMANA (16/12) — substituídos em parte pelos de 18/12
Valem acima das instruções gerais, para vídeos NOVOS. Não autorizam publicar nada além do que o dono já pediu.
Base: só 2 vídeos no ar, sem retenção disponível. São hipóteses a testar, não conclusões.

1. **Variar o visual.** Os 6 Shorts de faça você mesmo prontos têm o mesmo fundo azul e a mesma abertura (6 de 6).
   Nos próximos, uma cor de fundo por tema (golpes vermelho escuro, serviços verde, casa azul, faça você mesmo laranja escuro)
   e abertura que não seja sempre título em cima e desenho embaixo. Parecidos demais, cansam e podem ser vistos como conteúdo repetitivo.
2. **Gancho em até 3 s.** Nos 6 prontos a primeira fala dura de 3,4 a 4,7 s. Uma frase só, com o problema nas primeiras palavras.
   Ex.: "Pia entupida? Olhe aqui primeiro."
3. **Duração de teste: 20 a 28 s.** Os 6 prontos têm 28 a 33 s. Cortar uma cena antes de acelerar a fala. Nunca cortar aviso de segurança.
4. **Título com o termo que a pessoa digita**, no começo, e um só gancho. Modelos: "Como desentupir a pia pelo sifão",
   "Ar-condicionado pingando água: o que fazer", "Como escanear documento no iPhone". No máximo 2 hashtags no título.
   Preencher as tags no envio: nos 15 vídeos do canal o Windsor devolve tags vazias.
5. **Mistura de temas** para o placar valer: a cada 5 vídeos, 2 faça você mesmo, 1 golpe, 1 serviço pelo celular, 1 casa/dinheiro.
   iPhone segue pausado a pedido do dono (15/12).

## ESTILO "CELULAR EM TELA CHEIA" (16/12, pedido do dono: analisar o que viraliza e mudar o estilo)
Comparação com os Shorts mais vistos de "vírus no celular": 52PdA554MME (13 mi, 30 s) e 2Xtq-vNBPTM (8,5 mi, 33 s).
O que eles têm: celular ocupando a tela, dedo tocando onde a fala manda, palavra-chave na tela e na 1ª fala, ~30 s.
O que o nosso tinha: celular pequeno, sem dedo, cara de apresentação.
Para temas de celular, usar `manual/celular/` (p.html = cenas; film.py = quadros e render; voz2.py = tempos; mix.py = som):
1. Celular grande, com zoom no ponto do toque. Dedo ilustrado em cada ação.
2. Faixa vermelha com o termo buscado no 1º quadro; depois legenda curta branca e amarela com contorno preto.
3. 1ª fala começa pelo termo buscado. Final emenda no começo (loop) e pede para compartilhar.
4. Continua ilustrado (decisão do dono em 13/12: nada de gravação de tela). Voz Antonio. 25 a 34 s.
TESTE: 2026-12-17-virus-propaganda contra os do estilo antigo. Só vale concluir com 48 h no ar e % assistida.

### Demanda no YouTube Brasil, 12 meses (Google Trends, índice relativo: conectar celular na TV = 100)
fazer Pix 125 | conta gov 112 | celular na TV 100 | vírus celular 93 | desentupir vaso 82 | tirar mofo 79 | backup WhatsApp 64 | instalar chuveiro 60 | trocar pneu 57 | limpar ar-condicionado 51 | desentupir pia 36 | assinatura gov 29 | recuperar senha gmail 24 | máquina de lavar 23
Mais abertas para canal novo: conta gov.br (topo tem 2 a 3 anos), backup do WhatsApp e mofo. Celular na TV: só por recorte (marca, sem Wi-Fi, "não aparece na TV").

### Pautas novas (nesta ordem; revisado 18/12; fila vai até 26/12, com 24/12 já preenchido)
| Pauta | Tema | Por que agora |
|---|---|---|
| Celular perdido? Ache pelo Google (google.com/android/find) | Celular/Android | Estilo novo. CONFERIR os nomes atuais dos botões (o app agora se chama Localizador; support.google.com/android/answer/6160491). Aviso: roubo, não ir atrás; boletim e operadora |
| Celular na TV sem fio (recorte por marca ou "não aparece na TV") | Celular/Android | Demanda 100 no Trends |
| FEITO 22/12 (nº 5, 28/12): Configuração escondida do Android (curiosidade + utilidade) | Celular/Android | Os Shorts de celular que mais crescem no Brasil usam "escondido/secreto/você não sabia" (vidIQ 18/12: 22,5 mil views em 4 dias; 35 mil em 14 dias) |
| Taxa dos Correios por Pix: é golpe | Golpes | REBAIXADA em 18/12: tema saturado (dezenas de Shorts recentes, todos perto de 1 mil views) |
| IPVA 2027: como consultar pelo celular | Serviços | RS abriu a consulta em 14/12; datas mudam por estado, mandar ver o site da Fazenda do estado |
| Caiu no golpe do Pix? Peça o MED ao banco | Golpes | Prazo noticiado de 80 dias: CONFIRMAR no site do Banco Central antes de gravar |
| Ar-condicionado pingando água dentro de casa | Faça você mesmo | Verão; continua o vídeo do filtro (18/12) |
| Como restaurar foto antiga com IA | Outros | "Restaurar foto antiga" está entre os prompts de IA mais buscados no Google Brasil em 2026 |
| Chuveiro com pouca água: limpe o espalhador | Faça você mesmo | Hipótese, sem número de busca; desligar o disjuntor antes |

Volume de busca do vidIQ não foi conferido (saldo de créditos zerado; renova em 17/12).

### Novos títulos a avaliar (só depois de 48 h no ar e com número fraco)
- Wt11Oue5xZ4: "Como escanear documento no iPhone (grátis, sem app) #shorts #iphone"
- vVGCNxH1eLU (sai 19/12): "Como desentupir a pia pelo sifão, sem encanador #shorts #dicasdecasa"

## Placar por tema (acumulado até 01/01/2027) — DADOS AINDA INSUFICIENTES (nenhum tema com 8 vídeos; canal com 19 dias)
Só vídeos públicos com dado. Fonte: nosso app (totais 01/01; % assistida, compartilhamentos e inscritos por dia até 29/12; busca = último período de tráfego).
| Tema | Vídeos | Views médias | % assistida | Busca (views) | Compart. | Inscritos |
|---|---|---|---|---|---|---|
| 1 iPhone/iOS | 1 | 53 (19 dias) | 26% | 28 | 0 | 0 |
| 2 Golpes | 2 | 64 | 35% a 52% | 19 | 0 | 0 |
| 3 Serviços e governo pelo celular | 0 | — | — | — | — | — |
| 4 Casa, dinheiro e consumo | 3 (air fryer, geladeira, etanol de hoje) | 256 (sem o etanol) | 11% a 53% | 40 | 1 | 1 |
| 5 Faça você mesmo / casa | 7 (ar, pia, vaso vazando, broca, furo, mofo, vaso entupido) | 606 (mofo 127 e vaso entupido 52 ainda novos) | 29% a 147% | 234 | 1 | 7 |
| 6 Celular/Android | 6 (vírus, backup, Circule, anúncio site, menu, DNS) | 545 (vírus 2.645; os outros 72 a 219) | 43% a 163% | 1.975 | 5 | 6 |
| 7 Outros | 0 | — | — | — | — | — |

Semanas seguidas com iPhone à frente (≥ 2x views e % assistida igual ou maior): 0 de 4 (iPhone pausado).

## Histórico de ajustes
- 01/01: feed parou de dar pico a vídeo novo (vaso entupido 52 em ~1 dia); busca do vírus 1.096 → 1.679. Par 2 (ar A, máquina B) no visual realista 3D; Pexels bloqueado na nuvem.
- 29/12: backup do WhatsApp abaixo de 300 em 48 h (148): hipótese do estilo cai; o motor é a busca (vírus 601 → 1.096). Par 1 do teste (vaso A, ralo B) programado; chuveiro trocado por ralo (risco elétrico).
- 25/12: descrição com termos de busca confirmada (busca do vírus 395 → 601; ar 70 → 102) e vira regra. Golpe solto sai da fila (63 views médias, 43% a 65%). Nº 6 (DNS privado) nasce dos termos de busca; mofo testa o faça você mesmo com resultado no 1º quadro.
- 22/12: retenção confirma o estilo celular (73% até o fim x 21-26%). Busca vira fonte de pauta. Faça você mesmo volta como os 2 em 10, abrindo no estrago. Descrições do vírus e do ar com termos de busca.
- 18/12: estilo celular em tela cheia vira padrão (634 views em 11 h contra 122 em 42 h do estilo antigo). Mistura de temas suspensa. Teste: backup do WhatsApp 24/12.
- 16/12 (tarde): estilo "celular em tela cheia" criado para temas de celular. Resultado em 18/12: venceu em views (falta % assistida).
- 16/12: primeira semana. Visual variado, gancho até 3 s, 20 a 28 s, título com termo de busca, mistura de temas. Resultado: a medir.
