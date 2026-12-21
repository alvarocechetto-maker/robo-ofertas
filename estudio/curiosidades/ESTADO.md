# Curiosidades Curiosas — Estado do canal

> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## ORDEM DO ADMINISTRADOR GERAL (18/12) — foco em inscritos; vale junto com AJUSTES DA SEMANA (em conflito, AJUSTES vence)
1. MANTER fato visual e absurdo de animal ou natureza com título "Esse..." / "Um...": os 4 que mais converteram nos últimos 28 dias foram "cocô de 700 mil anos" (21,7 inscritos por 1.000 views engajadas), "raio 5x mais quente que o Sol" (19,8), "homem vê a cara da gata" (13,9) e "cocô em formato de cubo" (13,0). Média do canal: 9,2. E SE ficou entre 3,6 e 5,5; "guerra mais curta" 0.
2. CHAMADA FINAL: SUBSTITUÍDO em 20/12/2026 pela REGRA DO DONO item 5 (pedir inscrição em todo Short). Antes: alternava escolha de dois lados e pedido de inscrição.
   Motivo: compartilhamentos estão perto de zero (0 em 6 dos 8 melhores Shorts), enquanto inscritos já vêm a 9,2 por 1.000 views; o pedido direto com motivo deve converter mais.
3. Avaliar em 04/01/2027: inscritos por 1.000 views engajadas dos Shorts com pedido de inscrição (desde 30/12) x os anteriores com chamada de compartilhar/escolha.
4. FREQUÊNCIA (dono em 20/12/2026: "vamos vendo como fica; se achar melhor espaçar as postagens, tudo bem também"). Na avaliação de 04/01/2027, decidir também a frequência: se as views engajadas por Short estiverem caindo, a fila de temas fraca ou os temas sendo trocados por falta de fonte/clipe, passar para dias alternados. Frequência atual: DIÁRIA. Para mudar, trocar a linha abaixo e avisar o dono.
   FREQUÊNCIA: diária

YouTube @curiosidadescuriosas-c4s (UCISIbbRQTysDAbdIvEkr_4g) · TikTok @fatosqueninguemtecontouu (qua e sáb 19:00, a partir de 24/12) · série "E SE..." com o Zé Palito.
O histórico de roteiros e os scripts de produção ainda estão no computador do dono (curiosidades_pipeline.tgz → cc/ESTADO.md e scripts.json). Confira lá antes de usar uma pauta, para não repetir tema.

## TESTE EM ANDAMENTO: SÓ CURIOSIDADES (16/12 a 22/12) — decisão do dono em 16/12
- Por 7 dias o canal publica só o Short de curiosidade das 18h, um por dia. Nenhum "E SE..." nem outro formato (ilusão de ótica, jogo) até o dono decidir.
- Motivo: de 10 a 12/12 os Shorts fizeram 1.463, 1.480 e 970 views; de 13 a 15/12, com o E SE no ar, 319, 348 e 167 (o último com menos de 1 dia). É hipótese, não prova.
- Troca feita no YouTube em 16/12 à tarde: "Saara verde" (QRIlDNcDpqM) passou de 29/12 para 16/12 18:00; "E se você caísse num buraco negro?" (q-f_24Z6JHw) passou de 16/12 para 29/12 18:00. ATUALIZAÇÃO 16/12 à noite, aprovada pelo dono: "E se você ficasse preso no elevador?" (g02edaNVcD8) sai em 23/12 18:00, primeiro dia depois do teste; "Esse buraco está pegando fogo desde 1971" (ueznlCSDaPE) passou de 23/12 para 29/12 18:00; o buraco negro foi para 05/01 18:00.
- A tarefa "Comparar voz CapCut x voz antiga" continua marcada para 19/12, mas o buraco negro só sai em 05/01/2027: sem esse vídeo no ar, não há o que comparar. Não concluir nada em 19/12. Adiar para depois de 05/01 depende da aprovação do dono.
- Avaliar em 23/12 ANTES das 18:00 (nesse horário entra o E SE do elevador): média de views dos Shorts de 16 a 22/12 na mesma idade x 10 a 12/12 e x 13 a 15/12.

