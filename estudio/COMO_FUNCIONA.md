# Estúdio na nuvem — como produzir e postar sem o computador do Alvaro

Tudo roda na nuvem: o roteiro é escrito pela tarefa agendada, o vídeo é gerado pelo GitHub Actions
(workflow `estudio.yml`) e a postagem é feita pelo conector do vidIQ. Nada depende do PC.

## 1. Repositório
- `add_repo` alvarocechetto-maker/robo-ofertas com access "push"; `git clone --depth 1 https://github.com/alvarocechetto-maker/robo-ofertas /home/claude/robo-ofertas`.
- Push: `git -c user.name=robo-ofertas -c user.email=robo@users.noreply.github.com commit ...` e `git -c push.negotiate=true push origin HEAD:main`
  (se recusar: `git fetch --depth=20 origin main && git rebase origin/main` e push de novo).
- GitHub só pela REST API (`gh api repos/alvarocechetto-maker/robo-ofertas/...`); GraphQL não funciona.
- Estado de cada canal: `estudio/<canal>/ESTADO.md` (temas feitos, contadores, links). Leia antes, atualize no fim e dê push.

## 2. Roteiro → vídeo
- Crie `estudio/<canal>/roteiros/AAAA-MM-DD-slug.json` no formato descrito no topo de `estudio/render_short.py`
  (gancho, frases com rotulo/legenda/cta, cores, cta, clipes, voz, status "novo"). Números por extenso na fala.
