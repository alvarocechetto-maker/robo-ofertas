# Refúgio de Louvor — diário do administrador

## TESTE PLANEJADO (anotado em 02/01/2027; começa no lote 3, de 10/01 em diante): pedido de inscrição no meio
Origem: o Alvaro perguntou em 02/01 se dá para pedir inscrição nos Shorts sem exagero; desenho sugerido pelo coordenador do projeto.
- **Situação:** nos quizzes 1 a 14 o pedido só existe no final (1 a 7 sem o botão padrão novo; 8 a 14 com ele e a fala "Se inscreve agora: ..."). Nada no meio. Os já programados não mudam.
- **Motivo:** leitura do coordenador em yt_video_retention, quizzes 1 a 4: no ponto em que o botão aparece restam 14% a 33% da audiência, contra 59% a 82% na metade. Refazer essa leitura na rodada.
- **Hipótese:** pedir na metade, para mais gente, rende mais inscritos por mil views engajadas sem derrubar a retenção.
- **Versão TESTE:** logo depois da resposta 3, ~2 s, sem parar o quiz (a folha já rola para a pergunta 4): botão pequeno, longe dos botões do Shorts e sem cobrir opções nem gravura; fala "Se inscreve agora: amanhã tem mais." (variar; só dizer "amanhã" com vídeo programado). A fala "Acertou as três? Se inscreve..." foi adaptada porque a REGRA DO DONO manda a ordem vir primeiro. No final: "Quantas você acertou? Comenta o número!" e o botão só na imagem, sem fala.
- **Versão CONTROLE:** como os quizzes 8 a 14 (pedido falado só no final).
- **Divisão:** lote 3 com 4 TESTE e 3 CONTROLE, alternados, com os mesmos formatos dos dois lados para não misturar com o teste de formato.
- **Métricas:** inscritos por mil engajadas; retenção no ponto do pedido e 3 s depois, contra o mesmo ponto no controle; % assistida; comentários.
- **Concluir só com** 4 vídeos e ~2.000 engajadas de cada lado (provável depois do lote 4). **Parar antes** se a queda no ponto do pedido for claramente maior que no controle em 3 vídeos.
- **Falta fazer:** opção no estudio/quiz_biblia.py (ex.: campo "pedido_meio" no roteiro), hoje o botão só é desenhado no fim. Conferir em quadros antes de enviar.

## Rodada de 01/01/2027 (1ª leitura do quiz)
Totais lidos em 01/01, 6h17; dados analíticos (engajadas, % assistida, inscritos) só até 29/12. Os quizzes 4 e 5 ainda não têm esses dados.

| Nº | Formato | Idade | Views | Views no 1º dia (analytics) | Engajadas ÷ views (1º dia) | % assistida (total) | Inscritos | por mil engajadas | Curtidas | Coment. |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 pegadinhas | verdade ou mentira | 4,9 d | 1.254 | 1.150 | 52,3% | 72,2% | 2 | 3,1 | 24 | 0 |
| 2 Jesus | múltipla | 3,9 d | 1.268 | 1.138 | 41,2% | 70,9% | 3 | 5,8 | 27 | 0 |
| 3 animais | múltipla | 2,9 d | 1.208 | 1.112 | 43,8% | 57,2% | 0 | 0 | 16 | 0 |
| 4 complete | complete | 1,9 d | 1.194 | sem dado | sem dado | sem dado | sem dado | sem dado | 33 | 2 |
| 5 imagem | pela imagem | 0,9 d | 865 | sem dado | sem dado | sem dado | sem dado | sem dado | 18 | 1 |

Canal: 1 inscrito em 27/12, 9 em 01/01. Views do canal: 49 para 4.826.
- **Leitura:** cada vídeo ganha ~1.100 views no 1º dia e para em ~1.200: a distribuição inicial não se renova. Inscritos ainda fracos perto dos outros canais (5,6 a 14,3 por mil engajadas). Não se sabe ainda a causa.
- **Pistas, não conclusão** (600 engajadas por vídeo; o mínimo é ~1.000 views de cada lado para gancho e 4 vídeos para inscritos): verdade ou mentira segura mais gente no começo; "complete" teve mais curtidas e os primeiros comentários com a nota; "animais" perdeu gente no fim (7,8% chegam ao final, contra 18% e 19%).

