# Refúgio de Louvor — ESTADO

## LOUVOR NOVO TODA SEMANA (pedido do dono, 02/01/2027)
Um louvor original por semana, aos sábados, 12h07 de Brasília (o quiz continua às 19h). Vale junto com o quiz; tudo no ramo `claude/project-thread-xopmgv`.
1. Letra própria com base bíblica conferida; tema na ordem: casa/família, gratidão, adoração/Espírito Santo, deserto/fé. Suno v6.1: gerar 2 versões, ouvir (audio-listen) e escolher pela dicção.
2. Áudio SEM o PC (pedido do dono, 02/01/2027): `audio-download` em wav com `confirm: true`, direto da nuvem. Gasta 1 dos 60 downloads por mês já incluídos no Premier (voltam todo dia 10; não acumulam; baixar de novo a mesma música não gasta). A cota é dividida com os outros canais: logo depois do dia 10, compor e baixar os louvores do mês inteiro e guardar os wav em `/mnt/project-files/louvores/` (manter sempre 2 de reserva). Nunca comprar downloads nem créditos. Alinhamento: usar o id do MESMO arquivo que foi baixado.
   Reserva, só se a cota acabar e o PC estiver ligado: Suno Studio no navegador embutido (Edit Your Song → Open → Single-track → Export → Full Song; id novo). Ele muda um pouco o andamento: pegar o alinhamento pelo id NOVO (no de 02/01 deu até 0,45 s de diferença).
3. Letra com tempos: audio-lyrics-alignment → louvores/<slug>.letra.json. Roteiro: louvores/<slug>.json. Render: `python3 estudio/louvor.py roteiro.json audio.wav saida` (pip install fonttools; ~6 min; mp4 abaixo de 90 MB).
4. Clipes grátis do Pexels, com gente, sem vinho/garrafas/taças nem bandeira de outro país. Ver a folha de quadros do vídeo inteiro e a capa antes de enviar.
5. Enviar por yt-upload (categoria 10) e reaplicar a capa por yt-ajuste ~5 min depois.

| Data | Louvor | Tema | Base | Link |
|---|---|---|---|---|
| 16/01/2027 | Sopra em Mim de Novo | adoração/Espírito Santo | Ez 37, Jo 20:22 | áudio e letra prontos (Suno c4bf6891), falta vídeo |
| 09/01/2027 | Obrigado por Mais um Dia | gratidão | Sl 103:2, Lm 3:22-23 | áudio e letra prontos (Suno 015cf544), falta vídeo |
| 02/01/2027 | Fica com a Gente, Senhor | família/lar | Lc 24:29, Js 24:15 | https://youtu.be/7AefIdaRff0 (sai 02/01, 12h07) |

## ATENÇÃO (27/12): O ESTADO ATUAL DESTE CANAL ESTÁ NO RAMO `claude/project-thread-xgpqqe`
Não produzir nem enviar quiz pelo main. A seção "ONDE PAROU" abaixo está VENCIDA: os quizzes 1 a 7 já foram enviados e estão programados de 27/12 a 02/01, às 19:00 (conferido em yt_uploads em 27/12). Ler o atual com `git show origin/claude/project-thread-xgpqqe:estudio/refugio-de-louvor/ESTADO.md`. Produzir por aqui duplicaria os vídeos.

## ORDEM DO ADMINISTRADOR GERAL (27/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, REGRAS e PEDIDOS DO DONO e AJUSTES vencem)
Números: o quiz estreia hoje (27/12, 19:00). A fase de louvores teve 129 views engajadas em 28 dias: não serve de base.
1. PADRÃO: ainda não existe. Manter a folha com gravura, a referência bíblica e o tema de amanhã anunciado no fim.
2. TESTE DA VEZ: o formato da pergunta (verdade ou mentira, múltipla escolha, complete, pela imagem). O lote 1 já roda os quatro. Hipótese: um deles segura mais e puxa mais comentários. Métricas: % que continuou assistindo, comentários e inscritos por 1.000. Primeira leitura na rodada de sex 01/01; decisão em 15/01/2027, com 2 lotes.
3. No lote 2, repetir em 5 de 7 os formatos que mais seguraram e deixar 2 de 7 para os outros. Nunca dois iguais seguidos.
Mínimo para concluir (regra geral v6): inscritos = 4 vídeos e ~2.000 views engajadas de cada lado; gancho (views engajadas ÷ views) = ~1.000 views de cada lado.


