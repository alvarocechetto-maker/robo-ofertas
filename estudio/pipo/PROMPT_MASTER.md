# PROMPT MASTER — Pipo (@pipodatela)
Regra única de produção de cada episódio. Quem produzir um episódio novo (tarefa ou conversa) segue este arquivo, junto com a seção AJUSTES DA SEMANA do ESTADO.md. Se os dois discordarem, vale o mais recente, com data.

## 1. Objetivo de cada episódio (métricas)
- Retenção: manter 60%+ do público até 0:30 e 40%+ na média do vídeo (meta inicial; rever com dados reais).
- CTR da capa: 5%+ (sem capa própria, depende do quadro escolhido no Studio).
- Sessão: cada episódio termina levando ao próximo pela playlist "Pipo | Episódios completos".
- Toda decisão abaixo serve a uma dessas três. Sem dado próprio, é hipótese: marcar no Histórico do ESTADO.md para conferir depois.

## 2. Estrutura (3:00 a 4:00)
| Tempo | O que acontece |
|---|---|
| 0:00–0:03 | Pipo já em cena, em close, se mexendo. Sem vinheta, logo ou título. |
| até 0:08 | Aparece o objeto ou problema do episódio. |
| até 0:15 | Primeira confusão física (cai, gruda, estica, muda de cor). |
| 0:15–2:30 | Problema > 3 tentativas, cada uma com graça diferente e um fracasso claro. Algo novo na tela a cada 5–8 s. |
| 2:30–3:30 | Solução gentil: ajudar, dividir, arrumar. Um amigo pequeno (bicho) participa. |
| últimos 10 s | Recompensa visual (cor, luz, festa) e fechamento calmo. Sem tela "inscreva-se". |

## 3. Som e voz do Pipo (regra de 17/12, endurecida em 19/12)
- 19/12: o dono ainda ouvia "ai, ai, ai". Agora NENHUMA exclamação com voz: espanto, esforço e tristeza são apito/plim/boing (bloco de 19/12 no audio5.py). Voz só em risadinha, "hum", "ôoo", bocejo e ronco. Vale para Shorts e episódios.
- O Pipo NÃO fala palavras e NÃO diz "ai". O som de espanto/alegria é só a vogal "a" ou "ô" (clip `_AW` dos scripts audio*.py), nunca o clip antigo `Q.AA`, que termina em "i" e soava como "ai".
- No máximo UMA exclamação a cada 8 s (a função `wow()` já limita; o script imprime "uau mantidos"). Meta: até ~15 por episódio de 4 min. Antes de 17/12 eram ~20.
- Reações variadas valem mais que repetidas: risadinha, "hum?", "ôoo", "plim" de ideia, bocejo. Nunca o mesmo som duas vezes seguidas.
- Música baixa por baixo da voz (voz ~6–7 dB acima). Loudness final -16 LUFS, pico -1,5 dBTP.
- Conferência obrigatória antes de enviar: ouvir 3 trechos (0:00–0:30, meio, final) e checar se nenhuma exclamação soa como "ai".

## 4. Conteúdo
- Um lugar por episódio, novo a cada vez (casa, jardim, supermercado, praia...). Datas sazonais ganham prioridade (Natal, férias, Carnaval, Páscoa).
- Sem susto forte, perigo imitável (tomada, fogo, faca, altura sem proteção), marca, produto real ou personagem de terceiros.
- Cores vivas e contraste: o Pipo verde nunca sobre fundo verde.

## 5. Embalagem
- Título: "Pipo e/no <lugar ou coisa> <1–2 emojis> | Desenho infantil sem falas".
- Capa: rosto do Pipo grande (~1/3), emoção clara, 1 objeto, fundo liso de cor diferente a cada episódio, sem texto. Enquanto a capa própria não for liberada, escolher no Studio o quadro com o Pipo maior e mais expressivo.
- Descrição: 2 linhas contando a história de verdade (conferir com o roteiro por segundo) + "▶ Todos os episódios do Pipo: https://www.youtube.com/playlist?list=PLCY-Dk8qnE44".
- Categoria 1 (Filme e animação), `made_for_kids` true, idioma pt-BR, tags: desenho infantil, desenho sem falas, pipo, desenho para bebês, desenho calmo.
- Publicação às 10:00 (13:00 UTC). Todo episódio entra na playlist.

## 6. Depois de publicar
- Registrar no ESTADO.md: link, duração, roteiro por segundo (marcos a cada 3–10 s), quantas exclamações ficaram.
- Após 48 h: retenção em 0:15, 0:30 e média; CTR; comparar com os anteriores e anotar o ajuste no Histórico.
