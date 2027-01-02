# Refúgio de Louvor — ESTADO

## BOTÃO DE INSCRIÇÃO PADRÃO (pedido do dono, 27/12/2026)
Todo quiz NOVO termina com o botão nas cores do YouTube: vermelho com letra branca, clique, INSCRITO e sininho. Já é automático (estudio/botao_inscricao.py). Os quizzes 1 a 7 ficam como estão. Conferir nos quadros finais se o botão aparece inteiro e não cobre texto.

## ORDEM DO ADMINISTRADOR GERAL (27/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, REGRAS e PEDIDOS DO DONO e AJUSTES vencem)
(Cópia da ordem gravada no main, aprovada pelo Alvaro em 27/12/2026. O que já saiu e a tabela de quizzes valem pelo texto deste ramo; os pedidos e limites do Alvaro vencem esta ordem.)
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

### ONDE PAROU (01/01/2027) — ler primeiro
Quizzes 1 a 14 enviados e programados até 09/01 (tabela abaixo). Administração: projeto "Refugio de Louvor Quiz". Trabalho no ramo `claude/project-thread-xgpqqe`; não produzir quiz deste canal pelo main.
**Rodada semanal automática:** sextas, 15h43 (números + 7 quizzes seguintes).
**Próximo:** lote 3 (nº 15 em diante, a partir de 10/01/2027), na rodada de 08/01. Números e decisões no ADMIN.md.
**Pedido de inscrição (REGRA DO DONO, 01/01/2027, REGRAS_GERAIS no main):** a fala começa por "Se inscreve agora: amanhã tem ...", sem pedir comentário junto; descrição com "🔔 Inscreva-se agora: ...". "Amanhã" só com vídeo programado; no último do lote, "no próximo vídeo". Primeiro com o pedido novo: nº 8.
**Não dá para trocar** a descrição do canal (falta permissão). Capa própria: a função aceitou no envio.

### QUIZÃO LONGO (02/01/2027, pedido do dono: "Faça todas as recomendações")
- "82 perguntas da Bíblia" https://youtu.be/oEAQ2qBHLPk, PROGRAMADO para DOM 10/01/2027 15:00 (16:9, 14min34, 4 rodadas, voz digital conferida pela transcrição). Junta as perguntas dos quizzes 1 a 14; não cria pergunta nova. Não muda o Short das 19h desse dia.
- Como foi feito: modelo "quiz-biblia-longo" (estudio/quiz_biblia_longo.py), roteiro roteiros/2027-01-10-quizao-82.json.
- Depois que os Shorts tiverem ido ao ar: pôr o quizão como vídeo relacionado nos quizzes 1 a 14.
- Ler em 24/01 (14 dias): horas assistidas e % assistida. Repetir (nova leva de 80, só com perguntas dos lotes 3 em diante) se der 4 min ou mais por view OU se as horas dele passarem da soma dos 14 Shorts. Senão, só Shorts.

### Produção
1. Roteiro em roteiros/AAAA-MM-DD-slug.json ("modelo": "quiz-biblia", "status": "novo"), mesmos campos dos existentes. Cada resposta conferida no texto bíblico. "fim.mao" = ["comente: ___ de 6", "amanhã: tema"].
2. Push no ramo dispara o workflow refugio.yml (~4 min): renderiza, transcreve a voz (saida/<slug>.txt) e salva no mesmo ramo.
3. Conferir quadros, transcrição e duração (40 a 54 s).
4. Enviar com yt-upload (COMO_FUNCIONA.md, 3A) usando a URL do raw com o SHA do commit; categoria 27, made_for_kids false. Antes, ver em yt_uploads o que já foi. Reaplicar a capa com yt-ajuste depois.
**Gravuras** prontas em gravuras/ (fontes em FONTES.txt; conferir texto: Almeida em JSON no GitHub, thiagobodruk/bible; catálogo do Antigo Testamento em _folhas/01-dore*, nomes do Novo em _folhas/05-busca-categorias.txt). Baixar mais: roteiro com "status": "candidatos" e "baixar". Não usar diluvio nem davi (nudez, cabeça cortada). Ajuste de corte: "foco" [x, y] por pergunta.

### Quizzes (nunca repetir pergunta)
| Nº | Sai em (19h) | Tema | Formato | Vídeo |
|---|---|---|---|---|
| 1 | 27/12/2026 | pegadinhas | verdade ou mentira | aLNrNy3Q2aQ |
| 2 | 28/12/2026 | jesus | múltipla escolha | _RMT_bpKJOc |
| 3 | 29/12/2026 | animais | múltipla escolha | yXkFSjGGTH0 |
| 4 | 30/12/2026 | complete | complete | Y2ItWDqwdKw |
| 5 | 31/12/2026 | imagem | pela imagem | QeTzmcomhkQ |
| 6 | 01/01/2027 | numeros | múltipla escolha | aHrMsJzGzx8 |
| 7 | 02/01/2027 | mulheres | múltipla escolha | VPn0WdUCLjM |
| 8 | 03/01/2027 | está na Bíblia ou não | verdade ou mentira | TxjUjF4wrzU |
| 9 | 04/01/2027 | versículos 2 | complete | Oqj-a7WbXvU |
| 10 | 05/01/2027 | Jesus, pegadinhas | verdade ou mentira | LqYpsIFZYy8 |
| 11 | 06/01/2027 | reis da Bíblia | múltipla escolha | ljjVmGZx9og |
| 12 | 07/01/2027 | Antigo Testamento, pegadinhas | verdade ou mentira | qML-6nyz1Jg |
| 13 | 08/01/2027 | falas de Jesus | complete | 7jv_msElU28 |
| 14 | 09/01/2027 | cenas 2 | pela imagem | ehraHgRUw04 |


> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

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