## REGRAS DO DONO (16/12) — valem acima de tudo neste arquivo
1. Duração: 20 a 32 segundos (conferir com ffprobe; passou de 32, encurtar e renderizar de novo).
2. Gancho absurdo e concreto no primeiro quadro.
3. Nenhum nome, lugar ou data entre os segundos 3 e 10. Segundo gancho ESCRITO NA TELA nesse trecho (campo "legenda" na 2ª frase do roteiro).
4. TEMAS AMPLOS (dono em 20/12/2026: "não precisa restringir tanto os assuntos; pesquise outras coisas absurdas e desconhecidas"): qualquer fato real, absurdo e pouco conhecido — animais, plantas, corpo humano, natureza, lugares, objetos, comida, ciência, tecnologia, história curiosa. Animal continua valendo, mas não é obrigatório. Estudo de 2025 ou 2026 quando houver; fora isso, fonte confiável (revista científica, universidade, museu, órgão oficial). Fonte na descrição (instituição, revista/site, ano e link do DOI ou da página).
5. FINAL = PEDIR INSCRIÇÃO, em todo Short (dono em 20/12/2026: "vamos começar a pedir inscrição no canal"). Última frase com o motivo, variando as palavras, ex.: "Todo dia às 18h tem um fato desses. Se inscreve." (cta "SE INSCREVE", com o botão animado do item 10b). Não pedir mais para compartilhar.
6. Nunca repetir um fato já publicado (listas abaixo).
7. Meta: 55% continuaram assistindo.
8. Tema "como é feito" ou "por que acontece": explicar em causa e efeito, uma ideia por frase, sem pular o porquê. Escrever as etapas numeradas na tela (1, 2, 3) e nomear o que aparece com setas. O dono reprovou a 1ª versão do champanhe por não explicar (16/12). Modelo a seguir: 2026-12-31-champanhe-explicado.json; animação em extras/champ3.cjs, sincronizada pelos campos "tempos" e "palavras" do JSON em saida/.

9. GANCHO FORTE, sempre (pedido do dono em 17/12). Vale para o 1º quadro do vídeo, a capa e a 1ª frase falada, que devem dizer a MESMA coisa. Antes de programar, conferir:
   a) 3 a 5 palavras, enormes, legíveis no celular. Modelo: "ELE COME VÔMITO".
   b) A parte mais absurda vem PRIMEIRO. Proibido abrir com data, lugar, contexto ou "Você sabia".
   c) Verbo forte e concreto (come, arranca, explode, persegue). Evitar "pode ser", "muda", "enche", "já foi".
   d) A imagem do 1º quadro mostra o absurdo acontecendo, não só o animal parado.
   e) Verdadeiro: o gancho não promete mais do que a fonte diz.
   f) CAPA QUE CHOCA (dono em 18/12: "ficou mais do que provado que thumbnails que chocam viram ótimos ganchos"). A capa e o 1º quadro usam o momento mais chocante do vídeo (o absurdo acontecendo, close no animal) com as 3 a 5 palavras enormes. Chocar pela estranheza, não por sangue ou imagem imprópria, e sem prometer o que o vídeo não mostra. No roteiro, preencher o campo "capa" (3 a 5 palavras; a palavra-chave entre colchetes sai em faixa amarela, ex.: ["ELA VESTE", "[CADÁVERES]"]) e, se preciso, "capa_t" (segundo do quadro mais forte): o render gera a capa com o quadro limpo, sem legenda. Exemplo do dono (18/12): a lagarta "que se veste com pedaços de cadáveres" — esse é o tom do gancho.
   Se falhar em um item, refazer antes de programar.
10. FINAL DO VÍDEO (dono em 18/12). a) A fala NUNCA diz "fatos que ninguém te contou" (é o nome do perfil do TikTok, não deste canal); se citar o canal, dizer "Curiosidades Curiosas". Como o mesmo áudio vai para o YouTube e o TikTok, o mais seguro é a fala final não citar nome de canal. b) Todo roteiro leva o botão de inscrição animado no final: no campo "cta", "botao": {"youtube": "INSCREVER-SE", "tiktok": "SEGUIR"} (aparece, leva um toque e vira "INSCRITO"/"SEGUINDO"). Conferir nos quadros finais antes de programar.

### Fila de temas
| Tema | Situação | Fonte |
|---|---|---|
| Formigas que amputam a perna das amigas | FEITO: programado para 02/01/2027 às 18:00 (qpKBRZye-gg) | Proc. R. Soc. B 2025, doi 10.1098/rspb.2025.1688 |
| Orcas que explodem o peixe-lua | a fazer. ATENÇÃO: o peixe já estava morto antes do choque; não dizer que explode vivo | Front. Ethology 2026, https://www.frontiersin.org/journals/ethology/articles/10.3389/fetho.2026.1835536/full |
| Cobra que foge rolando | a fazer. Descrita em 2023; usar a pesquisa nova citada pela Smithsonian | https://www.smithsonianmag.com/smart-news/these-snakes-can-cartwheel-away-from-danger-scientists-just-uncovered-how-the-slithering-creatures-perform-their-acrobatic-rolls-180989720/ |
| Peixe de 130 anos (blue sucker) | a fazer | https://www.eurekalert.org/news-releases/1152855 |

