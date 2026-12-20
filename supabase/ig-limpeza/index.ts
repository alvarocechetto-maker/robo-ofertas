// Achados do Garimpo — limpeza gradual do Instagram (aprovada pelo dono em 20/12/2026).
// Apaga até N posts de oferta por execução, sempre os mais antigos, para tirar preços vencidos do perfil.
// Mantém: posts dos últimos 7 dias, Reels (vídeos) e o carrossel "Como funciona" (18427679887159144).
// Para na primeira falha (não insiste se a Meta reclamar). Registra tudo em achados_ig_apagados.
import { createClient } from "npm:@supabase/supabase-js@2";

const G = "https://graph.facebook.com/v21.0";
const MANTER = new Set(["18427679887159144"]);

Deno.serve(async (req) => {
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: cfg } = await sb.from("achados_config").select("chave,valor").in("chave", ["cron_token", "ig_page_token", "ig_user_id"]);
  const c: Record<string, string> = Object.fromEntries((cfg || []).map((r: any) => [r.chave, r.valor]));
  if (req.headers.get("x-cron-token") !== c.cron_token) return new Response("proibido", { status: 403 });
  const url = new URL(req.url);
  const max = Math.min(Number(url.searchParams.get("max") || 20), 25);
  const token = c.ig_page_token, me = c.ig_user_id;

  // lista todos os posts (paginando)
  const todos: any[] = [];
  let next = `${G}/${me}/media?fields=id,timestamp,media_product_type,media_type,caption,permalink&limit=100&access_token=${token}`;
  for (let i = 0; next && i < 10; i++) {
    const j = await (await fetch(next)).json();
    if (j.error) return Response.json({ ok: false, erro: j.error.message });
    todos.push(...(j.data || []));
    next = j.paging?.next || "";
  }
  const limite = Date.now() - 7 * 864e5;
  const candidatos = todos
    .filter((m) => !MANTER.has(m.id) && m.media_product_type !== "REELS" && Date.parse(m.timestamp) < limite)
    .sort((a, b) => Date.parse(a.timestamp) - Date.parse(b.timestamp));

  let apagados = 0, erro = "";
  for (const m of candidatos.slice(0, max)) {
    const r = await (await fetch(`${G}/${m.id}?access_token=${token}`, { method: "DELETE" })).json();
    const ok = r.success === true;
    await sb.from("achados_ig_apagados").upsert({
      media_id: m.id, tipo: `${m.media_product_type}/${m.media_type}`, publicado_em: m.timestamp,
      legenda: (m.caption || "").slice(0, 300), permalink: m.permalink, resultado: ok ? "apagado" : "erro: " + (r.error?.message || JSON.stringify(r)),
    });
    if (!ok) { erro = r.error?.message || JSON.stringify(r); break; }
    apagados++;
    await new Promise((s) => setTimeout(s, 3000)); // devagar, para não parecer atividade estranha
  }
  return Response.json({ ok: !erro, total_posts: todos.length, candidatos_restantes: candidatos.length - apagados, apagados, erro: erro || undefined });
});
