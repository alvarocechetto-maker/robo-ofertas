# Pipo — Estado do canal (@pipodatela, UCdHToTV0QSSYwEJCQzRuUGA)

## PUBLICAÇÃO (16/12) — ler antes de enviar qualquer episódio
- Quem publica os eps. 1 a 4: SÓ a tarefa "Publicar episódios do Pipo no YouTube (nuvem)" (trig_0129uCsDGUFV2XZ6oZQHzm96, 16/12 16:10). Nenhuma outra conversa deve enviá-los. O ep. 5 é da tarefa "Pipo: criar o episódio 5 (nuvem)" (trig_01RvTTCNsu9g3JHGktjPqVU6, 21/12 13:20). As duas tarefas antigas, presas ao computador, foram substituídas em 16/12 a pedido do dono: não religar.
- Trava contra envio em dobro: antes de cada episódio, conferir em `yt_uploads` e `yt_videos` (Supabase) e na página pública do canal se ele já existe (a nuvem não abre o Studio). Se existir, ou se o status for "enviando" ou incerto, não reenviar: avisar o dono.
- Caminho: NOSSO APP primeiro (COMO_FUNCIONA.md, 3A). O dono deu a permissão do Pipo em 16/12 09:27 (`can_upload` = true). Não usar Chrome nem o computador do dono. Se terminar em "erro", corrigir e repetir uma vez com o mesmo slug; se falhar de novo, avisar o dono.
  - Ep. 1 sai na hora: mandar `"privacy":"public"` SEM `publish_at` (sem isso o app deixa privado). Eps. 2 a 4: `publish_at` com a data do calendário. Sempre `made_for_kids` true.
  - Um por vez: só mandar o próximo depois de "enviado" (o app carrega o arquivo inteiro na memória; o ep. 4 tem 82 MB e ainda não há envio real testado).
  - `error` só da capa: vídeo certo; capa personalizada pode depender da verificação por telefone. Playlist: o app não faz; fica como pendência para o dono.
  - Depois do ep. 1, abrir o link sem login e confirmar que está público ANTES de mandar os outros. A trava que deixava privados os envios de projetos não auditados acabou em 02/11/2026 (histórico da API do YouTube), mas conferir.
- Arquivos: `estudio/pipo/episodios/` e `estudio/pipo/capas/`. Código e voz para o ep. 5: `estudio/pipo/producao/` (ver LEIA-ME.md).

## AJUSTES DA SEMANA (16/12) — a produção segue esta seção ACIMA das outras instruções
Base: o canal ainda não tem episódio longo com dados (43 views no total, todas de 4 Shorts de teste). As regras abaixo vêm de concorrentes e do YouTube; são hipóteses a confirmar com os eps. 1 a 4. Não regravar os eps. 1 a 4, já prontos.
1. DURAÇÃO: 3:00 a 4:00. Só passar disso quando a retenção dos primeiros episódios justificar.
   Dado: no Bento e Totó, os 5 vídeos de 3–4 min têm mediana de 318 mil views/dia de vida, contra 31 mil nos 3 de 6–11 min. O Booba começou com 3–4 min e só depois passou a 4–5 e 7 min. (Ressalva: Bento é musical e antigo; amostra pequena.)
2. TEMA DO EP. 5 (24/12, 10:00): NATAL, lugar novo = sala com a árvore de Natal (enfeites, pisca-pisca, caixas). História original, sem Papai Noel de marca nem personagem de terceiros. EP. 6: PRAIA (férias).
   Dado: "Eu tô de Férias" (Bento e Totó, 05/12, 4:04) fez 8,8 milhões em 11 dias; o episódio de Natal da Turma da CapiMara fez 4.930 em 3 dias, contra ~1.200 de mediana dos Shorts dela.
3. ABERTURA (0–15 s), a testar: sem vinheta nem logo. 0–3 s Pipo já em cena, em close, com movimento; até 8 s aparece o objeto/problema; até 15 s a primeira confusão física.
   Motivo: hipótese, sem curva de retenção própria ainda. Conferir o ponto de 15 s assim que houver dados.
4. HISTÓRIA: uma só, com problema > 3 tentativas > solução gentil (ajudar, dividir, arrumar). Algo novo na tela a cada 5–8 s (hipótese). Sem susto forte, perigo imitável ou produto/marca.
   Dado: o YouTube recomenda mais o conteúdo infantil de alta qualidade (gentileza, curiosidade, história clara) e pode limitar anúncios do que é confuso, comercial ou enganoso.
5. EMBALAGEM E SEQUÊNCIA:
   - Título: "Pipo e/no <lugar ou coisa> <1–2 emojis> | Desenho infantil sem falas". Sem caixa alta, sem lista de palavras-chave.
   - Miniatura: rosto do Pipo grande (~1/3 do quadro), emoção clara, 1 objeto do lugar, fundo de cor lisa contrastando com o Pipo, sem texto. Cor de fundo diferente a cada episódio.
   - Descrição: 2 linhas contando a história + link da playlist.
   - Playlist "Pipo | Episódios completos", em ordem, com todo episódio dentro.
   Dado: conteúdo para crianças não tem tela final, cards, comentários nem notificações; a sequência depende de playlist e sugeridos.
   - Coletânea: só depois de 6 episódios no ar (~20 min), com abertura nova. No Bento, as 3 coletâneas de 17–23 min têm mediana de 172 mil views/dia, 2º melhor formato.
   - Shorts: não repetir o mesmo corte. Os 4 de teste são variações da mesma cena e somam 43 views.

## Calendário conhecido (conferido nas tarefas em 16/12)
| Ep. | Título | Data | Situação em 16/12 de manhã |
|---|---|---|---|
| 1 | Pipo e as Frutas Coloridas | 16/12 (envio às 16:10) | ainda não publicado |
| 2 | Pipo e a Poça de Lama | 18/12 10:00 | a programar em 16/12 |
| 3 | Pipo e o Arco-Íris | 20/12 10:00 | a programar em 16/12 |
| 4 | Pipo no Supermercado | 22/12 10:00 | a programar em 16/12 |
| 5 | Natal (ver ajuste 2) | 24/12 10:00 | produção em 21/12 |

## Roteiro por segundo (a produção preenche; sem isto não dá para ligar abandono à cena)
| Ep. | Duração | 0–15 s | Cenas (mm:ss — o que acontece) | Link |
|---|---|---|---|---|

## Histórico de ajustes
- 16/12: primeira fórmula (duração 3–4 min, Natal/férias, abertura em 15 s, história em 3 tentativas, embalagem/playlist). Avaliar em 22/12.
