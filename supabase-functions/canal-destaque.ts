import { createClient } from "npm:@supabase/supabase-js@2";

// Video do topo da pagina do canal, mostrado a quem ainda nao e inscrito (unsubscribedTrailer). Protegido por x-sync-key (igual ao canal-banner).
// ler: {channel_id, acao:"ler"} devolve o video do topo atual. Nao altera nada.
// trocar: {channel_id, acao:"trocar", video_id} grava so esse campo; banner, nome, descricao e o resto ficam como estao. O video precisa ser do canal e publico.
// voltar: {channel_id, acao:"trocar", video_id:""} tira o video do topo.
const CLIENT_ID = "318638359285-lej89rlmk1fn2ksqbp959k0vo527iu4d.apps.googleusercontent.com";
const API = "https://www.googleapis.com/youtube/v3/";
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json" } });
// deno-lint-ignore no-explicit-any
const semTopo = (c: any) => { const { unsubscribedTrailer: _, ...r } = c ?? {}; return JSON.stringify(Object.entries(r).sort()); };

Deno.serve(async (req) => {
  const { data: cfg } = await db.from("yt_config").select("value").eq("key", "sync_key").single();
  if (!cfg || req.headers.get("x-sync-key") !== cfg.value) return json({ error: "forbidden" }, 403);
  if (req.method !== "POST") return json({ error: "use POST" }, 405);
  // deno-lint-ignore no-explicit-any
  const b: any = await req.json().catch(() => null);
  const id = b?.channel_id;
  if (!id) return json({ error: "falta channel_id" }, 400);
  const { data: c } = await db.from("yt_channels").select("refresh_token").eq("channel_id", id).maybeSingle();
  if (!c?.refresh_token) return json({ error: "canal nao conectado" }, 404);
  try {
    const t = await fetch("https://oauth2.googleapis.com/token", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ client_id: CLIENT_ID, client_secret: Deno.env.get("GOOGLE_CLIENT_SECRET")!, refresh_token: c.refresh_token, grant_type: "refresh_token" }),
    }).then((x) => x.json());
    if (!t.access_token) return json({ error: "token: " + (t.error ?? "sem access_token") }, 502);
    const H = { Authorization: "Bearer " + t.access_token, "Content-Type": "application/json; charset=UTF-8" };
    const gerencia = String(t.scope ?? "").split(" ").includes("https://www.googleapis.com/auth/youtube");
    const ler = async () => {
      const g = await fetch(API + "channels?part=snippet,brandingSettings&id=" + id, { headers: H }).then((x) => x.json());
      if (!g.items?.[0]) throw new Error("ler: " + (g.error?.message ?? "canal nao encontrado"));
      return g.items[0];
    };
    const it = await ler();
    const antes = it.brandingSettings;
    const topo = antes?.channel?.unsubscribedTrailer ?? null;
    if (b.acao === "ler") return json({ ok: true, titulo: it.snippet.title, gerencia, topo });
    if (b.acao === "trocar") {
      if (!gerencia) return json({ error: "falta a permissao de gerenciar" }, 409);
      if (typeof b.video_id !== "string") return json({ error: "falta video_id" }, 400);
      if (b.video_id) {
        const v = (await fetch(API + "videos?part=snippet,status&id=" + encodeURIComponent(b.video_id), { headers: H }).then((x) => x.json())).items?.[0];
        if (!v || v.snippet.channelId !== id) return json({ error: "o video nao e deste canal" }, 400);
        if (v.status.privacyStatus !== "public") return json({ error: "o video nao esta publico" }, 400);
      }
      const channel = { ...antes.channel, unsubscribedTrailer: b.video_id };
      const corpo: Record<string, unknown> = { channel };
      if (antes.image?.bannerExternalUrl) corpo.image = { bannerExternalUrl: antes.image.bannerExternalUrl };
      const r = await fetch(API + "channels?part=brandingSettings", { method: "PUT", headers: H, body: JSON.stringify({ id, brandingSettings: corpo }) });
      if (!r.ok) return json({ error: "trocar: " + r.status + " " + (await r.text()).slice(0, 300) }, 502);
      const dep = (await ler()).brandingSettings;
      return json({
        ok: true, titulo: it.snippet.title, topo_antes: topo, topo_depois: dep.channel?.unsubscribedTrailer ?? null,
        resto_igual: semTopo(dep.channel) === semTopo(antes.channel),
        banner_igual: (dep.image?.bannerExternalUrl ?? null) === (antes.image?.bannerExternalUrl ?? null),
      });
    }
    return json({ error: "acao desconhecida" }, 400);
  } catch (e) {
    return json({ error: String(e).slice(0, 300) }, 500);
  }
});