### Se o vídeo não aparecer em saida/
Se o workflow Estudio falhar só no passo "Salvar" (outro robô gravou no mesmo segundo), rode de novo: `gh api -X POST repos/alvarocechetto-maker/robo-ofertas/actions/runs/<ID>/rerun-failed-jobs`. Confira sempre se o status do roteiro virou "renderizado" antes de publicar.

### Shorts feitos na nuvem
| Data | Tema | Título | Duração | Fonte | Link YouTube | TikTok |
|---|---|---|---|---|---|---|
| 24/12 18:00 (programado) | Natal: olho da rena | O olho da rena muda de cor no Natal | 30 s | https://pubmed.ncbi.nlm.nih.gov/24174115/ | https://youtube.com/shorts/oIvYklf24WA (nosso app) | não. Usar em sáb 26/12 |
| 30/12 18:00 (programado) | Ano-Novo: fogos e pássaros | Na virada do ano, o céu enche de pássaros | 32 s | doi 10.1002/fee.2694 | https://youtube.com/shorts/KDNSBfdDv20 (nosso app) | não. Usar SÓ em qua 30/12 |
| 31/12 18:00 (programado) | Champanhe: máscara de ferro (como é feito) | Pra fazer champanhe, usavam máscara de ferro | 32 s | https://daily.jstor.org/terroir-terror-the-1911-champagne-riots | https://youtube.com/shorts/pxJV1tTdtiw (nosso app) | NÃO USAR (bebida alcoólica) |
| 01/01/2027 18:00 (programado) | Onda de melaço (era 24/12; NESSE DIA NÃO PRODUZIR OUTRO SHORT) | Uma onda gigante de melaço destruiu parte de uma cidade | - | - | https://youtube.com/shorts/vnFqwlTTGaE | NÃO USAR (sem arquivo na nuvem) |
| 02/01/2027 18:00 (programado; NESSE DIA NÃO PRODUZIR OUTRO SHORT) | Formigas que amputam | Essa formiga arranca a perna da amiga | 29 s | doi 10.1098/rspb.2025.1688 | https://youtube.com/shorts/qpKBRZye-gg (nosso app) | não |

Ordem no TikTok (vale acima de "o mais recente"): sáb 26/12 = olho da rena (Natal); qua 30/12 = pássaros na virada (Ano-Novo); depois, formigas.
Vídeo WLoSW3PFrOA (champanhe versão 1) foi substituído e está PRIVADO: não publicar nem reprogramar. Para tirar um vídeo da agenda, o Windsor não basta (mantém a data): mudar para Privado no YouTube Studio e conferir.

### E SE já programados (ocupam a vaga do dia no YouTube; NÃO usar na tarefa do TikTok)
| Data | Tema | Link |
|---|---|---|
| 23/12/2026 18:00 | Preso no elevador (perigo do dia a dia; abertura com rosto; chamada "Comenta PORTA") | https://youtube.com/shorts/g02edaNVcD8 |
| **05/01/2027 18:00** | Buraco negro. NESSE DIA NÃO PRODUZIR OUTRO SHORT | https://youtube.com/shorts/q-f_24Z6JHw |

Comparar o do elevador com os eps. 1 e 2 (53% continuaram assistindo, ~39% e ~37% assistido), na mesma idade.

### Fatos já publicados ou já programados (nunca repetir)
Altura de manhã x noite; dia de Vênus maior que o ano; Cleópatra e as pirâmides; cócegas em si mesmo; lago que vira animais em estátua; ilha que nasceu no mar; anéis de Saturno; polvo com 3 corações; raio mais quente que o Sol; guerra mais curta; cocô em cubo (vombate); planeta onde chove vidro; homem que vê a gata no rosto das pessoas; cocô de 700 mil anos; pedras que andam; água-viva imortal; pedra de gelo de 1 kg; mamutes e pirâmides; dança de 1518; buraco em chamas desde 1971; tubarão de 400 anos; onda de melaço; lugar com raios quase toda noite; Torre Eiffel; cheiro do espaço; Saara verde; formigas que amputam a perna das companheiras; olho da rena que muda de cor no inverno; pássaros que fogem dos fogos de Ano-Novo; champanhe e a máscara de ferro.
E SE: cavar até o outro lado da Terra; Terra parar de girar; perdido na Amazônia; buraco negro; preso no elevador.
Só no TikTok: ilusão de ótica do gato (programada no Metricool para 16/12 19:00, a pedido do dono; arquivo saida/2026-12-16-ilusao-gato_tiktok.mp4). NÃO postar no YouTube Curiosidades Curiosas durante o teste.
TikTok: pode haver fatos só lá; conferir o perfil @fatosqueninguemtecontouu se possível.

