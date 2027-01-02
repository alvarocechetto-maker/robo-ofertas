# Tonelada — estado do canal

> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## BOTÃO DE INSCRIÇÃO PADRÃO (pedido do dono, 27/12/2026) — vale acima de tudo sobre o visual do pedido
Todo vídeo NOVO do YouTube mostra o botão nas cores do YouTube: vermelho com letra branca, clique, INSCRITO e sininho. Os já programados ficam como estão. Conferir nos quadros finais antes de enviar.
- Automático em fimInscricao(u) (base.js). A última cena precisa de 3 s ou mais: o botão entra em 0,45 s e termina em 2,85 s.

Canal YouTube: Tonelada (@otoneladaoficial, ID UC76acTQm8KRsL-spcVwTLnw). Era o Capy Tico até 16/12/2026. Os 2 vídeos antigos estão privados: não mexer.
Conversa principal do canal (a partir de 17/12/2026, a pedido do dono): "Tonelada: administrador sênior do canal".
Jogo: https://tonelada-jogo.vercel.app (link no perfil).

## JOGO
- Desde 17/12/2026 tem FINAL: 4 fases de 150 m (Tubarões, Ponte, Pedreira, Vulcão) e chegada no lago aos 600 m (~75 s). Cada fase nova devolve 1 coração; quem perde continua do começo da fase. Botão "Ver os episódios" leva ao canal.
- Queixa do dono em 17/12: "sai do ar num momento e não chega ao final". Antes não existia final. Defeito achado: com o áudio interrompido no celular, os sons se acumulavam sem parar (757 em 1 min). Corrigido; o laço também não morre mais com um erro.
- Editar SÓ `jogo/game.html`. `python3 jogo/montar.py` gera `jogo/index.html`. Teste obrigatório antes de publicar: ver o topo de `jogo/testar.cjs` (todas as partidas com CHEGOU e lista de erros vazia) e olhar as fotos.
- Publicar (Vercel, projeto tonelada-jogo, prj_sMOGdmzXhkiBgUpqoLZeShDlYBuj, time team_PdcjI3vGuv9ElnqMo5KI2uOK): commit e push, depois create_deployment target production com os 2 arquivos de `jogo/publicar/` (vercel.json e build.sh), trocando COMMIT pelo hash completo do commit e SHA256 pelo sha256sum do index.html. Depois conferir se o site mudou.
- Fase nova = cenário do episódio novo: só anunciar no vídeo quando já estiver no ar.

## REGRAS DO DONO (valem acima de tudo)
- Alvaro autorizou em 16/12/2026 que o Claude administre o canal e decida o que for melhor, sem perguntar. Avisar depois, em poucas palavras.
- Público geral (`made_for_kids` false). Nada de violência realista, marcas, pessoas reais, músicas ou personagens de terceiros.
- Nada pago. Roda só na nuvem.
- Declaração de IA no YouTube: "Não" enquanto for desenho 2D sem cena realista.

## AJUSTES DA SEMANA
(a tarefa "Admin sênior — Tonelada" escreve aqui; vale acima da fórmula)

