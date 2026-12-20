// Achados do Garimpo — responde comentários do Instagram (app próprio, sem ManyChat).
// Roda a cada minuto (pg_cron). Quem comenta GRUPO / PROMO / LINK / QUERO em qualquer post
// recebe o link do grupo no direct (private reply da API do Instagram) e uma resposta pública curta.
import { createClient } from "npm:@supabase/supabase-js@2";

const G = "https://graph.instagram.com/v21.0";
const LINK = "https://ofertas.achadosdogarimpo.com.br/grupo/?fonte=comentario";
const PALAVRAS = /\b(grupo|promo|promos|link|quero|eu quero|manda|me manda|entrar)\b/i;
const DM = `Oi! 👋 Aqui está o link do nosso grupo grátis de ofertas no WhatsApp:\n\n${LINK}\n\nOfertas do dia das melhores lojas, só produtos bem avaliados. 🛒`;
const PUBLICAS = ["Te mandei o link no direct! 📩", "Link enviado no seu direct! 📩", "Já te mandei no direct! 📲", "Enviado no direct! Confere lá 📩"];

Deno.serve(async (req) => {
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: cfg } = await sb.from("achados_config").select("chave,valor").in("chave", ["cron_token", "ig_token", "ig_user_id", "ig_token_renovado"]);
  const c: Record<string, string> = Object.fromEntries((cfg || []).map((r: any) => [r.chave, r.valor]));
  if (req.headers.get("x-cron-token") !== c.cron_token) return new Response("proibido", { status: 403 });
  const token = c.ig_token, me = c.ig_user_id;
  if (!token || !me) return Response.json({ ok: false, erro: "sem ig_token/ig_user_id em achados_config" });

  // renova o token de 60 dias a cada 7 dias
  const renovado = Date.parse(c.ig_token_renovado || "1970-01-01");
  if (Date.now() - renovado > 7 * 864e5) {
    const r = await fetch(`https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=${token}`);
    const j = await r.json();
    if (j.access_token) {
      await sb.from("achados_config").upsert([{ chave: "ig_token", valor: j.access_token }, { chave: "ig_token_renovado", valor: new Date().toISOString() }]);
    }
  }

  const auth = { Authorization: `Bearer ${token}` };
  const medias = await (await fetch(`${G}/${me}/media?fields=id,timestamp,comments_count&limit=20`, { headers: auth })).json();
  if (medias.error) return Response.json({ ok: false, erro: medias.error.message });
  const limite = Date.now() - 6.5 * 864e5; // private reply só vale até 7 dias depois do comentário
  let vistos = 0, respondidos = 0;
  for (const m of medias.data || []) {
    if (!m.comments_count) continue;
    const cm = await (await fetch(`${G}/${m.id}/comments?fields=id,text,username,timestamp,from&limit=50`, { headers: auth })).json();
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
      let acao = "respondido", detalhe = "";
      const dm = await (await fetch(`${G}/${me}/messages`, {
        method: "POST", headers: { ...auth, "Content-Type": "application/json" },
        body: JSON.stringify({ recipient: { comment_id: x.id }, message: { text: DM } }),
      })).json();
      if (dm.error) { acao = "erro"; detalhe = "dm: " + dm.error.message; }
      const pub = PUBLICAS[Math.floor(Math.random() * PUBLICAS.length)];
      const rp = await (await fetch(`${G}/${x.id}/replies`, {
        method: "POST", headers: { ...auth, "Content-Type": "application/json" },
        body: JSON.stringify({ message: dm.error ? "O link do grupo está no nosso perfil 👆" : pub }),
      })).json();
      if (rp.error) detalhe += " | resp: " + rp.error.message;
      await sb.from("achados_ig_comentarios").insert({ comment_id: x.id, media_id: m.id, username: x.username, texto: x.text, acao, detalhe: detalhe || null });
      if (acao === "respondido") respondidos++;
    }
  }
  return Response.json({ ok: true, vistos, respondidos });
});
