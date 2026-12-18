import { createClient } from "npm:@supabase/supabase-js@2";

const CLIENT_ID = "318638359285-lej89rlmk1fn2ksqbp959k0vo527iu4d.apps.googleusercontent.com";
const REDIRECT = "https://pprdajddyxsvywgfayjj.supabase.co/functions/v1/yt-oauth";
const READ = "https://www.googleapis.com/auth/youtube.readonly";
const ANALYTICS = "https://www.googleapis.com/auth/yt-analytics.readonly";
const UPLOAD = "https://www.googleapis.com/auth/youtube.upload";
const MANAGE = "https://www.googleapis.com/auth/youtube";
const SCOPES = [READ, ANALYTICS, "openid", "email"];

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

function text(msg: string, status = 200) {
  return new Response(msg, { status, headers: { "Content-Type": "text/plain; charset=utf-8" } });
}

Deno.serve(async (req) => {
  const url = new URL(req.url);
  const code = url.searchParams.get("code");
  const err = url.searchParams.get("error");
  if (err) return text("Autorização cancelada: " + err, 400);

  if (!code) {
    // ?publicar=1 pede também a permissão de enviar vídeos; sem isso, só leitura (como antes)
    // ?gerenciar=1 pede também a permissão de alterar vídeos e playlists (privacidade, playlist)
    const gerenciar = url.searchParams.get("gerenciar") === "1";
    const publicar = gerenciar || url.searchParams.get("publicar") === "1";
    const state = (gerenciar ? "ger-" : publicar ? "pub-" : "") + crypto.randomUUID();
    await db.from("yt_oauth_state").insert({ state });
    const auth = new URL("https://accounts.google.com/o/oauth2/v2/auth");
    auth.searchParams.set("client_id", CLIENT_ID);
    auth.searchParams.set("redirect_uri", REDIRECT);
    auth.searchParams.set("response_type", "code");
    auth.searchParams.set("scope", (gerenciar ? [...SCOPES, UPLOAD, MANAGE] : publicar ? [...SCOPES, UPLOAD] : SCOPES).join(" "));
    auth.searchParams.set("access_type", "offline");
    auth.searchParams.set("prompt", "select_account consent");
    auth.searchParams.set("include_granted_scopes", "true");
    auth.searchParams.set("state", state);
    return Response.redirect(auth.toString(), 302);
  }

  const state = url.searchParams.get("state") ?? "";
  const { data: st } = await db.from("yt_oauth_state").delete().eq("state", state).select();
  if (!st || st.length === 0) return text("Link expirado. Abra o link de conexão de novo.", 400);

  const secret = Deno.env.get("GOOGLE_CLIENT_SECRET");
  if (!secret) return text("Falta configurar GOOGLE_CLIENT_SECRET no Supabase.", 500);

  const tok = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ code, client_id: CLIENT_ID, client_secret: secret, redirect_uri: REDIRECT, grant_type: "authorization_code" }),
  }).then((r) => r.json());
  if (!tok.access_token) return text("Falha ao trocar o código: " + JSON.stringify(tok), 400);
  if (!tok.refresh_token) return text("O Google não devolveu refresh_token. Remova o acesso do app em myaccount.google.com/permissions e conecte de novo.", 400);

  const granted = String(tok.scope ?? "").split(" ");
  const exig = state.startsWith("ger-") ? [READ, ANALYTICS, UPLOAD, MANAGE] : state.startsWith("pub-") ? [READ, ANALYTICS, UPLOAD] : [];
  if (!exig.every((s) => granted.includes(s))) {
    return text("Faltou marcar alguma permissão. Nada foi alterado. Abra o link de novo e marque TODAS as caixas na tela do Google.", 400);
  }

  let email = "";
  try {
    const ui = await fetch("https://openidconnect.googleapis.com/v1/userinfo", { headers: { Authorization: "Bearer " + tok.access_token } }).then((r) => r.json());
    email = ui.email ?? "";
  } catch (_) { /* ignore */ }

  const ch = await fetch("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", { headers: { Authorization: "Bearer " + tok.access_token } }).then((r) => r.json());
  const items = ch.items ?? [];
  if (items.length === 0) return text("Essa conta não tem canal do YouTube. Na tela do Google, escolha o canal (conta de marca) certo.", 400);

  const podePublicar = granted.includes(UPLOAD) || granted.includes(MANAGE);
  const names: string[] = [];
  for (const it of items) {
    const { error } = await db.from("yt_channels").upsert({
      channel_id: it.id,
      title: it.snippet?.title,
      handle: it.snippet?.customUrl,
      google_email: email,
      refresh_token: tok.refresh_token,
      connected_at: new Date().toISOString(),
      last_sync_error: null,
      can_upload: podePublicar,
    });
    if (error) return text("Falha ao salvar a conexão: " + error.message, 500);
    names.push(`${it.snippet?.title} (${it.snippet?.customUrl ?? it.id})`);
  }
  return text("Pronto! Canal conectado ao Painel" + (podePublicar ? ", com permissão para publicar" : "") + ": " + names.join(", ") + "\n\nPara conectar outro canal, abra o link de novo e escolha a outra conta ou canal. Pode fechar esta aba.");
});