## CANAL REATIVADO EM 26/12/2026 COMO QUIZ BÍBLICO — vale ACIMA de tudo abaixo
Pedido do Alvaro (26/12/2026): canal escolhido, criado e administrado 100% pelo Claude, com participação ZERO dele. Não pedir login, telefone, aprovação nem nada a ele.
- **Nicho:** quiz bíblico em Shorts, um por dia, 19:00 (Brasília). Motivo (YouTube, 26/12): Minuto do Quiz, criado em 29/10/2026, 9.890 inscritos e 5,9 mi de views, melhor vídeo dos últimos 2 meses = quiz bíblico (1,44 mi em 9 dias); Quiz Zone (41 mil inscritos), bíblicos de 463 mil a 1,1 mi; CoolCert Quiz, bíblico 1,34 mi. Os títulos deles são só rótulos; aqui o título é um desafio.
- **Diferença do nosso:** folha impressa com gravuras de Gustave Doré (domínio público), referência bíblica e explicação à mão em cada resposta, formato que muda a cada dia (verdade ou mentira, múltipla escolha, complete, pela imagem, números). O YouTube não monetiza molde repetitivo: nunca publicar dois iguais seguidos.
- **Limites:** sem gastar, sem apagar vídeos antigos, sem copiar perguntas ou artes de outros canais, sem afirmar estatística inventada ("90% erra"). Toda resposta conferida no texto bíblico; evitar pergunta em que católicos e evangélicos respondem diferente (número de livros, irmãos de Jesus etc.).
- **Não dá para fazer sem o Alvaro:** nome, @ e foto do canal. Ficam como estão. Capa própria só se o canal aceitar; o 1º quadro já funciona como capa.
- As 5 músicas gospel continuam públicas, sem produção nova.
- As regras de música abaixo ficam guardadas, não valem para o quiz.

### ONDE PAROU (26/12/2026, 20h50 de Brasília) — ler primeiro
O Alvaro passou o canal para o projeto "Refugio de Louvor Quiz". Nada foi enviado nem programado no YouTube; nenhuma tarefa agendada foi criada.
**Pronto e conferido:** 7 roteiros (respostas conferidas no texto da Bíblia); gerador do vídeo (folha, caneta, contagem, nota à mão), testado sem voz com imagens provisórias nos quizzes 1 e 5 (52 s e 41 s). A voz ainda não foi ouvida.
**Falta, nesta ordem:**
1. Gravuras. `roteiros/01-dore.json` monta o catálogo das gravuras de Doré em `gravuras/_folhas/01-dore*.jpg` e `01-dore.txt` (roda no Actions; o Commons não abre no contêiner). Escolher uma para cada nome abaixo e criar um roteiro `02-baixar.json`: `{"modelo":"quiz-biblia","status":"candidatos","baixar":{"eva":"File:....jpg", ...}}`. Saem em `gravuras/<nome>.jpg`, com a licença em FONTES.txt.
   Nomes: abraao, adultera, babel, balaao, batismo, cana, cruz, daniel, davi, davi-salmos, debora, diluvio, elias, entrada, ester, eva, jaco, joao, joao-batista, jonas, jose, josue-sol, judas, luz, magos, mar-vermelho, matusalem, moises, multidao, paulo, pedro-nega, peixes, pomba, pragas, raabe, ressurreicao, rute, sansao-dalila, sansao-leao, sodoma, ursas.
   **Atualização 20h55:** o catálogo rodou e traz só o Antigo Testamento e apócrifos. `02-baixar.json` já tem 26 escolhas, feitas quase todas pelo título: conferir nas folhas e trocar "status" para "candidatos" para baixar. Ainda sem gravura: adultera, batismo, cana, cruz, davi-salmos, debora, joao, joao-batista, judas, magos, matusalem, paulo, pedro-nega, peixes, ressurreicao. As do Novo Testamento estão fora desse catálogo (buscar por termo com "gravuras", poucas por vez). `joao` e `matusalem` podem reaproveitar outra (trocar o "img" no roteiro).