### AJUSTES DA SEMANA (27/12) — administrador, valem para os eps. 5 (30/12) e 6 (02/01)
Números (2 dias de idade, dados até 24/12): continuaram assistindo ep. 1 = 48,9% (590/1.207), ep. 2 = 48,3% (503/1.042), ep. 3 = 44,3% (594/1.342; flash do clímax). Média assistida ep. 3 = 63,9% (meta 60% OK). Inscritos: 4 ganhos, 1 perdido em ~5.000 views (≈0,8 por 1.000). 96% das views vêm do feed de Shorts.
ACHADO DA SEMANA: nos 3 episódios a MAIOR queda depois do 1º segundo é a PRIMEIRA TROCA DE CENA, entre 4,5 e 6,5 s: ep. 1 1,51→1,34 (4–6 s), ep. 2 1,10→0,90 (4,6–6,2 s, corte para os tubarões), ep. 3 1,14→0,95 (4,8–6,4 s, "Devolvido!" e corte para o cabo de guerra). Cada vez ~1 em cada 6 pessoas que ainda estavam ali sai nesse corte: o 1º obstáculo termina, aparece uma tela nova e o dedo passa.
1. ABERTURA: SEM o flash do clímax: perigo inteiro no 1º quadro, como nos eps. 1 e 2. TESTE DO FLASH FECHADO em 30/12: PERDEU (continuaram assistindo no dia da estreia: ep. 3 41,8% e ep. 4 35,4% contra 46,7% e 48,7% dos eps. 1 e 2). Não usar mais.
2. MUDANÇA DA VEZ: "PONTE DOS 5 SEGUNDOS". Entre 3 e 8 s não pode haver fim de obstáculo seguido de corte seco. O 2º perigo ENTRA NA TELA (som + legenda "E AGORA?!" ou parecido) ANTES de o 1º terminar, no mesmo plano; a câmera desliza (pan/zoom) para o 2º em vez de cortar com flash branco. Nada de legenda de "conclusão" ("Devolvido!", "Pronto!") sozinha na tela: a conclusão divide a tela com a próxima ameaça. Métrica: queda da curva entre 15% e 20% do vídeo (base: -0,17 a -0,20 nos eps. 1-3). Meta: -0,10 ou menos. Ler nos eps. 5 e 6.
3. Mantém: 30 a 33 s, força absurda no clímax com peso em toneladas, carga fofa no fim, 3 patinhos, fimInscricao(u) com 3 s ou mais (botão vermelho do YouTube).
4. EP. 5 = MUNDO GIGANTE com o gato Bigode e o gancho "Inscreva-se para ver o Bigode de novo" (teste do Admin geral). A ponte dos 5 s vale também nele (ex.: a formiga ainda está sendo erguida quando a gota da mangueira cai).
5. Título: mantém o padrão campeão (perigo + "?!" + emoji). Sem mudança.