- Clipes: `pexels:ID` (ID de VÍDEO do Pexels; baixa por https://www.pexels.com/download/video/ID/) ou
  `busca:<termo em inglês>` (busca no Mixkit, licença livre). Para achar IDs do Pexels use WebSearch
  (ex.: "pexels video man walking forest back view vertical") e pegue o número do fim do link /video/...-ID/.
  Prefira 1 `busca:` + 3 a 4 `pexels:`; nunca repita o que está em `estudio/<canal>/clipes_usados.txt`.
- Voz: `edge:pt-BR-AntonioNeural` (grátis, sem limite). Se houver narração pronta (ex.: ElevenLabs com saldo), passe a URL do mp3.
- O push dispara o workflow "Estudio". Acompanhe:
  `gh api "repos/alvarocechetto-maker/robo-ofertas/actions/workflows/estudio.yml/runs?per_page=1" --jq '.workflow_runs[0]|.id,.status,.conclusion'`
  (~4 a 6 min). Se falhar, leia o log do job (`/actions/runs/ID/jobs` → `/actions/jobs/JOB/logs`), corrija e rode de novo.
- Saída (depois de `git pull`): `estudio/<canal>/saida/<slug>.mp4` (YouTube), `<slug>_tiktok.mp4`, `<slug>_capa.jpg`, `<slug>.json`.
  Confira: ffprobe (1080x1920, com áudio, duração) e extraia 6 quadros com ffmpeg para olhar (texto legível, cenas coerentes,
  nada impróprio, pessoas anônimas). Se algo estiver errado, ajuste o roteiro, volte status para "novo" e push.
- URL pública do arquivo: `https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/main/estudio/<canal>/saida/<arquivo>`

## 3. Postar
### 3A. Nosso app PRIMEIRO (pedido do dono em 16/12/2026), grátis
Vale para os canais com `can_upload = true` em public.yt_channels (Supabase, project_id pprdajddyxsvywgfayjj). Só use 3B se o canal estiver com false ou se o envio terminar em "erro".
1. Conferir: `select title, can_upload from yt_channels where channel_id = '<ID>'`.
2. Enviar com execute_sql (é um select que chama a função yt-upload; nunca mostre a sync_key):
```sql
select net.http_post(
  url := 'https://pprdajddyxsvywgfayjj.supabase.co/functions/v1/yt-upload',
  headers := jsonb_build_object('Content-Type','application/json','x-sync-key',(select value from public.yt_config where key='sync_key')),
  body := jsonb_build_object(
    'slug','<canal>/AAAA-MM-DD-slug', 'channel_id','<ID>', 'title',$t$...$t$, 'description',$t$...$t$,
    'tags',jsonb_build_array('...'), 'category_id','22', 'made_for_kids',false,
    'publish_at','AAAA-MM-DDTHH:MM:00-03:00',
    'video_url','https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/main/estudio/<canal>/saida/<slug>.mp4',
    'thumbnail_url','https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/main/estudio/<canal>/saida/<slug>_capa.jpg'),
  timeout_milliseconds := 30000);
```
   Sem < > no título e na descrição. O mp4 precisa já estar no main. `made_for_kids` é obrigatório (true nos canais infantis).
3. Depois de ~1 min: `select status, video_id, error, publish_at from yt_uploads where slug = '...'`.
   - enviado: pronto; link https://youtube.com/shorts/<video_id>. Se `error` falar só da capa, o vídeo está certo.
   - enviando por mais de 5 min, ou incerto: o vídeo PODE ter subido. NÃO repita nem use o vidIQ; avise o dono.
   - erro: não subiu. Corrija e repita com o mesmo slug, ou use 3B. Se nem criou linha, veja o motivo em net._http_response.
   LIMITE DE DURAÇÃO (02/01/2027): canal sem telefone verificado (o sinal é o erro 403 da capa: Pipo, Quiz Geleia, Tonelada) só aceita vídeo de ATÉ 15 min. Acima disso o app diz "enviado", mas o YouTube descarta (yt-ajuste responde "nao encontrado"). Sempre conferir com yt-ajuste "consultar" depois de enviar vídeo longo.
4. Consultar agenda ou trocar capa de vídeo já enviado: mesma chamada para `functions/v1/yt-ajuste` com body
   `{"channel_id": "<ID>", "consultar": ["<video_id>"]}` (devolve privacidade e publishAt) ou
   `{"channel_id": "<ID>", "capas": [{"id": "<video_id>", "url": "<jpg público até 2 MB>"}]}`. Resposta em net._http_response.
   SEMPRE reaplique a capa assim ~5 min depois de cada envio de Short: a capa mandada no envio às vezes não pega e a grade do canal mostra um quadro qualquer (visto em 25/12/2026).
5. Dar permissão a um canal (só o dono): https://pprdajddyxsvywgfayjj.supabase.co/functions/v1/yt-oauth?publicar=1

### 3B. Reserva: vidIQ
- `vidiq_social_account_list` → platformAccountId do canal (YouTube PuraMente = UChvlTWPViq00c9KM21w0Y9w).
- `vidiq_video_upload` com url = URL pública do mp4 → uploadId. Capa: `vidiq_upload_image` com a URL do `_capa.jpg` (opcional).
- `vidiq_social_post_draft_create`: YOUTUBE com title, text (descrição), tags, categoryId 22, privacyStatus "public",
  publishAt no horário de pico (ISO com -03:00); media = [{type: video, id: uploadId}]. Não use os extras pagos (captions/remove_pauses).
- `vidiq_social_post_publish` com postId e revision. O dono (Alvaro) autorizou por escrito publicar estes canais sem perguntar.
- Se o vidIQ pedir verificação do YouTube ou reconexão, NÃO pare em silêncio: mande o link ao dono com SendUserMessage e
  PushNotification, deixe o vídeo pronto no repositório e registre no ESTADO.md para a próxima execução publicar.
- TikTok: só quando `vidiq_social_account_list` (ou o Windsor, conector tiktok_organic) mostrar a conta do canal com canPublish.
  Enquanto não houver, pule o TikTok e diga no resumo.
- Windsor (`youtube_upload_video`) é reserva: plano grátis = 1 envio por dia somando TODOS os canais (o Por Trás das Coisas usa).

## 4. Fim
- Atualize ESTADO.md (data, tema, título, duração, clipes, link/ID, horário) e dê push.
- Resumo curto ao dono com SendUserMessage (e PushNotification se algo travou).

## Vídeo do topo da página do canal (02/01/2027)
Função `canal-destaque` (código em supabase-functions/canal-destaque.ts), chamada como a yt-ajuste. {channel_id, acao:"ler"} consulta; {channel_id, acao:"trocar", video_id} troca; video_id "" tira. Só aparece se a guia "Início" do canal estiver ligada no Studio, e isso a função não liga. A leitura logo depois da troca ainda pode mostrar o vídeo antigo: conferir de novo 1 min depois.