## AJUSTES DA SEMANA (16/12) — as tarefas de produção seguem esta seção ACIMA das próprias instruções
1. SEGUNDO GANCHO NO SEGUNDO 5. Até o segundo 5 já tem que aparecer a primeira prova ou imagem forte (não explicação, nome científico ou contexto), e entre 8 e 10 s um novo "mas" (fato maior que o primeiro). Verificação: ler o roteiro com cronômetro.
   Dado: nos 8 Shorts de 21–31 s com curva (fora o do raio), o público cai de ~84% no segundo 5 para ~56% no segundo 10. É a maior queda. Melhores no segundo 10: "cavasse até o outro lado" 64% e "chove vidro" 63%; piores: "Terra parasse de girar" 45% e "cara da gata" 50%.
2. DURAÇÃO: seguir a regra do dono (20 a 32 s). Curto funciona.
   Dado: 6 Shorts de 56–57 s = média de ~126 views; 9 Shorts de 21–32 s (até 13/12) = ~838.
3. UM SHORT POR DIA: episódio do E SE ocupa a vaga do dia, não soma com o Short normal. Vale para novos agendamentos; não mexer nos já programados.
   Dado: Short das 18h sozinho no dia (10, 11 e 12/12): 1.463, 1.480 e 970 views. Com E SE no mesmo dia (13 e 14/12): 319 e 345. Só 2 casos, o de 14/12 ainda novo: é hipótese em teste.
4. TEMA: fato real que se entende numa imagem só (de qualquer assunto, ver REGRAS DO DONO item 4), com título "Esse..." / "Existe um lugar...". Evitar data, guerra e comparação numérica como gancho. Não repetir a mesma palavra-chave em menos de 7 dias (foram 2 de cocô em 3 dias: 1.463 → 319).
   Dado: fatos de 10–13/12 = 6,2 inscritos por 1.000 views; E SE = 2,6. "Guerra mais curta" 271 e "Vênus" 184 views. No concorrente Curiosidade Shorts, títulos com animal têm média de 4.307 views contra 2.511 do resto.
5. CHAMADA: SUBSTITUÍDO em 20/12/2026 — terminar pedindo inscrição (REGRAS DO DONO item 5). A pergunta de escolha pode ir na descrição, não na fala final.
   Dado: só 3 compartilhamentos em 7.243 views; 2 deles no "Terra parasse de girar", que traz essa pergunta de escolha na descrição. Amostra pequena: testar.

### Busca e título
- NÃO usar como pauta os termos de busca do painel: "pião fênix", "caloi arenita", "motoqueiro fantasma" etc. não têm relação com os vídeos (o YouTube mostra Shorts no meio de outras buscas). Busca = só 2% das views.
- Título: até ~60 caracteres antes das hashtags, com a coisa estranha logo no começo.

### Pautas novas (conferir os números na fonte antes de narrar e checar se já não foram feitas)
1. "Esse sapo congela no inverno e volta à vida" — rã-da-floresta. Fonte: https://www.nps.gov/gaar/learn/nature/wood-frog-page-2.htm
2. "Esse camarão dispara uma bolha quase tão quente quanto o Sol" — camarão-pistola. Fonte: https://www.sciencenews.org/article/shrimps-spew-bubbles-hot-sun
3. "Esse peixe vira uma armadilha de gosma em menos de 1 segundo" — peixe-bruxa. Fonte: https://www.popsci.com/hagfish-slime-expands/
4. E SE: "E se a Lua sumisse hoje à noite?" Fonte: https://www.livescience.com/55477-what-if-the-moon-disappeared.html

## Histórico de ajustes
- 13/12 (nos prompts): 25–30 s + chamada para compartilhar. Duração funcionou (~126 → ~838 views). Compartilhamento: sem resultado mensurável ainda (0,4 por 1.000 views).
- 16/12: segundo gancho no segundo 5; um Short por dia; tema visual/animal; chamada de escolha; 4 pautas. Avaliar em 22/12.