2. Teste sem voz com as gravuras (QUIZ_TESTE=1), ajustando "foco" e "zoom" por pergunta.
3. Trocar "status" dos 7 roteiros de "aguardando-gravuras" para "novo" e dar push: o Actions renderiza com voz. Conferir duração, imagem e pronúncia.
4. Enviar por yt-upload, um por vez, um por dia às 19:00. As datas dos nomes são previsão: se atrasar, começar pelo nº 1 no próximo dia livre, na mesma ordem. Reaplicar a capa por yt-ajuste uns 5 min depois.
5. Medir cada vídeo na mesma idade (48 a 72 h e 7 dias): engaged_views ÷ views, % assistida, inscritos por mil views, comentários. Lote seguinte antes de acabar este.
**Aprendido no Commons:** só aceita larguras padrão (250, 330, 960, 1280) e limita pedidos; esperar o "retry-after".
**Descrição do canal:** ainda fala de louvores. A autorização atual do canal (leitura, envio, analytics) não permite trocá-la; o envio de capa ainda não foi testado. A função yt-canal (Supabase) consulta isso e só atende este canal.

### Produção
Roteiro em roteiros/AAAA-MM-DD-slug.json ("modelo": "quiz-biblia", "status": "novo"); gerador estudio/quiz_biblia.py; push em main dispara o workflow Estudio; vídeo em saida/. Enviar por yt-upload (COMO_FUNCIONA.md, 3A), um por vez, made_for_kids false, categoria 27. Gravuras em gravuras/ (fontes em FONTES.txt). Teste visual sem voz: QUIZ_TESTE=1.

### Quizzes (nunca repetir pergunta)
| Nº | Sai em | Tema | Formato | Link |
|---|---|---|---|---|
| 1 | 27/12/2026 (previsto) | pegadinhas | verdade ou mentira | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 2 | 28/12/2026 (previsto) | jesus | múltipla escolha | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 3 | 29/12/2026 (previsto) | animais | múltipla escolha | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 4 | 30/12/2026 (previsto) | complete | complete | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 5 | 31/12/2026 (previsto) | imagem | pela imagem | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 6 | 01/01/2027 (previsto) | numeros | múltipla escolha | roteiro pronto, vídeo NÃO renderizado nem enviado |
| 7 | 02/01/2027 (previsto) | mulheres | múltipla escolha | roteiro pronto, vídeo NÃO renderizado nem enviado |


> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## BOTÃO DE INSCRIÇÃO PADRÃO (pedido do dono, 27/12/2026) — vale acima de tudo sobre o visual do pedido
Todo vídeo NOVO do YouTube mostra o botão nas cores do YouTube: vermelho com letra branca, clique, INSCRITO e sininho. Os já programados ficam como estão. Conferir nos quadros finais antes de enviar.
- Automático no final de todo quiz (render_short.py e botao_inscricao.py, já copiados para o ramo claude/project-thread-xgpqqe).

YouTube @refugiodelouvormusic · ID UCN-AJM1BwbSZKjK5TpFeW4A · Windsor (connector youtube) conta 202829.

## AJUSTES DA SEMANA (16/12)
Quem produzir para este canal segue esta seção acima das próprias instruções. Poucos dados próprios (9 views gospel): as regras vêm dos 4 concorrentes do painel (100 vídeos) e devem ser reavaliadas toda semana.

