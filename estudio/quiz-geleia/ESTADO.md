# Quiz Geleia (ex-Aventuras do Zé Palito): estado do canal

> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## BOTÃO DE INSCRIÇÃO PADRÃO (pedido do dono, 27/12/2026) — vale acima de tudo sobre o visual do pedido
Todo vídeo NOVO do YouTube mostra o botão nas cores do YouTube: vermelho com letra branca, clique, INSCRITO e sininho. Os já programados ficam como estão. Conferir nos quadros finais antes de enviar.
- Automático na abertura e no final (quiz_escolha.py e quiz_sombra.py): a Geleia aperta o botão vermelho e, no último toque, ele vira INSCRITO com sininho.

## PEDIDO DO DONO (02/01/2027): APOSTAR EM JOGOS EDUCATIVOS — vale acima do item 2 da ordem de 27/12
Palavras dele: "O vídeo do quiz jogo da memória foi o mais assistido. Talvez apostar mais em jogos educativos seja a saída para poucas visualizações".
Números em 02/01 de manhã (views; impressões de capa): O que sumiu? (31/12) 20 views, 1.146 impressões só no 1º dia, 1,5% de clique · mansão 50 rodadas (28/12) 5; 235 ·
beliche (27/12) 3; 3 · férias (29/12) 1; 19 · presentes (01/01) 1; sem dado · sombra (30/12) 0; 1. Inscritos: 0.
Leitura: o YouTube distribuiu muito mais o jogo da memória, mas a sombra, também educativa, quase não foi mostrada: é pista sobre a MEMÓRIA, ainda não prova de "educativo" em geral.
Programação nova (até a leitura de 24/01/2027):
- Segunda (sai terça) e sexta (sai sábado): "O que sumiu?", episódio novo, sem repetir rodadas. Título sempre com "jogo da memória".
- Quarta (sai quinta): outro jogo educativo, um tipo por vez. Começar por "Qual é o diferente?" (07/01); depois contar, cores e formas, sequência.
- "Escolha seu..." e presentes: pausados até 24/01. "O que você acha?" de 03/01 sai como programado. Sombra: volta só se os números subirem.
- Medir em cada um: impressões e clique nas primeiras 48 h (yt_reach_daily), % média assistida (yt_video_daily, demora uns 2 a 3 dias), inscritos.
- Clique de 1,5% é baixo: abertura e rodadas do próximo devem funcionar melhor como capa (menos itens, maiores, e o "?" bem grande).

## SHORTS DO JOGO DA MEMÓRIA (02/01/2027, pedido do dono: "Faça todas as recomendações")
Teste: 3 Shorts verticais do "O que sumiu?", 3 rodadas cada (3, 4 ou 5, e 5 ou 6 objetos), 44 a 49 s, nos dias sem vídeo longo, 18:00. PROGRAMADOS, NÃO reenviar:
- SEG 04/01 "Sumiu um BRINQUEDO!" https://youtube.com/shorts/wsStK_li3_M · QUA 06/01 "Comeram UMA!" https://youtube.com/shorts/aYEa9KgHpgQ · SEX 08/01 "Sumiu um DRAGÃO!" https://youtube.com/shorts/cap1Egt4Doc
- Modelo "quiz-sumiu-short" (estudio/quiz_sumiu_short.py). As rodadas estão nos roteiros 2027-01-0*-sumiu-*.json: não repetir essas combinações nos episódios longos.
- Para que serve: ver se o Short traz público que o longo não está achando. Ler em 15/01: views em 72 h de cada um, % que continuou assistindo, inscritos. Continuar (3 por semana) só se 2 dos 3 passarem de 300 views; se nenhum passar de 100, parar. Capa própria não entra (canal sem verificação de telefone); vale o 1º quadro.