### Decisão para o lote 2 (03 a 09/01)
- **Teste da vez (o mesmo, ordem de 27/12):** formato da pergunta. 5 de 7 nos dois que foram melhor: verdade ou mentira (8, 10, 12) e complete (9, 13). 2 de 7 nos outros: múltipla (11, Dia de Reis) e pela imagem (14). Nunca dois iguais seguidos. Decisão em 15/01.
- **Mudança obrigatória, não é teste nosso (REGRA DO DONO de 01/01):** pedido "Se inscreve agora: amanhã tem ..." com o botão vermelho. Primeiro vídeo com ele: nº 8. Comparar inscritos por mil engajadas, 1 a 7 contra 8 em diante. Atenção: formato e pedido mudam juntos, então a comparação de formatos por inscritos só vale dentro do lote 2; gancho e % assistida comparam os dois lotes.
- **Próxima rodada (08/01):** medir 1 a 5 com 7 dias e 6 a 11 com 48 a 72 h.

## Semana de 16/12/2026 (1ª análise; não havia ajustes anteriores)
**Dados até 13/12** (painel sincronizado em 16/12).

| | 07–13/12 | 30/11–06/12 |
|---|---|---|
| Views do canal | 14 | 265 |
| das quais gospel | 9 | 0 |
| Minutos | 10 | 16 |

A queda não é do gospel: as 265 views eram dos Shorts de rock da marca antiga, hoje privados.

- **Monetização:** 1 inscrito de 1.000. Gospel público: ~9 min (0,15 h) de 4.000 h. Views em Shorts públicos: 0 de 10 milhões.
- **Vídeos:** Refúgio: 9 views, 36% assistida em 10/12; origem 5 sugeridos + 4 página do canal, 0 busca. Mesmo no Deserto: 0 views em 3,5 dias.
- **Saiu vídeo novo:** Mesmo no Deserto, 12/12 19:00.
- **Sem dado ainda:** impressões/CTR, retenção, termos de busca e idade/país do gospel. Os dados de público misturam o rock: não usar.
- **Concorrentes** (1 só dia de coleta; "views/dia" = média desde a publicação): Gospel Bênção Divina, coletânea de 86 min: 430.516 views (~6.400/dia). Formatos na tabela de regras do ESTADO.md.
- **vidIQ:** 0 créditos (renova 17/12) e só o PuraMente conectado. Sem volume de busca esta semana: títulos decididos pelos concorrentes. Edições feitas pelo Windsor.
- **Miniaturas:** não foi possível abrir as imagens nesta sessão; não avaliadas.
- O canal de referência do dono, Gospel Mais Ouvidos (UCAz70LN4UYVc_Y7DVfrmlIw), não está em yt_competitors.

### Edições em vídeos (2 de 3 permitidas)
**2K_GMpc8gIs** (0 views, 0 tags)
- Título antes: Mesmo no Deserto 🙏 Louvor de Fé e Esperança | Música Gospel | Refúgio de Louvor
- Título depois: Mesmo no Deserto Eu Vou Te Louvar 🙏 Louvor para Quem Está Passando pelo Deserto | Gospel 2026
- Descrição antes (abertura): "Mesmo no Deserto" é um louvor para quem está atravessando um tempo difícil e ainda escolhe confiar. O deserto não é o destino, é caminho. 🙏

**dWfjokr3SrU** (9 views, 0 de busca, 0 tags)
- Título antes: Refúgio 🙏 Louvor para Orar e Descansar | Música Gospel | Refúgio de Louvor
- Título depois: Tu És Meu Refúgio 🙏 Louvor para Acalmar o Coração e Descansar em Deus | Gospel 2026
- Descrição antes (abertura): "Refúgio" é um louvor para os momentos em que a noite pesa e o coração precisa de abrigo. Ouça, ore e descanse na presença de Deus. 🙏

Nos dois: abertura nova com a necessidade da pessoa, link para o outro vídeo, 15 tags (antes nenhuma). "Novos louvores toda semana" virou "para ouvir os próximos louvores", porque não há produção semanal. Letra, versículo e aviso de IA mantidos.

### Conferir em 22/12
1. Views e buscas dos 2 vídeos editados, contra 9 e 0.
2. Se as 3 músicas privadas foram ao ar.
3. Primeiros dados de impressões/CTR.
4. Velocidade real dos concorrentes (haverá 7 dias de coleta).
5. vidIQ com créditos: volume de "louvor para acalmar o coração", "louvor para orar", "louvor para dormir".
