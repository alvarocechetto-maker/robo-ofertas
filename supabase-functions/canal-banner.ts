import { createClient } from "npm:@supabase/supabase-js@2";
import { encodeBase64 } from "jsr:@std/encoding/base64";

// Banner de qualquer canal conectado. Protegido por x-sync-key (igual ao yt-ajuste).
// ler: {channel_id, imagem?: true, largura?: 1280|2560} devolve o endereco do banner atual, se ha permissao de gerenciar e, se pedido, a imagem em base64. Nao altera nada.
// trocar: {channel_id, banner_url} grava so o banner (JPEG/PNG do nosso repositorio, ate 6 MB) e mantem todo o resto como esta.
const ORIGEM = "https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/";
const CLIENT_ID = "318638359285-lej89rlmk1fn2ksqbp959k0vo527iu4d.apps.googleusercontent.com";
const API = "https://www.googleapis.com/youtube/v3/channels";
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json" } });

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
    const auth = { Authorization: "Bearer " + t.access_token };
    const gerencia = String(t.scope ?? "").split(" ").includes("https://www.googleapis.com/auth/youtube");
    const ler = async () => {
      const g = await fetch(API + "?part=snippet,brandingSettings&id=" + id, { headers: auth }).then((x) => x.json());
      if (!g.items?.[0]) throw new Error("ler: " + (g.error?.message ?? "canal nao encontrado"));
      return g.items[0];
    };
    const it = await ler();
    const antes = it.brandingSettings;
    const atual = antes?.image?.bannerExternalUrl ?? null;
    if (b.acao === "ler") {
      let base64: string | null = null;
      if (b.imagem && atual) {
        const im = await fetch(atual + (Number(b.largura) === 2560 ? "=w2560" : "=w1280"));
        if (im.ok) base64 = encodeBase64(new Uint8Array(await im.arrayBuffer()));
      }
      return json({ ok: true, titulo: it.snippet.title, gerencia, banner: atual, base64 });
    }
    if (b.acao === "trocar") {
      if (!gerencia) return json({ error: "falta a permissao de gerenciar" }, 409);
      if (!String(b.banner_url ?? "").startsWith(ORIGEM)) return json({ error: "banner fora do nosso repositorio" }, 400);
      const img = await fetch(b.banner_url);
      if (!img.ok) return json({ error: "banner nao baixou: " + img.status }, 502);
      const bytes = new Uint8Array(await img.arrayBuffer());
      if (bytes.length < 1000 || bytes.length > 6291456) return json({ error: "tamanho invalido" }, 400);
      const tipo = String(b.banner_url).endsWith(".png") ? "image/png" : "image/jpeg";
      const up = await fetch("https://www.googleapis.com/upload/youtube/v3/channelBanners/insert?uploadType=media", { method: "POST", headers: { ...auth, "Content-Type": tipo }, body: bytes }).then((x) => x.json());
      if (!up.url) return json({ error: "banner: " + (up.error?.message ?? "recusado") }, 502);
      const r = await fetch(API + "?part=brandingSettings", { method: "PUT", headers: { ...auth, "Content-Type": "application/json; charset=UTF-8" }, body: JSON.stringify({ id, brandingSettings: { channel: antes.channel, image: { bannerExternalUrl: up.url } } }) });
      if (!r.ok) return json({ error: "aplicar: " + r.status + " " + (await r.text()).slice(0, 300) }, 502);
      const dep = (await ler()).brandingSettings;
      return json({ ok: true, banner_antes: atual, banner_depois: dep.image?.bannerExternalUrl ?? null, resto_igual: JSON.stringify(dep.channel) === JSON.stringify(antes.channel) });
    }
    return json({ error: "acao desconhecida" }, 400);
  } catch (e) {
    return json({ error: String(e).slice(0, 300) }, 500);
  }
});

