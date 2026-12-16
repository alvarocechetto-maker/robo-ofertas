# Tonelada — estado do canal

Canal YouTube: Tonelada (@otoneladaoficial, ID UC76acTQm8KRsL-spcVwTLnw). Era o Capy Tico até 16/12/2026. Os 2 vídeos antigos estão privados: não mexer.
Jogo: https://tonelada-jogo.vercel.app (link no perfil). Fonte em `jogo/`.

## REGRAS DO DONO (valem acima de tudo)
- Alvaro autorizou em 16/12/2026 que o Claude administre o canal e decida o que for melhor, sem perguntar. Avisar depois, em poucas palavras.
- Público geral (`made_for_kids` false). Nada de violência realista, marcas, pessoas reais, músicas ou personagens de terceiros.
- Nada pago. Roda só na nuvem.
- Declaração de IA no YouTube: "Não" enquanto for desenho 2D sem cena realista.

## AJUSTES DA SEMANA
(a tarefa "Admin sênior — Tonelada" escreve aqui; vale acima da fórmula)

## FÓRMULA
- Quarta e sábado, 18:00 (Brasília). 28 a 40 s, 1080x1920, sem falas, legendas curtas no topo (máx. 2 linhas de ~20 letras).
- Primeiro quadro já com o perigo na tela e a legenda inteira. Nada de abertura com logo.
- 2 ou 3 obstáculos cada vez mais absurdos, resolvidos NO BRAÇO (bordão: "Só no braço!", com o peso em toneladas).
- O caminhão leva uma carga FRÁGIL misteriosa. O final revela a carga, fofa e inesperada, e explica o perigo quando der (ep. 2: a tubarão gigante era a mãe do bebê).
- O caminhão nunca pode estar numa situação que não faz sentido no cenário (o dono achou esquisito ele com as rodas dentro d'água em 16/12/2026). Se o lugar não é estrada, dê um jeito visível e engraçado: na água ele anda sobre `barco()` (boia gigante com motor).
- 3 patinhos escondidos por episódio (exatamente 3, em cenas diferentes, visíveis) e a pergunta "Achou os 3 patinhos escondidos?".
- Última legenda: "Jogue grátis!" / "Link no perfil". Só escreva "Fase nova no jogo" se a fase já estiver no ar.
- Cada episódio tem paleta própria (ver PS e P0 em base.js) e pelo menos uma cena em plano fechado do herói.

## COMO PRODUZIR
- `base.js`: personagens e peças (sky, truck, hero, face, duck, shark, giant, sea, splash, boia, barco, boulder, lava, rain, cap, zoom, start, hearts). `cenas_ep2.js` é o modelo: uma função por cena, SC com os tempos e frame(t).
- `somkit.py`: sons sintetizados; `som_ep2.py` é o modelo. Trilha sempre original.
- Testar quadros: `bash fazer.sh ep3 31 0,1,2,3,5,7,9,12` → olhar `quadros_ep3.jpg`. Vídeo: `bash fazer.sh ep3 31` → `saida/ep3.mp4`.
- Conferir SEMPRE, olhando quadros a cada ~1 s: herói nunca cortado nem atrás de objeto, rosto visível, legenda inteira e sem objeto por cima, mãos tocando o que ele segura, nada flutuando, 3 patinhos.
- Peças novas e boas (um vilão, um cenário) devem ser movidas para `base.js` para reaproveitar.

## EPISÓDIOS
| Ep | Data | Título | Link | Obstáculos | Carga |
|---|---|---|---|---|---|
| 1 | 16/12/2026 | Ele fez TUDO isso por um patinho?! 🦆 | https://youtube.com/shorts/i5USqK4qhzA | ponte, pedra, vulcão | 17 patinhos |
| 2 | 19/12/2026 18:00 (programado) | Tem TUBARÃO na estrada?! Olha o que ele fez 🦈 | https://youtube.com/shorts/GW95OXMaGhc (versão com boia; a FnP_GwUriL4 ficou privada, não mexer) | tubarões, malabarismo, tubarão gigante (20 t) | bebê tubarão |

## FILA DE TEMAS
3. Tornado que leva o caminhão (23/12)
4. Nevasca e avalanche (26/12)
5. Deserto com areia movediça (30/12)
6. Cidade com um robô gigante (02/01)