## ORDEM DO ADMINISTRADOR GERAL (27/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, REGRAS e PEDIDOS DO DONO e AJUSTES vencem)
Números: canal novo; 1º quiz no ar desde 27/12 10:00. Ainda não há o que medir.
1. PADRÃO: ainda não existe. Até haver dado, seguir o formato pedido pelo dono ("Escolha seu...", 3 cartas).
2. TESTE DA VEZ: três formatos com a mesma mascote: escolha sem resposta (27 e 28/12), sombra com resposta certa (30/12) e presentes surpresa (01/01). Nas produções seguintes: seg e qua = escolha ou presentes; sex = sombra. Hipótese: a sombra segura mais, porque há acerto. Métricas: minutos por view, % média assistida e inscritos. Avaliar em 24/01/2027.
3. QUALIDADE INFANTIL (critérios oficiais do YouTube, https://support.google.com/youtube/answer/10774223): o vídeo precisa ensinar, estimular a curiosidade ou a imaginação. Conteúdo infantil sem começo, meio e fim, sensacionalista ou que incentive compra perde recomendação e anúncio. Cada quiz com um fio condutor e rodadas que variam de verdade; nada de marca nem de incentivo a comprar.
4. CANAL RECÉM-INICIADO (dono, 27/12): não recomendar pausa antes de 30 vídeos ou 8 semanas (21/02/2027), como diz o Painel de decisão. Em 24/01 a leitura serve só para escolher o melhor dos três formatos.
Mínimo para concluir (regra geral v6): inscritos = 4 vídeos e ~2.000 views engajadas de cada lado; gancho (views engajadas ÷ views) = ~1.000 views de cada lado.


- Canal: ID `UCrVRo75NT-i0ph47gI4R2CQ`, infantil (`made_for_kids: true`, sem comentários; nunca pedir comentário nem prometer prêmio).
- Pedido do dono em 26/12/2026: transformar o Zé Palito em canal de quiz no modelo que ele enviou, com nome novo, e o Claude administra
  igual ao Refúgio de Louvor: decide e publica sem perguntar, sem gastar, sem apagar vídeo antigo, sem copiar conteúdo.
- Formato: vídeo horizontal para TV, "Escolha seu...", 3 cartas (1, 2, 3), sem resposta certa, barra de tempo com a mascote Geleia.
- Nada de personagem famoso, marca ou castelo parecido com o de parque: só desenho próprio.

## Como fazer um vídeo novo
1. Imagens: uma imagem 16:9 por rodada com 3 painéis separados por branco (Suno Visuals, modelo Fast, 1 crédito do plano dele).
   Recortar em 3 cartas de 470x700 e salvar em `cartas/<tema>-1.jpg`, `-2`, `-3`. Conferir uma por uma antes de usar.
2. Roteiro em `roteiros/AAAA-MM-DD-slug.json` com `"modelo": "quiz-escolha"`, `"status": "novo"` (copiar o anterior).
3. Push na main: o workflow Estudio narra, monta e salva em `saida/`.
4. Conferir quadros e som, publicar pela função `yt-upload` com `publish_at`.

Pedido de inscrição (regra do dono, 27/12): todo quiz pede inscrição com voz na abertura e no final, com a Geleia apontando de forma exagerada
para o botão. O gerador já faz isso sozinho (cena `inscricao`), então a fala final do roteiro não repete o pedido. Outro gerador do canal usa
`quiz_escolha.inscricao(...)` e a classe `Inscricao`. `roteiros/amostra-inscricao.json` é só teste: nunca publicar.

Rodada de presente surpresa: campo `"presentes": [3 cartas fechadas]` na rodada, e cada carta leva um terceiro texto, a fala de quando abre.
Vídeo longo: `"crf": 27` no roteiro. O MP4 precisa ficar abaixo de 90 MB (limite do GitHub e da `yt-upload`); 50 rodadas deram 757 s e 82 MB.
Imagem com fundo branco não serve de carta: pedir cenário ou fundo colorido de ponta a ponta. Objetos gigantes ficam em `cartas/gigante-*`.

Cartas já usadas não voltam no mesmo mês. Gerador: `estudio/quiz_escolha.py`.

## Situação em 26/12/2026 (noite)
- No ar: nome Quiz Geleia, @quizgeleia, descrição nova e link de inscrição (trocados pelo Studio). Foto e banner novos também no ar.
- 1º quiz: `Y5xV9pH-e10`, no ar desde 27/12 10:00. Slug em yt_uploads: `quiz-geleia/2026-12-27-escolha-seu-beliche`.
- Quiz de 50 rodadas (mansões, com presentes): `L8pv0QRM3pA`, agendado para 28/12 10:00. Slug: `quiz-geleia/2026-12-28-escolha-sua-mansao`.
- Quiz só de presentes (pedido do dono em 27/12): 20 rodadas, `guEOVu5GaNc`, agendado para 01/01/2027 10:00. Slug: `quiz-geleia/2027-01-01-escolha-seu-presente`.
  Presentes fechados: `presente1` a `presente10` (caixa, saco, ovo, pilha, estrela). Surpresas usadas: `cartas/ps-*`. Título da rodada dá a pista ("PRESENTE DO MAR").
- Férias dos sonhos (20 rodadas em história: mala, viagem, praia, mar, parque, floresta, noite, lembrança; curiosidades verdadeiras nas reações):
  slug `quiz-geleia/2026-12-29-escolha-suas-ferias`, para 29/12 10:00 (id em yt_uploads). Cartas: mala, oculos, balao, hotel, cafe, areia, prancha, suco, amigomar,
  submarino, ilha, picole, parque, cachoeira, amigofloresta, barraca, lanterna, ceu, pantufa, lembranca.
- Pedido de imagem que funcionou: "Three tall vertical panels side by side, equal width, separated by thick pure white vertical gaps, each panel filled edge to edge
  with its own colorful background. Cute glossy 3D cartoon render for young children... No text, no letters, no numbers, no logos, no people." Veículo com cara de bicho: dizer janelas, hélice e periscópio, senão vira só o bicho.
- Episódios 3, 4 e 5 do Zé Palito saíram da programação e ficaram privados (para voltar, basta reagendar). Os públicos continuam públicos.
- Capa: o canal não aceita capa própria e o dono não tem como verificar o telefone (27/12): não pedir de novo, nem usar número alheio.
  Saída: o YouTube tira 3 opções de capa de dentro do vídeo e escolhe uma. No 1º quiz as opções foram a abertura, a rodada 14 (~65%, a escolhida)
  e o final: ele escolhe por qualidade, não em 25/50/75%. Então abertura, rodadas e final precisam estar sempre bonitos como capa.
  O ajuste `planejar_capas` (25/50/75%) só evita quadro vazio nesses pontos; não garante a capa.
  Conferir depois da estreia: https://i.ytimg.com/vi/<id>/hqdefault.jpg (em uso) e hq1, hq2, hq3 (opções); antes de estrear dá 404.
  Com o computador do dono ligado, dá para escolher a melhor entre as 3 automáticas no Studio.
- Banner e descrição por API: função `quiz-canal` no Supabase, só este canal; precisa da permissão "gerenciar" (yt-oauth?gerenciar=1), ainda não dada.
- Produção: segunda, quarta e sexta à tarde, para publicar no dia seguinte às 10:00.

## Quiz "Qual é a sombra?" (pedido do dono em 27/12/2026)
- Formato à parte, com resposta certa: um objeto em cima, 3 encaixes embaixo, o objeto voa e encaixa. Gerador `estudio/quiz_sombra.py`, `"modelo": "quiz-sombra"`.
- Objetos em `sombras/<nome>.png`, fundo transparente. Feitos no Suno Visuals (Fast, 16:9): 3 objetos separados, contorno roxo grosso, fundo verde claro liso;
  o verde é recortado e a sombra sai do próprio desenho. Nas rodadas difíceis os 3 são da mesma família (chaves, bules, dragões).
- Verde na tela é só para a resposta certa. `erra` faz o objeto tentar uma sombra errada antes; usar em poucas rodadas.

## Quiz "O que você acha?" (pedido do dono em 29/12/2026, 23h: perguntas tipo o Refúgio de Louvor, para as crianças opinarem)
- Formato: folha de caderno e caneta do Refúgio, em versão infantil. Pergunta escrita e falada, 3 ideias desenhadas, a caneta marca as TRÊS ("Todas valem!")
  e a Geleia pergunta o porquê, com 5 s livres para a criança falar. Gerador `estudio/quiz_opiniao.py`, `"modelo": "quiz-opiniao"`.
- Temas aprovados pelo dono: imaginação, amizade, família, escola, bichos e sentimentos (imaginação e amizade com mais perguntas).
- Nenhuma opção pode ser errada, perigosa ou triste; nada de "guardar segredo". O "porque" muda em cada pergunta e nunca pede comentário.
- 1º episódio: 14 perguntas, slug `quiz-geleia/2027-01-03-o-que-voce-acha`, para domingo 03/01/2027 10:00 (id em yt_uploads). Não repetir as perguntas.
- Desenhos `cartas/op-*`: folha 16:9 com 6 cenas (3 x 2) no Suno Fast = 2 perguntas por 1 crédito, até 800 caracteres. Personagem fixo: raposinha laranja.
  Pedido: "Sheet of exactly six separate scenes in a grid, 3 columns and 2 rows, equal sizes, thick pure white gaps...". Em 29/12 restavam 40 créditos de imagem.

## Quiz "O que sumiu?" (jogo da memória, criado em 30/12/2026)
- 3 a 6 objetos na prateleira, a cortina fecha, um some, a criança escolhe 1, 2 ou 3. Tem resposta certa. Gerador `estudio/quiz_sumiu.py`, `"modelo": "quiz-sumiu"`.
- Não gasta crédito: usa os objetos de `sombras/`. Foi feito numa quarta no lugar do "escolha" porque os créditos de imagem do Suno estavam em 40 (o piso) e o Canva
  só fez 1 imagem antes de entrar em espera. Para a leitura de 24/01, contar como formato com acerto, junto da sombra.
- `mistura`: os que ficam trocam de lugar atrás da cortina (rodadas difíceis). As duas opções erradas nunca podem estar na prateleira.
- 1º episódio: 16 rodadas, slug `quiz-geleia/2026-12-31-o-que-sumiu`, para 31/12/2026 10:00 (id em yt_uploads).
- Enquanto os créditos não renovarem: sombra e "O que sumiu?" com combinações novas dos 60 objetos; não repetir as mesmas rodadas.
- Capas conferidas em 30/12: L8pv0QRM3pA, dxpZ5zWlBBU e 2hFY2glSZuQ ficaram boas (quadro de rodada).

## Quiz "De quem é a sombra?" (01/01/2027): a sombra ao contrário
- Uma sombra em cima, 3 objetos coloridos embaixo; o certo voa e encaixa. Mesmo gerador da sombra, com `"inverso": true` no roteiro e na `abertura`. Não gasta crédito.
- 1º episódio: 20 rodadas, slug `quiz-geleia/2027-01-02-de-quem-e-a-sombra`, para 02/01/2027 10:00 (id em yt_uploads). Respostas todas diferentes das do episódio de 30/12.
- Já foram resposta em alguma das duas sombras 40 dos 60 objetos. Faltam: abajur, batata, bule-redondo, caneca, cereja, chapeu-vaqueiro, chave-coracao, dino-laranja, disco,
  dragao-vermelho, gato, monstro-antena, navio, onibus, pizza, regador, robo-quadrado, trator, tubarao, baleia.
- Créditos de imagem do Suno em 01/01/2027: 15 (outro uso gastou 25). Abaixo de 40: não gastar; próxima produção também sem imagem nova.
- 1º vídeo com a linha "🔔 Inscreva-se agora" na descrição (regra do dono de 01/01/2027); a fala do pedido continua a mesma.
- Capas conferidas em 01/01: Z6B4c7vc7Dk e guEOVu5GaNc boas (quadro de rodada).
