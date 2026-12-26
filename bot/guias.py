"""
Guias de compra (site de nicho para o Google)
  python bot/guias.py          -> busca produtos na Shopee e gera/atualiza os guias
  python bot/guias.py teste    -> gera com produtos fictícios (sem API)

Cada arquivo em guias/*.yaml vira uma página em docs/guias/<slug>/.
O texto vem do YAML; os produtos (preço, nota, vendas, link de afiliado)
são buscados todo dia na API de afiliados da Shopee.
"""
import html
import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone, date
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

RAIZ = Path(__file__).resolve().parent.parent
PASTA_GUIAS = RAIZ / "guias"
DOCS = RAIZ / "docs"
CACHE = RAIZ / "data" / "guias.json"


def carregar_cfg():
    return yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))


def hoje_brt() -> date:
    return (datetime.now(timezone.utc) - timedelta(hours=3)).date()


def reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def num(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def texto_html(t: str) -> str:
    """Parágrafos separados por linha em branco; **negrito**."""
    partes = []
    for par in re.split(r"\n\s*\n", (t or "").strip()):
        par = html.escape(" ".join(par.split()))
        par = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", par)
        partes.append(f"<p>{par}</p>")
    return "\n".join(partes)


def texto_puro(t: str) -> str:
    return " ".join((t or "").replace("**", "").split())


# ---------------------------------------------------------------- produtos

def buscar_com_retentativa(buscar, termo, tentativas=3):
    """A API da Shopee às vezes responde 'System Error' à toa; tenta de novo."""
    for n in range(tentativas):
        try:
            return buscar(termo)
        except Exception as e:
            if n == tentativas - 1:
                raise
            print(f"  '{termo}' falhou ({e}); tentando de novo")
            time.sleep(8 * (n + 1))


def _passa(p: dict, f: dict, incluir: list, excluir: list) -> bool:
    nome = p["nome"].lower()
    if not p.get("link") or not p.get("imagem"):
        return False
    if incluir and not any(w in nome for w in incluir):
        return False
    if any(w in nome for w in excluir):
        return False
    if p["nota"] < f.get("nota_minima", 4.5) or p["vendas"] < f.get("vendas_minimas", 100):
        return False
    if p["preco"] < f.get("preco_minimo", 0):
        return False
    if f.get("preco_maximo") and p["preco"] > f["preco_maximo"]:
        return False
    return True


def escolher_produtos(guia: dict, buscar, anteriores: list | None = None) -> list[dict]:
    """Junta as buscas, filtra e ordena. Se alguma busca falhar, completa com a lista
    anterior (só itens que ainda passam nos filtros)."""
    f = guia.get("filtros", {})
    incluir = [w.lower() for w in f.get("incluir", [])]
    excluir = [w.lower() for w in f.get("excluir", [])]
    vistos, candidatos, completo = set(), [], True
    for i, termo in enumerate(guia["buscas"]):
        if i:
            time.sleep(4)  # espaçar as chamadas reduz o "System Error" da Shopee
        try:
            achados = buscar_com_retentativa(buscar, termo)
        except Exception as e:  # um termo com erro não derruba o guia
            print(f"  falha na busca '{termo}': {e}")
            completo = False
            continue
        for p in achados:
            if p["id"] not in vistos and _passa(p, f, incluir, excluir):
                vistos.add(p["id"])
                candidatos.append(p)
    if not completo and anteriores:
        extras = [p for p in anteriores if p["id"] not in vistos and _passa(p, f, incluir, excluir)]
        print(f"  completando com {len(extras)} itens da lista anterior")
        candidatos += extras
    # mais aprovados primeiro: vendas pesam, mas nota alta vale mais
    candidatos.sort(key=lambda p: p["vendas"] * (p["nota"] - 3.5), reverse=True)
    return candidatos[: guia.get("quantidade", 6)]


def selos(produtos: list[dict]) -> dict:
    """Selos tirados só dos dados reais (nada inventado)."""
    if not produtos:
        return {}
    s = {}
    s.setdefault(produtos[0]["id"], "Mais aprovada pelos compradores")
    mais_vendida = max(produtos, key=lambda p: p["vendas"])
    s.setdefault(mais_vendida["id"], "Mais vendida")
    melhor_nota = max(produtos, key=lambda p: (p["nota"], p["vendas"]))
    s.setdefault(melhor_nota["id"], "Melhor avaliada")
    mais_barata = min(produtos, key=lambda p: p["preco"])
    s.setdefault(mais_barata["id"], "Mais barata da lista")
    return s


# ---------------------------------------------------------------- HTML

ESTILO = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; background: #faf7f0;
         color: #222; line-height: 1.6; }
  a { color: #a8741a; }
  .topo { background: #141414; padding: 14px 16px; text-align: center; }
  .topo a { color: #e8b648; font-weight: 800; letter-spacing: .06em; text-decoration: none; }
  .wrap { max-width: 760px; margin: 0 auto; padding: 20px 16px 48px; }
  .trilha { font-size: .8rem; color: #777; margin-bottom: 10px; }
  .trilha a { color: #777; }
  h1 { font-size: 1.6rem; line-height: 1.25; margin-bottom: 8px; }
  h2 { font-size: 1.25rem; margin: 32px 0 12px; }
  h3 { font-size: 1.05rem; margin: 18px 0 4px; }
  p { margin-bottom: 12px; }
  .meta { font-size: .85rem; color: #666; margin-bottom: 16px; }
  .aviso { font-size: .8rem; color: #666; background: #f0ebe0; padding: 8px 12px; border-radius: 8px; margin: 12px 0 20px; }
  .lista { display: grid; gap: 14px; }
  .prod { display: flex; gap: 14px; background: #fff; border: 1px solid #eadfca; border-radius: 14px;
          padding: 12px; position: relative; }
  .prod img { width: 120px; height: 120px; object-fit: cover; border-radius: 10px; flex: 0 0 120px; background: #eee; }
  .prod .pos { position: absolute; top: -8px; left: -8px; background: #141414; color: #e8b648; font-weight: 800;
               width: 30px; height: 30px; border-radius: 50%; display: grid; place-items: center; font-size: .9rem; }
  .prod .selo { display: inline-block; background: #e8b648; color: #141414; font-size: .72rem; font-weight: 700;
                padding: 2px 8px; border-radius: 999px; margin-bottom: 4px; }
  .prod .nome { font-weight: 600; font-size: .95rem; line-height: 1.3; margin-bottom: 4px;
                display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
  .prod .dados { font-size: .82rem; color: #555; margin-bottom: 6px; }
  .prod .preco { font-size: 1.15rem; font-weight: 800; color: #141414; }
  .prod .de { color: #999; text-decoration: line-through; font-size: .82rem; font-weight: 400; margin-right: 6px; }
  .btn { display: inline-block; background: #ee4d2d; color: #fff; font-weight: 700; text-decoration: none;
         padding: 8px 16px; border-radius: 999px; margin-top: 6px; font-size: .9rem; }
  .faq details { background: #fff; border: 1px solid #eadfca; border-radius: 10px; padding: 10px 14px; margin-bottom: 8px; }
  .faq summary { font-weight: 600; cursor: pointer; }
  .faq details p { margin: 8px 0 0; }
  .cta { background: #141414; color: #fff; border-radius: 14px; padding: 18px; margin-top: 32px; text-align: center; }
  .cta a { color: #e8b648; font-weight: 700; }
  .guias a.card { display: block; background: #fff; border: 1px solid #eadfca; border-radius: 12px; padding: 14px 16px;
                  margin-bottom: 10px; text-decoration: none; color: #222; }
  .guias a.card { box-shadow: 0 3px 0 #eadfca; }
  .guias a.card strong { display: block; color: #141414; font-size: 1.05rem; }
  .guias a.card span { display: block; font-size: .85rem; color: #666; }
  .guias a.card em { display: inline-block; margin-top: 10px; background: #e8b648; color: #141414; font-style: normal;
                     font-weight: 700; font-size: .9rem; padding: 7px 16px; border-radius: 999px; }
  .chips { display: flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 8px; }
  .chips a.chip { background: #141414; color: #e8b648; text-decoration: none; font-weight: 700; font-size: .9rem;
                  padding: 8px 14px; border-radius: 999px; }
  .depto { scroll-margin-top: 12px; }
  .depto h2 { border-bottom: 2px solid #e8b648; padding-bottom: 6px; }
  .depto h2 small { font-size: .8rem; color: #888; font-weight: 500; }
  footer { text-align: center; font-size: .75rem; color: #888; padding: 24px 16px 32px; }
  @media (max-width: 480px) { .prod img { width: 96px; height: 96px; flex-basis: 96px; } h1 { font-size: 1.35rem; } }
"""


def cabeca(titulo, descricao, url, jsonld) -> str:
    blocos = "\n".join(
        f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld
    )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="pt_BR">
<style>{ESTILO}</style>
{blocos}
</head>
<body>
<div class="topo"><a href="/">ACHADOS DO GARIMPO</a></div>
"""


RODAPE = """
<footer>
  Achados do Garimpo · <a href="/guias/">Guias de compra</a> · <a href="/">Ofertas do dia</a><br>
  Os links são de afiliado: se você comprar por eles, podemos receber uma comissão, sem custo extra para você.
  Preços e estoque podem mudar a qualquer momento; confira na Shopee antes de pagar.
</footer>
<a href="/buscar/?fonte=guia" aria-label="Abrir o Buscador" style="position:fixed;right:14px;bottom:16px;z-index:999;display:flex;align-items:center;gap:8px;background:#0f4c4a;color:#fff;text-decoration:none;font:800 15px system-ui,sans-serif;padding:12px 16px 12px 12px;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.25)"><img src="/buscar/icone-192-any.png" alt="" width="28" height="28" style="border-radius:8px">Buscador</a>
</body>
</html>
"""


def gerar_guia(guia: dict, produtos: list[dict], atualizado: str, base: str, todos: dict) -> str:
    url = f"{base}/guias/{guia['slug']}/"
    s = selos(produtos)
    cards = []
    for i, p in enumerate(produtos, 1):
        de = f'<span class="de">{reais(p["preco_original"])}</span>' if p.get("preco_original") else ""
        selo = f'<span class="selo">{s[p["id"]]}</span><br>' if p["id"] in s else ""
        cards.append(f"""
    <div class="prod">
      <span class="pos">{i}</span>
      <img src="{html.escape(p['imagem'])}" alt="{html.escape(p['nome'][:90])}" loading="lazy" referrerpolicy="no-referrer">
      <div>
        {selo}<p class="nome">{html.escape(p['nome'])}</p>
        <p class="dados">⭐ {p['nota']:.1f} · {num(p['vendas'])}+ vendidos{' · ' + html.escape(p['loja']) if p.get('loja') else ''}</p>
        <p class="preco">{de}{reais(p['preco'])}</p>
        <a class="btn" href="{html.escape(p['link'])}" target="_blank" rel="sponsored nofollow noopener">Ver na Shopee ›</a>
      </div>
    </div>""")
    lista = "".join(cards) or "<p>Estamos atualizando a lista. Volte em algumas horas.</p>"

    secoes = "".join(
        f"<h3>{html.escape(c['titulo'])}</h3>\n{texto_html(c['texto'])}\n" for c in guia.get("como_escolher", [])
    )
    faq = "".join(
        f"<details><summary>{html.escape(q['pergunta'])}</summary><p>{html.escape(q['resposta'])}</p></details>\n"
        for q in guia.get("perguntas", [])
    )
    rel = [todos[r] for r in guia.get("relacionados", []) if r in todos]
    relacionados = ""
    if rel:
        relacionados = "<h2>Veja também</h2><div class=\"guias\">" + "".join(
            f'<a class="card" href="/guias/{r["slug"]}/"><strong>{html.escape(r["titulo_curto"])}</strong>'
            f'<span>{html.escape(r["descricao"])}</span><em>Ver o guia ›</em></a>' for r in rel
        ) + "</div>"

    jsonld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{base}/"},
            {"@type": "ListItem", "position": 2, "name": "Guias de compra", "item": f"{base}/guias/"},
            {"@type": "ListItem", "position": 3, "name": guia["titulo_curto"], "item": url},
        ]},
        {"@context": "https://schema.org", "@type": "Article", "headline": guia["titulo"],
         "description": guia["descricao"], "dateModified": atualizado, "inLanguage": "pt-BR",
         "author": {"@type": "Organization", "name": "Achados do Garimpo"}},
    ]
    if guia.get("perguntas"):
        jsonld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q["pergunta"],
             "acceptedAnswer": {"@type": "Answer", "text": q["resposta"]}} for q in guia["perguntas"]
        ]})

    data_br = datetime.fromisoformat(atualizado).strftime("%d/%m/%Y")
    return cabeca(guia["titulo"], guia["descricao"], url, jsonld) + f"""
<main class="wrap">
  <nav class="trilha"><a href="/">Início</a> › <a href="/guias/">Guias de compra</a> › {html.escape(guia['titulo_curto'])}</nav>
  <h1>{html.escape(guia['titulo'])}</h1>
  <p class="meta">{html.escape(guia.get('categoria', ''))} · Lista atualizada em {data_br}</p>
  {texto_html(guia.get('introducao', ''))}
  <p class="aviso">Links de afiliado: se você comprar por eles, podemos receber uma comissão, sem custo extra para você. Isso não muda a ordem da lista, que segue a nota e o número de vendas.</p>

  <h2>As {len(produtos) or ''} mais aprovadas hoje</h2>
  <div class="lista">{lista}
  </div>

  <h2>Como escolher</h2>
  {secoes}

  <h2>Perguntas frequentes</h2>
  <div class="faq">{faq}</div>

  {relacionados}

  <div class="cta" style="background:#0f4c4a">Procurando outra coisa para casa?<br>
    <a href="/buscar/" rel="noopener">Abrir o buscador de achados</a><br>
    <small>Só produtos bem avaliados. Não achou? Peça que a gente garimpa.</small></div>

  <div class="cta">Receba achados assim no WhatsApp, todo dia.<br>
    <a href="{WHATSAPP}" rel="noopener">Entrar no grupo de ofertas no WhatsApp (grátis)</a><br>
    <small>Só os administradores postam. Saia quando quiser.</small></div>
</main>
<script>
// quem veio do Pinterest continua identificado quando toca no convite do grupo
(function(){{var f=new URLSearchParams(location.search).get("fonte");
if(f)document.querySelectorAll('a[href*="/grupo/?fonte=guias"]').forEach(function(a){{a.href=a.href.replace("fonte=guias","fonte="+encodeURIComponent(f))}})}})();
</script>
""" + RODAPE


# Departamentos (a ordem aqui é a ordem na página). Guia com categoria nova entra no fim.
DEPARTAMENTOS = {
    "Casa e Cozinha": "🍳",
    "Beleza e Perfumes": "💄",
}
WHATSAPP = "https://ofertas.achadosdogarimpo.com.br/grupo/?fonte=guias"


def gerar_indice(guias: list[dict], base: str) -> str:
    grupos: dict[str, list] = {}
    for g in sorted(guias, key=lambda g: g["titulo_curto"]):
        grupos.setdefault(g.get("categoria") or "Outros", []).append(g)
    ordem = [d for d in DEPARTAMENTOS if d in grupos] + [d for d in grupos if d not in DEPARTAMENTOS]

    atalhos = "".join(
        f'<a class="chip" href="#{re.sub(r"[^a-z0-9]+", "-", d.lower())}">{DEPARTAMENTOS.get(d, "🛍️")} {html.escape(d)}</a>'
        for d in ordem
    )
    secoes = ""
    for d in ordem:
        ancora = re.sub(r"[^a-z0-9]+", "-", d.lower())
        cards = "".join(
            f'<a class="card" href="/guias/{g["slug"]}/"><strong>{html.escape(g["titulo_curto"])}</strong>'
            f'<span>{html.escape(g["descricao"])}</span><em>Ver o guia ›</em></a>' for g in grupos[d]
        )
        n = len(grupos[d])
        secoes += (f'<section class="depto" id="{ancora}"><h2>{DEPARTAMENTOS.get(d, "🛍️")} {html.escape(d)}'
                   f' <small>{n} guia{"s" if n > 1 else ""}</small></h2>{cards}</section>\n')

    titulo = "Guias de compra: os melhores achados da Shopee | Achados do Garimpo"
    desc = "Guias com os produtos mais bem avaliados da Shopee por departamento, atualizados todo dia, e dicas para escolher sem errar."
    return cabeca(titulo, desc, f"{base}/guias/", []) + f"""
<main class="wrap guias">
  <nav class="trilha"><a href="/">Início</a> › Guias de compra</nav>
  <h1>Guias de compra</h1>
  <p>Os produtos mais bem avaliados da Shopee, separados por departamento, com preço atualizado todo dia.</p>
  <nav class="chips">{atalhos}</nav>
  {secoes}
  <div class="cta">Quer receber ofertas assim todo dia?<br>
    <a href="{WHATSAPP}" rel="noopener">Entre no grupo de ofertas no WhatsApp (grátis)</a>
    ou veja as <a href="/">ofertas do dia</a>.</div>
</main>
""" + RODAPE


def gerar_sitemap(guias: list[dict], base: str, atualizado: str) -> str:
    urls = [f"{base}/", f"{base}/grupo-de-ofertas-whatsapp/", f"{base}/guias/", f"{base}/buscar/"] + [f"{base}/guias/{g['slug']}/" for g in guias]
    pb = DOCS / "buscar" / "paginas.json"
    if pb.exists():
        urls += [f"{base}/buscar/todas/"] + [f"{base}/buscar/{s}/" for s in json.loads(pb.read_text(encoding="utf-8"))]
    itens = "".join(f"  <url><loc>{u}</loc><lastmod>{atualizado}</lastmod></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + itens + "</urlset>\n")


# ---------------------------------------------------------------- rodada

def rodar(buscar):
    cfg = carregar_cfg()
    base = cfg["pagina_links"].rstrip("/")
    hoje = hoje_brt()
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}

    todos = {}
    for arq in sorted(PASTA_GUIAS.glob("*.yaml")):
        g = yaml.safe_load(arq.read_text(encoding="utf-8"))
        todos[g["slug"]] = g
    no_ar = [g for g in todos.values() if date.fromisoformat(str(g.get("publicar_a_partir", "2000-01-01"))) <= hoje]
    no_ar.sort(key=lambda g: str(g.get("publicar_a_partir")), reverse=True)

    for g in no_ar:
        print(f"Guia {g['slug']}:")
        produtos = escolher_produtos(g, buscar, cache.get(g["slug"], {}).get("produtos"))
        if produtos:
            cache[g["slug"]] = {"produtos": produtos, "atualizado": hoje.isoformat()}
        elif g["slug"] in cache:
            print("  nenhum produto novo; mantendo a lista anterior")
        dados = cache.get(g["slug"], {"produtos": [], "atualizado": hoje.isoformat()})
        destino = DOCS / "guias" / g["slug"] / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(gerar_guia(g, dados["produtos"], dados["atualizado"], base, {x["slug"]: x for x in no_ar}), encoding="utf-8")
        print(f"  {len(dados['produtos'])} produtos -> {destino.relative_to(RAIZ)}")

    (DOCS / "guias").mkdir(parents=True, exist_ok=True)
    (DOCS / "guias" / "index.html").write_text(gerar_indice(no_ar, base), encoding="utf-8")
    (DOCS / "sitemap.xml").write_text(gerar_sitemap(no_ar, base, hoje.isoformat()), encoding="utf-8")
    (DOCS / "guias" / "feed.xml").write_text(gerar_feed(no_ar, cache, base), encoding="utf-8")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def pin(titulo: str, produto: dict, destino: Path) -> bool:
    """Imagem 2:3 (1000x1500) do pin: assunto do guia em cima e a foto grande. Sem preço, porque o pin fica no ar por meses."""
    if destino.exists():
        return True
    import reel
    from imagem import baixar_foto
    from PIL import Image
    try:
        foto = baixar_foto(produto["imagem"])
    except Exception as e:
        print(f"  pin sem foto ({produto['id']}): {e}")
        return False
    im = Image.new("RGB", (1000, 1500), (15, 76, 74))
    linhas, f = reel.quebrar(titulo, 96, 880)
    reel.por(im, reel.texto(linhas, f), 500, 190)
    reel.por(im, reel.placa(900, 900, 48, reel.BRANCO), 500, 800)
    q = reel._dentro(foto, 868).convert("RGBA")
    q.putalpha(reel.mascara(868, 868, 36))
    reel.por(im, q, 500, 800)
    reel.por(im, reel.pilula("Veja a lista dos bem avaliados", reel.fonte(44, "ExtraBold")), 500, 1330)
    reel.por(im, reel.texto(["Achados do Garimpo"], reel.fonte(34, "Bold"), reel.CINZA), 500, 1430)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, "JPEG", quality=88)
    return True


def gerar_feed(guias: list[dict], cache: dict, base: str) -> str:
    """RSS para o Pinterest criar pins sozinho (1 item por produto do topo de cada guia; link = página do guia, que tem o convite do grupo).
    O guid não leva a data: com ela, o mesmo produto virava um pin repetido todo dia."""
    from email.utils import format_datetime
    from datetime import datetime, timezone
    agora = format_datetime(datetime.now(timezone.utc))
    itens, usados = [], set()
    for g in guias:
        dados = cache.get(g["slug"], {})
        titulo_guia = g.get("titulo_curto", g["slug"])
        for p in (dados.get("produtos") or [])[:3]:
            arq = f"{g['slug']}-{p['id']}.jpg"
            if not p.get("imagem") or not pin(titulo_guia, p, DOCS / "pins" / arq):
                continue
            usados.add(arq)
            url = f"{base}/guias/{g['slug']}/?fonte=pinterest&p={p['id']}"
            desc = (f"{p['nome'][:200]}. {titulo_guia}: lista atualizada todo dia com os mais bem avaliados da Shopee, com o preço do dia. "
                    "Na página tem também o grupo grátis de ofertas no WhatsApp. Contém link de afiliado.")
            itens.append(
                f"<item><title>{html.escape(titulo_guia + ': ' + p['nome'][:70])}</title><link>{html.escape(url)}</link>"
                f"<guid isPermaLink=\"false\">{html.escape(g['slug'] + '-' + str(p['id']))}</guid>"
                f"<description>{html.escape(desc)}</description>"
                f"<enclosure url=\"{base}/pins/{arq}\" type=\"image/jpeg\" length=\"{(DOCS / 'pins' / arq).stat().st_size}\"/>"
                f"<pubDate>{agora}</pubDate></item>")
    for velho in (DOCS / "pins").glob("*.jpg"):
        if velho.name not in usados:
            velho.unlink()
    return ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<rss version=\"2.0\"><channel>"
            "<title>Achados do Garimpo: guias de compra</title>"
            f"<link>{base}/guias/</link><description>Os produtos mais bem avaliados da Shopee, atualizados todo dia.</description>"
            + "".join(itens) + "</channel></rss>\n")


def teste():
    falsos = [
        {"id": str(i), "nome": n, "preco": pr, "preco_original": po, "desconto": 30,
         "imagem": "https://via.placeholder.com/300", "link": f"https://s.shopee.com.br/exemplo{i}",
         "vendas": v, "nota": nt, "loja": "Loja Exemplo"}
        for i, (n, pr, po, v, nt) in enumerate([
            ("Air Fryer Fritadeira Elétrica 4L Digital 1500W 110V", 279.9, 399.9, 5200, 4.8),
            ("Fritadeira Elétrica Sem Óleo 3,5L Analógica", 199.9, None, 12000, 4.7),
            ("Air Fryer 6L Grande Família 1700W", 389.0, 549.0, 900, 4.9),
            ("Forma de Silicone para Air Fryer", 19.9, None, 30000, 4.9),   # deve ser excluída
            ("Air Fryer Oven 12L Forno Elétrico", 599.0, None, 300, 4.6),
            ("Airfryer Compacta 2L 1000W", 159.9, 229.9, 2400, 4.5),
        ], 1)
    ]
    rodar(lambda termo: falsos)  # noqa


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "teste":
        teste()
    else:
        import shopee
        rodar(lambda termo: [shopee.normalizar(x) for x in shopee.buscar(termo)])
