// Achados do Garimpo — envia os alertas "me avise quando aparecer" do buscador.
// Chamada 2x/dia pelo pg_cron do próprio Supabase (cabeçalho x-cron-token).
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const SITE = "https://ofertas.achadosdogarimpo.com.br/buscar/";
const STOP = new Set(["de","da","do","das","dos","para","pra","com","e","a","o","as","os","em","no","na","um","uma","kit"]);
const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9 ]/g, " ");
const palavras = (s: string) => norm(s).split(/\s+/).filter(w => w.length > 1 && !STOP.has(w));
const brl = (v: number) => "R$ " + v.toFixed(2).replace(".", ",");

Deno.serve(async (req) => {
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: cfg } = await db.from("achados_config").select("chave,valor");
  const C: Record<string, string> = Object.fromEntries((cfg || []).map((r: any) => [r.chave, r.valor]));
  if (!C.cron_token || req.headers.get("x-cron-token") !== C.cron_token) return new Response("nao autorizado", { status: 401 });
  webpush.setVapidDetails("mailto:alvarocechetto@gmail.com", C.vapid_public, C.vapid_private);

  const listas = await Promise.all(["produtos.json", "produtos_amz.json", "produtos_ml.json", "produtos_premium.json"].map(f =>
    fetch(SITE + f).then(r => r.ok ? r.json() : { itens: [] }).catch(() => ({ itens: [] }))));
  const itens = listas.flatMap((l: any) => l.itens || []).map((x: any) => ({ ...x, _n: " " + norm(x.n) + " " }));

  const { data: alertas } = await db.from("achados_alertas").select("*").eq("ativo", true).limit(500);
  let enviados = 0, sem = 0, expirados = 0;
  for (const a of alertas || []) {
    const ws = palavras(a.termo);
    if (!ws.length) continue;
    const achados = itens.filter((x: any) => ws.every(w => x._n.includes(w)));
    if (!achados.length) { sem++; continue; }
    const melhor = achados.reduce((m: any, x: any) => x.p < m.p ? x : m, achados[0]);
    const payload = JSON.stringify({
      title: `🔔 Apareceu: ${a.termo}`,
      body: `${achados.length} opção(ões) no buscador. A partir de ${brl(melhor.p)}. Toque para ver.`,
      url: `/buscar/?q=${encodeURIComponent(a.termo)}&fonte=alerta`,
    });
    try {
      await webpush.sendNotification({ endpoint: a.endpoint, keys: { p256dh: a.p256dh, auth: a.auth } }, payload, { TTL: 86400 });
      await db.from("achados_alertas").update({ ativo: false, notificado_em: new Date().toISOString(), resultado: `${achados.length} itens, menor ${brl(melhor.p)}` }).eq("id", a.id);
      enviados++;
    } catch (e: any) {
      const code = e?.statusCode;
      if (code === 404 || code === 410) { await db.from("achados_alertas").update({ ativo: false, resultado: "inscricao expirada" }).eq("id", a.id); expirados++; }
    }
  }
  return Response.json({ alertas: (alertas || []).length, enviados, sem, expirados, itens: itens.length });
});