- 18/12/2026, pedido do dono: episódio especial "MUNDO GIGANTE" de vez em quando (1 a cada 4 episódios). Mesmo Tonelada, mesmo caminhão, mesmo traço 2D, mesma fórmula e bordão, mas visto como miniatura num lugar comum que vira gigante (quintal, cozinha, banheira, mesa de lanche): câmera baixa, no chão, objetos do dia a dia enormes ao fundo (formigas viram feras, uma gota d'água vira tsunami, um cachorro vira monstro). Obstáculos resolvidos no braço com o peso em toneladas (ex.: "Uma ervilha de 3 t! Só no braço!"). Inspiração: perfil Tiny Ride (carrinho minúsculo em cenários enormes), sem copiar e sem nada realista. Nada pago.
- Primeiro "Mundo Gigante" = ep. 5 (30/12): "O quintal gigante" (formiga gigante, mangueira-cachoeira, regador-tempestade; carga: uma joaninha bebê). Deserto passa para o ep. 7.
- MUNDO GIGANTE se passa SEMPRE numa mesma casa (aprovado pelo dono em 18/12/2026): quintal, cozinha, sala, banheiro, garagem, jardim. Os perigos vêm de quem vive ali: HUMANOS (só pés, mãos e sombras gigantes, nunca o rosto: chinelo pisando, vassoura varrendo, aspirador, cortador de grama, mangueira), INSETOS e bichos (formigas, aranha, besouro, abelha, lagartixa, gato, cachorro) e objetos (gota da torneira, ralo, ventilador, bola). Nada de violência realista: os bichos são vilões cômicos e no fim às vezes viram amigos.
- Temas do Mundo Gigante, em ordem: (5) o quintal gigante: formiga, mangueira, regador, carga joaninha bebê; (9) a cozinha: migalhas, torneira-tsunami, gato curioso; (13) a sala: aspirador-monstro, chinelo, controle remoto; (17) o banheiro: ralo-redemoinho, aranha, sabonete escorregadio; (21) a garagem e o jardim: cortador de grama, lagartixa, abelhas.
- Aprovado pelo dono em 18/12/2026 para o MUNDO GIGANTE:
  - VILÃO FIXO: o gato BIGODE (gordo, laranja, preguiçoso e curioso; vilão cômico, nunca machuca de verdade). Aparece em todo Mundo Gigante, cada vez chegando mais perto de pegar o Tonelada. Termina com um gancho ("Bigode vai voltar...") e pede a inscrição nesse momento: "Inscreva-se para ver o Bigode de novo".
  - O HUMANO NUNCA VÊ o Tonelada: chinelo e vassoura passam raspando e ninguém percebe.
  - FORÇA EM ESCALA ABSURDA: no clímax, o Tonelada minúsculo ergue algo do humano ou do Bigode (o chinelo com o pé dentro, a pata do gato) e vira o jogo. Legenda com o peso em toneladas.
  - Os 3 patinhos viram 3 PATINHOS DE BORRACHA escondidos pela casa ("Achou os 3 patinhos?").
  - Playlist "Tonelada no Mundo Gigante" quando houver 2 episódios.
- REGRA DO DONO (18/12/2026): em TODO episódio, normal ou Mundo Gigante, exaltar a FORÇA DESCOMUNAL do Tonelada. Ele nunca é frágil nem fofo por ser pequeno: mesmo miniatura, levanta, empurra e arremessa coisas muito maiores que ele (um tênis, uma maçã, um cachorro). Pelo menos 1 momento de força "impossível" por episódio, com o peso em toneladas na legenda, pausa curta e plano fechado no braço ou no rosto fazendo força, e a reação de espanto de quem vê (bicho, patinho). O clímax do episódio é sempre a maior demonstração de força.
- Depois de publicado, comparar com a média dos episódios normais (% que continuou assistindo e inscritos por 1.000 views). Se for igual ou melhor, manter 1 a cada 4; se for pior, voltar ao formato normal.
- JOGO: depois que o ep. 5 sair, criar a fase "Quintal Gigante" (mesmas regras de "Fase nova = cenário do episódio novo"); só anunciar quando estiver no ar.

## ORDEM DO ADMINISTRADOR GERAL (27/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, REGRAS e PEDIDOS DO DONO e AJUSTES vencem)
Números (28 dias até 24/12): 4 inscritos em 1.854 views engajadas = 2,2 por 1.000, o menor dos canais ativos com público.
1. PADRÃO A REPETIR: perigo inteiro no 1º quadro, título com pergunta e susto ("?!"), 31 a 32 s, força absurda no clímax. Os eps. 1 a 4 fazem de 1.000 a 1.200 views no 1º dia.
2. TESTE QUE ESTÁ FECHANDO, abertura "flash do clímax" (eps. 3 e 4): leitura parcial é de DERROTA. No dia da estreia, o ep. 3 segurou 41% (418 de 1.008) contra 47% do ep. 1 e 49% do ep. 2. O Admin sênior fecha em 30/12 com o ep. 4.
3. EP. 5 (30/12, produção de seg 28/12): abrir SEM o flash, com o perigo puro no 1º quadro. Só volta o flash se o ep. 4 passar de 50% e o Admin sênior escrever isso em AJUSTES.
4. PRÓXIMO TESTE, já no ep. 5 (Mundo Gigante): vilão fixo (gato Bigode) com gancho de continuação e o pedido "Inscreva-se para ver o Bigode de novo". Vale 1 a cada 4 episódios. Hipótese: quem quer a continuação se inscreve. Métricas: inscritos por 1.000 contra os eps. 1 a 4 e % que continuou assistindo. Primeira leitura em 06/01/2027; conclusão só com mais episódios.
Mínimo para concluir (regra geral v6): inscritos = 4 vídeos e ~2.000 views engajadas de cada lado; gancho (views engajadas ÷ views) = ~1.000 views de cada lado.

## FÓRMULA
- Quarta e sábado, 18:00 (Brasília). 28 a 40 s, 1080x1920, sem falas, legendas curtas no topo (máx. 2 linhas de ~20 letras).
- Primeiro quadro já com o perigo na tela e a legenda inteira. Nada de abertura com logo.
- 2 ou 3 obstáculos cada vez mais absurdos, resolvidos NO BRAÇO (bordão: "Só no braço!", com o peso em toneladas).
- O caminhão leva uma carga FRÁGIL misteriosa. O final revela a carga, fofa e inesperada, e explica o perigo quando der (ep. 2: a tubarão gigante era a mãe do bebê).
- O caminhão nunca pode estar numa situação que não faz sentido no cenário (o dono achou esquisito ele com as rodas dentro d'água em 16/12/2026). Se o lugar não é estrada, dê um jeito visível e engraçado: na água ele anda sobre `barco()` (boia gigante com motor).
- 3 patinhos escondidos por episódio (exatamente 3, em cenas diferentes, visíveis) e a pergunta "Achou os 3 patinhos escondidos?".
- PEDIDO INCISIVO (dono em 01/01/2027, a partir do ep. 7): a legenda logo antes da última cena chama direto, com a continuação: "Inscreva-se agora!" / "Sábado tem mais!" (trocar o dia pelo do próximo episódio). No Mundo Gigante: "Inscreva-se agora" / "e veja o Bigode voltar!". Tom de aventura, sem pressionar a criança.
- Última legenda: "Jogue grátis!" / "Link no perfil". Só escreva "Fase nova no jogo" se a fase já estiver no ar.
- Pedido do dono (20/12/2026): a ÚLTIMA CENA de todo episódio é fimInscricao(u) (base.js): Tonelada erguendo o caminhão, com "INSCREVA-SE NO CANAL!" no baú. No resto do episódio o baú continua com "FRÁGIL". Usa a paleta do episódio. Conferir nos quadros: texto do baú legível, rosto visível, mãos escondidas atrás do caminhão.
- Cada episódio tem paleta própria (ver PS e P0 em base.js) e pelo menos uma cena em plano fechado do herói.

## COMO PRODUZIR
- Peças do ep. 6 em `cenas_ep6.js` (reaproveitáveis): cidade(cam,T,{back,jump,sh}) ruas e prédios que pulam no impacto, predios, robo(x,y,k,T,m,{lx,cab,coracao},r) robô gigante de cara de tela (curioso/susto/bravo/tonto/triste/feliz/amor), roboOmbro + roboBraco (braço telescópico com garra; op>1.2 = garra aberta de lado; hs = tamanho da mão), roboBebe, viga, fumaca, camera(z,px,py,sx,sy).
- Peças do ep. 5 em `cenas_ep5.js` (Mundo Gigante, reaproveitáveis): quintal(cam,T,{back,mid,flores}) cenário em miniatura, bigode(x,y,k,T,m,{lx,body},r) gato vilão fixo (curioso/preguica/susto/tonto/esperto), pata (pata do gato com perna), formiga, mangueira + jato + poca, gota, joaninha ({bebe,voa}), patoB (patinho de BORRACHA), margarida, poeira.
- Peças do ep. 4 em `cenas_ep4.js` (reaproveitáveis): boneco (boneco de neve com cara, bravo/susto/tonto/feliz, nariz de cenoura opcional), pinheiro, coelho (com cenoura), avalanche, monte de neve, montanha nevada, serra (estrada na neve com gelo e precipício opcionais), neveFrente, flocos, bolaNeve.
- Peças do ep. 3 em `cenas_ep3.js` (reaproveitáveis): tornado(x,gy,k,T,m) com cara (bravo/susto/tonto/feliz), celeiro, fardo, ovelha, nuvem, campo/campoFrente (trigal), vento, palha, peso('40 t'), fromHero (posição da mão no mundo).
- `base.js`: personagens e peças (sky, truck, hero, face, duck, shark, giant, sea, splash, boia, barco, boulder, lava, rain, cap, zoom, start, hearts). `cenas_ep2.js` é o modelo: uma função por cena, SC com os tempos e frame(t).
- `somkit.py`: sons sintetizados; `som_ep2.py` é o modelo. Trilha sempre original.
- Testar quadros: `bash fazer.sh ep3 31 0,1,2,3,5,7,9,12` → olhar `quadros_ep3.jpg`. Vídeo: `bash fazer.sh ep3 31` → `saida/ep3.mp4`.
- Conferir SEMPRE, olhando quadros a cada ~1 s: herói nunca cortado nem atrás de objeto, rosto visível, legenda inteira e sem objeto por cima, mãos tocando o que ele segura, nada flutuando, 3 patinhos.
- Peças novas e boas (um vilão, um cenário) devem ser movidas para `base.js` para reaproveitar.

## EPISÓDIOS
| Ep | Data | Título | Link | Obstáculos | Carga |
|---|---|---|---|---|---|
| 1 | 16/12/2026 | Ele fez TUDO isso por um patinho?! 🦆 | https://youtube.com/shorts/i5USqK4qhzA | ponte, pedra, vulcão | 17 patinhos |
| 2 | 19/12/2026 18:00 (no ar) | Tem TUBARÃO na estrada?! Olha o que ele fez 🦈 | https://youtube.com/shorts/GW95OXMaGhc (versão com boia; a FnP_GwUriL4 ficou privada, não mexer) | tubarões, malabarismo, tubarão gigante (20 t) | bebê tubarão |
| 3 | 23/12/2026 18:00 (no ar) | O TORNADO jogou um CELEIRO nele?! 🌪️ | https://youtube.com/shorts/S-b_0kLnuMY | fardo (2 t), cabo de guerra pelo caminhão (15 t), celeiro (40 t); abertura FLASH DO CLÍMAX | ovelhinha (o tornado achou que era nuvem) |
| 4 | 26/12/2026 18:00 (no ar) | Um BONECO DE NEVE gigante na estrada?! ⛄ | https://youtube.com/shorts/lH98_Z-b2oo | pinheiro (8 t), caminhão escorregando no gelo até o precipício (18 t), avalanche + boneco de neve erguido (50 t); abertura FLASH DO CLÍMAX | coelhinho (comeu a cenoura-nariz do boneco; devolve no fim) |
| 5 | 30/12/2026 18:00 (programado) | Um GATO GIGANTE quer o caminhão?! 🐱 | https://youtube.com/shorts/0ChQ1TkXPFc | MUNDO GIGANTE (quintal): formiga gigante (3 t), mangueira dobrada no braço (8 t), pata do gato Bigode (50 t, prova aos 11 s) e o Bigode de pernas pro ar; ponte dos 5 s (gota cai com a formiga ainda erguida, câmera desliza sem corte até 9,6 s); sem flash; gancho "Inscreva-se pra ver o Bigode de novo!"; 31,8 s | joaninha bebê (o Bigode queria brincar com ela; volta pra mamãe) |
| 6 | 02/01/2027 18:00 (programado) | Um ROBÔ GIGANTE na cidade?! 🤖 | https://youtube.com/shorts/0vDIR8zxz0E | CIDADE: viga derrubada pelo robô (5 t), mão de 80 t descendo no caminhão (prova aos 5,8 s, close no rosto), robô inteiro derrubado (300 t); ponte dos 5 s (a mão entra com a viga ainda erguida, câmera desliza, sem corte até 9,6 s); sem flash; 31,2 s | robô bebê (o gigante só queria o filhote de volta) |
| Musical 1 (EXTRA, fora da numeração) | 04/01/2027 18:00 (programado) | TUBARÃO, tornado e robô gigante?! 🎶 A música do Tonelada | https://youtube.com/shorts/UNLjXHsBJno | TESTE DE SHORT MUSICAL (pedido do dono, 02/01): 36 s, legenda de karaokê, melhores cenas dos eps. 2, 3, 4 e 6 + cena nova dos patinhos pulando no baú; melodia tradicional "Here We Go Round the Mulberry Bush" (domínio público, impressa em 1842), arranjo e letra nossos, sem voz. Fazer: `bash fazer_musica.sh` | 4 patinhos |

## TESTE DO SHORT MUSICAL (02/01/2027)
- Pergunta do teste: música com letra na tela segura mais gente que o episódio normal? Ler em 11/01 (7 dias): % que continuou assistindo (base 44% a 49%) e média assistida (base 64%). Repetir, no máximo 1 a cada 2 semanas, só se ganhar nas DUAS; se perder em uma, não repetir.
- Não conta como episódio, não muda a fila nem os dias (qua e sáb). Só usar melodia tradicional em domínio público com arranjo nosso; letra sempre nossa.

- VERSÃO CANTADA (02/01, o dono estranhou a falta de voz): música pronta no Suno, exportada pelo Studio (id c81e79b1-a534-48e8-b01b-81e5c704b1ad), letra igual, melodia ORIGINAL (não é a tradicional). Clipe refeito com os tempos reais (fazer_voz.sh, 42,2 s); FALTA só o arquivo de áudio. Quando sair: tornar privado o UNLjXHsBJno (instrumental) e programar a cantada no mesmo horário, com a descrição sem a linha da melodia tradicional.

## FILA DE TEMAS
7. Deserto com areia movediça (06/01)
8. Fundo do mar com um polvo gigante, caminhão no barco() (09/01)
9. MUNDO GIGANTE: a cozinha (migalhas, torneira-tsunami, Bigode chega mais perto) (13/01)
10. Floresta com um urso-pardo gigante e uma ponte de troncos (16/01)