1. **Formato principal: coletânea/oração longa, não avulsa solta.** No concorrente O Rei, vídeos de menos de 10 min têm mediana de 242 views; no Gospel Bênção Divina, coletâneas de 50–150 min têm mediana de 29.788 (e as 2 de mais de 3 h, média de 150 mil).
   - Já dá para fazer: "momento de oração" de ~15 min com as 5 músicas prontas (185+194+195+156+199 s = 15min29s), com capítulos.
   - Meta seguinte: 50–90 min (~16 a 29 músicas próprias diferentes). Não encher com a mesma faixa repetida (risco de "conteúdo repetitivo" na monetização).
2. **1 a 2 Shorts de refrão por música lançada** (30–60 s, vertical, letra grande, refrão no 1º segundo, "Vídeo relacionado" = música completa). Os Shorts do O Rei têm mediana de 30.611 views; no Gospel Mais Tocadas, só 59: é teste, não garantia.
3. **Título:** frase do refrão + 🙏 + "Louvor para <necessidade da pessoa>" + "| Gospel 2026". Até 100 caracteres, sem repetir o nome do canal. Modelo: "Entra na Minha Casa, Jesus 🙏 | Louvor Para Clamar a Presença de Deus no Lar" (73.016 views, 21 min).
   - Coletânea: "Louvores de Adoração 2026 | <nº real> Louvores para Orar e Encher a Casa da Presença de Deus".
   - PROIBIDO: "Top 100", "mais tocadas", nome de cantor, ou número de músicas que o vídeo não tem. É falso para músicas próprias.
4. **Temas, nesta ordem:** casa/família/lar (mediana 621 views/dia, 7 vídeos, contra 316 no geral), gratidão (169.518 views, 1 vídeo), Espírito Santo/adoração, deserto/fé. "Paz" sozinha no título rendeu pouco (45/dia, 4 vídeos): use "acalmar o coração" ou "descansar em Deus". Nada de "inverno": aqui é verão.
5. **Descrição e envio:** 1ª linha com a necessidade + "louvor"/"música gospel"; link "Ouça também" para outro vídeo do canal; versículo conferido; letra completa; capítulos nas coletâneas; 12 a 15 tags; categoria Música; "não é conteúdo para crianças"; sempre "Música original do Refúgio de Louvor, criada com auxílio de inteligência artificial".
   - Miniatura: 3 a 5 palavras grandes (a frase do refrão), 1 imagem forte, sem rosto de cantor real.
   - Playlists a criar: "Louvores para Orar e Descansar" e "Louvores de Fé no Deserto".

Regras do dono: músicas em português, sempre cantadas (não só instrumentais), próprias. Em 10/12 ele decidiu postar só o que já está criado e observar antes de produzir mais.

## Músicas
| Música | ID | Duração | Situação em 16/12 |
|---|---|---|---|
| Refúgio (Tu És Meu Refúgio) | dWfjokr3SrU | 199 s | público desde 10/12 |
| Mesmo no Deserto | 2K_GMpc8gIs | 185 s | público desde 12/12 19:00 |
| Fala Comigo, Senhor | OMzyuC1IV2Q | 195 s | privado (programação não confirmada) |
| Paz Que Excede | BSdnE20xnRM | 194 s | privado (programação não confirmada) |
| Ele Não Desistiu de Mim | 4HKMKZKv0r0 | 156 s | privado (programação não confirmada) |

Os 7 vídeos de rock (Iron & Whiskey, marca antiga) estão privados: não contar como resultado do gospel.

## Produção
Nenhuma tarefa agendada de produção existe para este canal. A antiga "Iron & Whiskey - música nova" está desligada.

## Histórico de ajustes
- 16/12: primeira fórmula (longos + Shorts de refrão; título = refrão + necessidade). Resultado: a medir em 22/12.
