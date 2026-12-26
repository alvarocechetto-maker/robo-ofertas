"""Página de convite do grupo: docs/grupo-de-ofertas-whatsapp/index.html

Diferente de /grupo/ (que só redireciona e fica fora do Google), esta página é para quem ainda não conhece o grupo:
quem procura "grupo de ofertas no WhatsApp" no Google e quem recebeu a indicação de um membro.
Mostra ofertas reais do dia, explica como funciona e tem o botão para indicar o grupo.
"""
import html
import json
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

from nomes import nome_curto

CAMINHO = "grupo-de-ofertas-whatsapp"

PERGUNTAS = [
    ("O grupo é grátis?", "Sim. Não tem mensalidade, cadastro nem grupo pago. As ofertas têm link de afiliado: se você comprar por ele, "
     "o Achados do Garimpo pode receber uma comissão da loja."),
    ("Quantas mensagens chegam por dia?", "Várias, ao longo do dia. Se preferir olhar só quando quiser comprar, "
     "silencie o grupo no WhatsApp: as ofertas continuam lá."),
    ("Todo mundo fala no grupo?", "Não. Só os administradores postam, então não tem corrente, bom dia nem conversa paralela."),
    ("De quais lojas são as ofertas?", "Shopee, Mercado Livre e Amazon, principalmente. A compra é sempre feita no site ou no aplicativo da própria loja."),
    ("Como sei que não é golpe?", "O grupo nunca pede senha, código do WhatsApp, Pix ou dados do cartão. "
     "Se alguém pedir isso em nome do Achados do Garimpo, não responda."),
    ("Posso sair quando quiser?", "Pode. É só abrir os dados do grupo e tocar em Sair do grupo."),
]


def _reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def texto_indicacao(base: str) -> str:
    return ("Achei um grupo grátis de ofertas no WhatsApp: produto bem avaliado e preço conferido, e só os administradores postam.\n"
            f"Para entrar: {base}/grupo/?fonte=convite")


