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

## 3. Postar (vidIQ)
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
