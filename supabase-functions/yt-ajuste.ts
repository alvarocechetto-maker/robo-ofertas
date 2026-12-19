import { createClient } from "npm:@supabase/supabase-js@2";

// Ajustes em vídeos já enviados: consultar agenda, trocar capa, tornar privado (cancela a programação) e tirar/colocar em playlist.
// Protegido por x-sync-key (igual ao yt-upload). Nada é apagado.
const CLIENT_ID = "318638359285-lej89rlmk1fn2ksqbp959k0vo527iu4d.apps.googleusercontent.com";
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const API = "https://www.googleapis.com/youtube/v3/";
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json" } });

async function token(refresh: string): Promise<string> {
  const r = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id: CLIENT_ID, client_secret: Deno.env.get("GOOGLE_CLIENT_SECRET")!, refresh_token: refresh, grant_type: "refresh_token" }),
  }).then((x) => x.json());
  if (!r.access_token) throw new Error("token: " + (r.error ?? "sem access_token"));
  return r.access_token;
}

Deno.serve(async (req) => {
  const { data: cfg } = await db.from("yt_config").select("value").eq("key", "sync_key").single();
  if (!cfg || req.headers.get("x-sync-key") !== cfg.value) return json({ error: "forbidden" }, 403);
  // deno-lint-ignore no-explicit-any
  const b: any = await req.json().catch(() => null);
  if (!b?.channel_id) return json({ error: "falta channel_id" }, 400);
  const { data: c } = await db.from("yt_channels").select("refresh_token,can_upload").eq("channel_id", b.channel_id).maybeSingle();
  if (!c?.can_upload) return json({ error: "canal sem permissao" }, 409);
  const at = await token(c.refresh_token);
  const H = { Authorization: "Bearer " + at, "Content-Type": "application/json" };
  const out: Record<string, unknown>[] = [];

  for (const id of (b.privado ?? []) as string[]) {
    const g = await fetch(API + "videos?part=status,snippet&id=" + id, { headers: H }).then((x) => x.json());
    const v = g.items?.[0];
    if (!v || v.snippet.channelId !== b.channel_id) { out.push({ id, privado: "nao encontrado no canal" }); continue; }
    const r = await fetch(API + "videos?part=status", {
      method: "PUT", headers: H,
      body: JSON.stringify({ id, status: { privacyStatus: "private", selfDeclaredMadeForKids: v.status.madeForKids ?? true } }),
    });
    const j = await r.json();
    out.push({ id, privado: r.ok ? j.status?.privacyStatus + (j.status?.publishAt ? " ainda programado " + j.status.publishAt : " sem programacao") : r.status + " " + JSON.stringify(j).slice(0, 200) });
  }

  // consultar: privacidade e data programada
  for (const id of (b.consultar ?? []) as string[]) {
    const g = await fetch(API + "videos?part=status,snippet&id=" + id, { headers: H }).then((x) => x.json());
    const v = g.items?.[0];
    out.push(v ? { id, titulo: v.snippet.title, privacidade: v.status.privacyStatus, publishAt: v.status.publishAt ?? null } : { id, consultar: "nao encontrado" });
  }

  // capas: [{id, url}] troca a thumbnail (JPEG/PNG ate 2 MB)
  for (const cp of (b.capas ?? []) as { id: string; url: string }[]) {
    const img = await fetch(cp.url);
    if (!img.ok) { out.push({ id: cp.id, capa: "imagem " + img.status }); continue; }
    const bytes = new Uint8Array(await img.arrayBuffer());
    const r = await fetch("https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=" + cp.id, {
      method: "POST", headers: { Authorization: "Bearer " + at, "Content-Type": img.headers.get("content-type")?.startsWith("image/png") ? "image/png" : "image/jpeg" }, body: bytes,
    });
    const j = await r.json().catch(() => ({}));
    out.push({ id: cp.id, capa: r.ok ? "ok" : r.status + " " + JSON.stringify(j).slice(0, 200) });
  }

  if (b.playlist_id) {
    const l = await fetch(API + "playlistItems?part=snippet&maxResults=50&playlistId=" + b.playlist_id, { headers: H }).then((x) => x.json());
    if (l.error) out.push({ playlist_ler: JSON.stringify(l.error).slice(0, 200) });
    const itens = (l.items ?? []) as { id: string; snippet: { resourceId: { videoId: string } } }[];
    for (const id of (b.playlist_remover ?? []) as string[]) {
      for (const it of itens.filter((i) => i.snippet.resourceId.videoId === id)) {
        const r = await fetch(API + "playlistItems?id=" + it.id, { method: "DELETE", headers: H });
        out.push({ id, playlist_remover: r.status });
      }
    }
    for (const id of (b.playlist_adicionar ?? []) as string[]) {
      if (itens.some((i) => i.snippet.resourceId.videoId === id)) { out.push({ id, playlist_adicionar: "ja estava" }); continue; }
      const r = await fetch(API + "playlistItems?part=snippet", {
        method: "POST", headers: H,
        body: JSON.stringify({ snippet: { playlistId: b.playlist_id, resourceId: { kind: "youtube#video", videoId: id } } }),
      });
      const j = await r.json();
      out.push({ id, playlist_adicionar: r.ok ? "ok" : r.status + " " + JSON.stringify(j).slice(0, 200) });
    }
  }
  // rodape: {ids: [...], texto: "..."} acrescenta o texto no fim da descricao (so videos do canal; nao repete).
  if (b.rodape?.texto) {
    const texto = String(b.rodape.texto).replace(/[<>]/g, "");
    for (const id of (b.rodape.ids ?? []) as string[]) {
      const g = await fetch(API + "videos?part=snippet&id=" + id, { headers: H }).then((x) => x.json());
      const v = g.items?.[0];
      if (!v || v.snippet.channelId !== b.channel_id) { out.push({ id, rodape: "nao encontrado no canal" }); continue; }
      const sn = v.snippet;
      if ((sn.description ?? "").includes(texto)) { out.push({ id, rodape: "ja tinha" }); continue; }
      const nova = ((sn.description ?? "").trimEnd() + "\n\n" + texto).slice(0, 5000);
      const r = await fetch(API + "videos?part=snippet", {
        method: "PUT", headers: H,
        body: JSON.stringify({ id, snippet: { title: sn.title, description: nova, categoryId: sn.categoryId, tags: sn.tags ?? [], defaultLanguage: sn.defaultLanguage } }),
      });
      const j = await r.json();
      out.push({ id, rodape: r.ok ? "ok" : r.status + " " + JSON.stringify(j).slice(0, 200) });
    }
  }
  return json({ ok: true, resultado: out });
});