def gerar_pagina(ofertas: list[dict], cfg: dict, destino: Path):
    base = cfg["pagina_links"].rstrip("/")
    url = f"{base}/{CAMINHO}/"
    # as maiores quedas entre as mais recentes; sem repetir o mesmo tipo de produto
    escolha, temas = [], set()
    for o in sorted(ofertas[:24], key=lambda x: x["desconto"], reverse=True):
        if o.get("tema") in temas:
            continue
        temas.add(o.get("tema"))
        escolha.append(o)
        if len(escolha) == 6:
            break
    cards = "".join(f"""
    <a class="o" href="/grupo/?fonte=pagina_oferta"><i style="background-image:url(/img/{o['codigo']}.jpg)"></i>
      <span>{html.escape(nome_curto(o['nome'], o.get('tema') or ''))}</span><b>{_reais(o['preco'])}</b><small>{o['desconto']}% de desconto</small></a>""" for o in escolha)
    faq = "".join(f"<details><summary>{html.escape(p)}</summary><p>{html.escape(r)}</p></details>" for p, r in PERGUNTAS)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in PERGUNTAS]}
    indicar = "https://wa.me/?text=" + urllib.parse.quote(texto_indicacao(base))
    # a conferência mais antiga entre as ofertas mostradas (o robô grava em UTC)
    visto = min(datetime.fromisoformat(o.get("conferido") or o["data"]) for o in escolha) - timedelta(hours=3)
    titulo = "Grupo de ofertas no WhatsApp grátis: Shopee, Mercado Livre e Amazon"
    desc = "Entre no grupo grátis de ofertas no WhatsApp do Achados do Garimpo: produtos bem avaliados, preço conferido e só os administradores postam."
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/links/logo.jpg">
<meta name="theme-color" content="#0f4c4a">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}/img/anuncio-grupo-feed.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#17302f;background:#f5f8f7;line-height:1.5;padding-bottom:96px}}
header{{background:#0f4c4a;color:#fff;padding:26px 20px 34px;text-align:center}}
header img{{width:72px;height:72px;border-radius:50%;border:3px solid #f3c331}}
h1{{font-size:1.7rem;line-height:1.2;max-width:560px;margin:14px auto 10px}}
header p{{color:#d7ecea;max-width:480px;margin:0 auto 20px}}
.zap{{display:inline-block;background:#25d366;color:#0b2e17;font-weight:800;font-size:1.1rem;text-decoration:none;padding:16px 26px;border-radius:14px}}
main{{max-width:640px;margin:0 auto;padding:0 18px}}
h2{{font-size:1.25rem;margin:34px 0 12px}}
ul.v{{list-style:none;display:grid;gap:10px}}
ul.v li{{background:#fff;border-radius:12px;padding:13px 16px}}
ul.v b{{display:block}}
.g{{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}}
.o{{background:#fff;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit;display:flex;flex-direction:column;padding-bottom:12px}}
/* mostra só a foto do produto, sem a moldura da arte do post */
.o i{{aspect-ratio:900/760;background-size:120%;background-position:50% 18.6%;margin-bottom:10px}}
.o span,.o b,.o small{{padding:0 12px}}
.o span{{font-size:.88rem;line-height:1.3;margin-bottom:6px}}
.o b{{font-size:1.15rem;color:#0c7846;margin-top:auto}}
.o small{{color:#5b706e}}
.n{{font-size:.82rem;color:#5b706e;margin-top:10px}}
ol{{padding-left:22px}}ol li{{margin-bottom:8px}}
details{{background:#fff;border-radius:12px;padding:13px 16px;margin-bottom:8px}}
summary{{font-weight:700;cursor:pointer}}details p{{margin-top:8px}}
.ind{{background:#0f4c4a;color:#fff;border-radius:16px;padding:22px 18px;text-align:center;margin-top:34px}}
.ind h2{{margin:0 0 6px}}.ind p{{color:#d7ecea;margin-bottom:16px}}
.ind a{{display:inline-block;background:#f3c331;color:#13312f;font-weight:800;text-decoration:none;padding:13px 22px;border-radius:12px}}
footer{{text-align:center;font-size:.8rem;color:#5b706e;padding:28px 18px}}footer a{{color:#0f4c4a}}
.fixo{{position:fixed;left:0;right:0;bottom:0;background:#fff;padding:12px 16px calc(12px + env(safe-area-inset-bottom));box-shadow:0 -4px 18px rgba(0,0,0,.12);text-align:center}}
.fixo .zap{{display:block;max-width:520px;margin:0 auto;padding:14px}}
@media(min-width:560px){{.g{{grid-template-columns:repeat(3,1fr)}}}}
</style>
</head>
<body>
<header>
  <img src="/links/logo.jpg" alt="Achados do Garimpo">
  <h1>Grupo grátis de ofertas no WhatsApp</h1>
  <p>Produtos bem avaliados da Shopee, do Mercado Livre e da Amazon, com o preço conferido antes de mandar.</p>
  <a class="zap" data-zap href="/grupo/?fonte=pagina_convite">Entrar no grupo grátis</a>
</header>
<main>
  <h2>O que você recebe</h2>
  <ul class="v">
    <li><b>Só produto bem avaliado</b>A nota e a quantidade de vendas são olhadas antes de a oferta entrar.</li>
    <li><b>Preço conferido</b>A mensagem mostra o preço visto na loja, com link direto para o produto.</li>
    <li><b>Sem conversa paralela</b>Só os administradores postam.</li>
  </ul>
  <h2>Exemplos do que a gente garimpou</h2>
  <div class="g">{cards}
  </div>
  <p class="n">Preços conferidos em {visto:%d/%m/%Y às %H:%M}. Podem mudar a qualquer momento.</p>
  <h2>Como entrar</h2>
  <ol><li>Toque em "Entrar no grupo grátis".</li><li>O WhatsApp abre com o convite. Confirme a entrada.</li><li>Se quiser, silencie o grupo e olhe quando for comprar.</li></ol>
  <h2>Perguntas comuns</h2>
  {faq}
  <div class="ind"><h2>Conhece alguém que ia gostar?</h2><p>A mensagem já vai pronta. Você só escolhe para quem mandar.</p>
  <a href="{html.escape(indicar, quote=True)}">Indicar o grupo no WhatsApp</a></div>
</main>
<footer><a href="/">Ofertas de hoje</a> · <a href="/buscar/">Buscador</a> · <a href="/guias/">Guias de compra</a> · <a href="/privacidade/">Privacidade</a><br>
Contém links de afiliado: podemos receber comissão, sem custo extra para você.</footer>
<div class="fixo"><a class="zap" data-zap href="/grupo/?fonte=pagina_convite">Entrar no grupo grátis</a></div>
<script>
// mantém a origem de quem chegou (Pinterest, vídeo, Google) na contagem de entradas do grupo
(function(){{var f=new URLSearchParams(location.search).get("fonte");
if(!f&&document.referrer){{try{{var h=new URL(document.referrer).hostname;if(/google|bing|duckduckgo/.test(h))f="busca_google"}}catch(e){{}}}}
if(f)document.querySelectorAll("[data-zap]").forEach(function(a){{a.href="/grupo/?fonte="+encodeURIComponent(f)}})}})();
</script>
</body>
</html>
"""
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")


if __name__ == "__main__":
    import yaml
    raiz = Path(__file__).resolve().parent.parent
    cfg = yaml.safe_load((raiz / "config.yaml").read_text(encoding="utf-8"))
    ofertas = [o for o in json.loads((raiz / "data" / "estado.json").read_text(encoding="utf-8"))["ofertas"] if not o.get("fora")][:60]
    gerar_pagina(ofertas, cfg, raiz / "docs" / CAMINHO / "index.html")
