// Achados do Garimpo — responde comentários do Instagram (app próprio "Achados do Garimpo Robo", sem ManyChat).
// Instagram @achadosdogarimpopromo ligado à Página "Achados do Garimpo" (20/12/2026).
// Usa a Graph API do Facebook com o token da Página (não expira).
// Disparo: pg_cron a cada minuto (header x-cron-token) e webhook da Meta (instantâneo, quando ligado).
// Quem comenta GRUPO / PROMO / LINK / QUERO em qualquer post recebe o link do grupo no direct
// (private reply) e uma resposta pública curta.
import { createClient } from "npm:@supabase/supabase-js@2";

const G = "https://graph.facebook.com/v21.0";
const LINK = "https://ofertas.achadosdogarimpo.com.br/grupo/?fonte=comentario";
const PALAVRAS = /\b(grupo|promo|promos|promocao|link|quero|eu quero|manda|me manda|entrar)\b/i;
const DM = `Oi! 👋 Aqui está o link do nosso grupo grátis de ofertas no WhatsApp:\n\n${LINK}\n\nOfertas do dia das melhores lojas, só produtos bem avaliados. 🛒`;
const PUBLICAS = ["Te mandei o link no direct! 📩", "Link enviado no seu direct! 📩", "Já te mandei no direct! 📲", "Enviado no direct! Confere lá 📩"];
const CHAVES = ["cron_token", "ig_page_token", "ig_user_id", "ig_page_id", "ig_guardar_chave", "ig_webhook_verify", "ig_rodando"];

Deno.serve(async (req) => {
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: cfg } = await sb.from("achados_config").select("chave,valor").in("chave", CHAVES);
  const c: Record<string, string> = Object.fromEntries((cfg || []).map((r: any) => [r.chave, r.valor]));
  const url = new URL(req.url);
  const cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type" };
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });

  // 1) verificação do webhook da Meta
  if (req.method === "GET" && url.searchParams.get("hub.mode") === "subscribe") {
    if (c.ig_webhook_verify && url.searchParams.get("hub.verify_token") === c.ig_webhook_verify) {
      return new Response(url.searchParams.get("hub.challenge") || "", { status: 200 });
    }
    return new Response("proibido", { status: 403 });
  }

  // 2) guardar token (uso único, chave aleatória que se apaga após o uso)
  if (req.method === "POST" && url.searchParams.get("acao") === "guardar") {
    const b = await req.json().catch(() => ({}));
    if (!c.ig_guardar_chave || b.chave !== c.ig_guardar_chave) return new Response("proibido", { status: 403, headers: cors });
    await sb.from("achados_config").upsert([
      { chave: "ig_page_token", valor: String(b.page_token) },
      { chave: "ig_user_id", valor: String(b.ig_user_id) },
      { chave: "ig_page_id", valor: String(b.page_id) },
    ]);
    await sb.from("achados_config").delete().eq("chave", "ig_guardar_chave");
    return Response.json({ ok: true }, { headers: cors });
  }

  // 3) disparo: cron (com token) ou webhook da Meta (corpo com object=instagram)
  const doCron = req.headers.get("x-cron-token") === c.cron_token;
  let doWebhook = false;
  if (!doCron && req.method === "POST") {
    const b = await req.json().catch(() => ({}));
    doWebhook = b && (b.object === "instagram" || b.object === "page");
  }
  if (!doCron && !doWebhook) return new Response("proibido", { status: 403 });

  const token = c.ig_page_token, me = c.ig_user_id, page = c.ig_page_id;
  if (!token || !me || !page) return Response.json({ ok: false, erro: "sem ig_page_token/ig_user_id/ig_page_id" });

  // trava simples para o webhook e o cron não responderem o mesmo comentário ao mesmo tempo
  const agora = Date.now();
  if (c.ig_rodando && agora - Date.parse(c.ig_rodando) < 40_000) return Response.json({ ok: true, ocupado: true });
  await sb.from("achados_config").upsert({ chave: "ig_rodando", valor: new Date().toISOString() });

  try {
    const q = (path: string) => fetch(`${G}/${path}${path.includes("?") ? "&" : "?"}access_token=${token}`).then((r) => r.json());
    const post = (path: string, body: unknown) =>
      fetch(`${G}/${path}?access_token=${token}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) }).then((r) => r.json());

    const medias = await q(`${me}/media?fields=id,timestamp,comments_count&limit=50`);
    if (medias.error) return Response.json({ ok: false, erro: medias.error.message });
    const limite = Date.now() - 6.5 * 864e5; // private reply só vale até 7 dias depois do comentário
    let vistos = 0, respondidos = 0;
    for (const m of medias.data || []) {
      if (!m.comments_count) continue;
      const cm = await q(`${m.id}/comments?fields=id,text,username,timestamp&limit=50`);
      const lista = (cm.data || []).filter((x: any) => Date.parse(x.timestamp) > limite && x.username !== "achadosdogarimpopromo");
      if (!lista.length) continue;
      const ids = lista.map((x: any) => x.id);
      const { data: ja } = await sb.from("achados_ig_comentarios").select("comment_id").in("comment_id", ids);
      const feitos = new Set((ja || []).map((r: any) => r.comment_id));
      for (const x of lista) {
        if (feitos.has(x.id)) continue;
        vistos++;
        const texto = (x.text || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
        if (!PALAVRAS.test(texto)) {
          await sb.from("achados_ig_comentarios").insert({ comment_id: x.id, media_id: m.id, username: x.username, texto: x.text, acao: "ignorado" });
          continue;
        }
        // registra antes de responder (evita resposta dupla)
        const { error: dup } = await sb.from("achados_ig_comentarios").insert({ comment_id: x.id, media_id: m.id, username: x.username, texto: x.text, acao: "processando" });
        if (dup) continue;
        let acao = "respondido", detalhe = "";
        const dm = await post(`${page}/messages`, { recipient: { comment_id: x.id }, message: { text: DM } });
        if (dm.error) { acao = "erro"; detalhe = "dm: " + dm.error.message; }
        const pub = PUBLICAS[Math.floor(Math.random() * PUBLICAS.length)];
        const rp = await post(`${x.id}/replies`, { message: dm.error ? "O link do grupo está no nosso perfil 👆" : pub });
        if (rp.error) detalhe += " | resp: " + rp.error.message;
        await sb.from("achados_ig_comentarios").update({ acao, detalhe: detalhe || null }).eq("comment_id", x.id);
        if (acao === "respondido") respondidos++;
      }
    }
    return Response.json({ ok: true, vistos, respondidos });
  } finally {
    await sb.from("achados_config").delete().eq("chave", "ig_rodando");
  }
});
