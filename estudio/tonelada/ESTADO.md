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

### AJUSTES DA SEMANA (20/12) — administrador, valem para os eps. 3 (23/12) e 4 (26/12)
Motivo (dados do ep. 1, 2 dias): só 48,8% continuaram assistindo (meta 65%), mas quem fica assiste em média ~100% do vídeo (revê). O problema é o DEDO PASSAR no 1º segundo, não o meio do vídeo. Inscritos: 1 em ~1.200 views.
1. TESTE DA VEZ: ABERTURA "FLASH DO CLÍMAX". Os primeiros 0,8 a 1,2 s mostram o MAIOR momento de força do próprio episódio (plano fechado: Tonelada erguendo a coisa impossível, legenda grande com o peso, ex.: "40 TONELADAS?!"). Depois corte seco com legenda "8 segundos antes..." e o episódio segue normal, com o perigo na tela. A cena do flash tem que aparecer de novo, inteira, no clímax (regra da capa). Hipótese: sobe "continuaram assistindo" de ~49% para 55%+. Medir eps. 3 e 4 contra eps. 1 e 2 na mesma idade (2 dias). Só isso muda na abertura; o resto da fórmula fica igual.
2. PEDIDO DE INSCRIÇÃO (pedido do dono 20/12): ÚLTIMA CENA de todo episódio = fimInscricao(u) do base.js, ~3 s: Tonelada ergue o caminhão acima da cabeça e o baú mostra "INSCREVA-SE / NO CANAL!"; legenda de cima "Jogue grátis!" / "Link no perfil" (ou "Fase nova no jogo!" / "Link no perfil", se já estiver no ar). Vem logo depois da revelação da carga e da pergunta dos patinhos. Métrica: inscritos por 1.000 views (ep. 1: ~0,8).
3. Duração: 30 a 35 s (o ep. 2 tem 31 s e o ep. 1, 42 s; a curva do ep. 1 perde gente aos ~19 s). Tirar respiros entre obstáculos.
4. No ep. 1 há queda aos 4–6 s (primeira troca de cena). O 1º obstáculo começa a ser resolvido até os 5 s; nada de cena só de "apresentação".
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
- Última legenda: "Jogue grátis!" / "Link no perfil". Só escreva "Fase nova no jogo" se a fase já estiver no ar.
- Pedido do dono (20/12/2026): a ÚLTIMA CENA de todo episódio é fimInscricao(u) (base.js): Tonelada erguendo o caminhão, com "INSCREVA-SE NO CANAL!" no baú. No resto do episódio o baú continua com "FRÁGIL". Usa a paleta do episódio. Conferir nos quadros: texto do baú legível, rosto visível, mãos escondidas atrás do caminhão.
- Cada episódio tem paleta própria (ver PS e P0 em base.js) e pelo menos uma cena em plano fechado do herói.

## COMO PRODUZIR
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
| 4 | 26/12/2026 18:00 (programado) | Um BONECO DE NEVE gigante na estrada?! ⛄ | https://youtube.com/shorts/lH98_Z-b2oo | pinheiro (8 t), caminhão escorregando no gelo até o precipício (18 t), avalanche + boneco de neve erguido (50 t); abertura FLASH DO CLÍMAX | coelhinho (comeu a cenoura-nariz do boneco; devolve no fim) |

## FILA DE TEMAS
5. MUNDO GIGANTE: o quintal gigante (30/12)
6. Cidade com um robô gigante (02/01)
7. Deserto com areia movediça (06/01)
8. Fundo do mar com um polvo gigante, caminhão no barco() (09/01)
