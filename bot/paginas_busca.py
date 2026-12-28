"""Gera uma página estática por termo de busca (ex.: /buscar/mop-giratorio/) para o Google.

Cada página lista os produtos do buscador daquele termo (Shopee, Amazon e Mercado Livre),
com o menor preço em destaque, e leva ao buscador e ao alerta "me avise".
Roda depois do bot/buscador.py e também pode rodar sozinho.
"""
import html, json, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from buscador import TEMAS  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
BUSCAR = RAIZ / "docs" / "buscar"
BASE = "https://ofertas.achadosdogarimpo.com.br"
LOJA = {"sh": "Shopee", "amz": "Amazon", "ml": "Mercado Livre"}
STOP = {"de", "da", "do", "das", "dos", "para", "com", "e", "em", "no", "na", "kit"}


def slug(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def norm(t: str) -> str:
    return " " + re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()) + " "


def brl(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def carregar() -> list[dict]:
    itens = []
    for arq, m in (("produtos.json", "sh"), ("produtos_amz.json", "amz"), ("produtos_ml.json", "ml")):
        f = BUSCAR / arq
        if f.exists():
            for x in json.loads(f.read_text(encoding="utf-8")).get("itens", []):
                x.setdefault("m", m)
                x["_n"] = norm(x["n"])
                itens.append(x)
    return itens


# Termos genéricos: acessórios que citam o termo mas não são o produto buscado.
FORA_DO_TEMA = {
    "tenis": ["saco", "lava", "limpa", "organizador", "sapateira", "palmilha", "cadarco", "meia", "protetor", "spray", "chaveiro", "caneta", "tinta", "pintura", "reparador"],
}


def do_termo(itens, termo):
    ws = [w.rstrip("s") for w in norm(termo).split() if len(w) > 1 and w not in STOP]
    moveis = [m for m in ("penteadeira", "comoda", "guarda roupa", "gaveteiro", "rack", "cama", "escrivaninha", "mesa") if m not in norm(termo)]
    fora = FORA_DO_TEMA.get(norm(termo).strip(), [])
    r = [x for x in itens if ws and all(w in x["_n"] for w in ws) and not any(x["_n"].lstrip().startswith(m) for m in moveis)
         and not any(f in x["_n"] for f in fora)]
    if len(r) < 4:
        r += [x for x in itens if x.get("t") == termo and x not in r]
    vistos, uniq = set(), []
    for x in r:
        if x["l"] not in vistos:
            vistos.add(x["l"]); uniq.append(x)
    chave = lambda x: (not (x.get("r") or 0) >= 4.5, -(x.get("v") or 0), x["p"])
    amz = sorted([x for x in uniq if x["m"] == "amz"], key=chave)[:6]
    outros = sorted([x for x in uniq if x["m"] != "amz"], key=chave)[:24 - len(amz)]
    return sorted(outros + amz, key=lambda x: (not (x.get("r") or 0) >= 4.5, x["p"] > 50, -(x.get("v") or 900)))


CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#123;background:#f4f7f6}
header{background:linear-gradient(180deg,#0f4c4a,#0d3b39);color:#fff;padding:20px 16px;text-align:center}header a{color:#f3c331}
h1{font-size:1.3rem;margin:6px 0}header p{color:#cfe7e4;font-size:.92rem;max-width:620px;margin:0 auto}
main{max-width:960px;margin:0 auto;padding:14px 12px 40px}.dest{background:#fff8dc;border:2px solid #f3c331;border-radius:14px;padding:12px 14px;margin-bottom:14px;font-size:.95rem}
.grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}.card{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.08);display:flex;flex-direction:column;position:relative}
.card img{width:100%;aspect-ratio:1;object-fit:cover;background:#eee}.c{padding:10px;display:flex;flex-direction:column;gap:5px;flex:1}.nm{font-size:.85rem;line-height:1.3;max-height:3.9em;overflow:hidden}
.pr{font-weight:800;font-size:1.1rem;color:#0f4c4a}.de{text-decoration:line-through;color:#89a;font-size:.8rem;margin-left:6px}.info{font-size:.75rem;color:#678}
.loja{position:absolute;top:8px;left:8px;font-size:.7rem;font-weight:800;padding:3px 7px;border-radius:6px;color:#fff;background:#ee4d2d}.loja.ml{background:#ffe600;color:#2d3277}.loja.amz{background:#232f3e;color:#ff9900}
.btn{margin-top:auto;display:block;text-align:center;background:#0f4c4a;color:#fff;text-decoration:none;border-radius:10px;padding:9px;font-weight:700;font-size:.88rem}
.acoes{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:22px 0}.acoes a{background:#f3c331;color:#13312f;text-decoration:none;font-weight:800;border-radius:12px;padding:12px 16px}.acoes a.s{background:#fff;border:2px solid #0f4c4a;color:#0f4c4a}
.rel{margin-top:22px;font-size:.88rem;line-height:1.9}.rel a{color:#0f4c4a;margin-right:10px}footer{text-align:center;color:#789;font-size:.75rem;padding:0 16px 30px;line-height:1.5}"""


def pagina(termo, cat, itens, relacionados, agora):
    t = html.escape(termo)
    T = t[:1].upper() + t[1:]
    menor = min(itens, key=lambda x: x["p"])
    lojas = sorted({LOJA[x["m"]] for x in itens})
    cards = []
    for x in itens:
        info = []
        if x.get("r"): info.append(f"★ {x['r']:.1f}")
        if x.get("v"): info.append(f"{x['v']:,} vendidos".replace(",", "."))
        if x.get("d"): info.append(f"{x['d']}% off")
        de = f'<span class="de">{brl(x["o"])}</span>' if x.get("o") and x["o"] > x["p"] else ""
        cards.append(f'<div class="card"><span class="loja {x["m"]}">{LOJA[x["m"]]}</span><img loading="lazy" src="{html.escape(x["i"])}" alt="{html.escape(x["n"][:90])}">'
                     f'<div class="c"><div class="nm">{html.escape(x["n"])}</div><div><span class="pr">{brl(x["p"])}</span>{de}</div>'
                     f'<div class="info">{" · ".join(info)}</div><a class="btn" href="{html.escape(x["l"])}" target="_blank" rel="nofollow sponsored noopener">Ver na {LOJA[x["m"]]}</a></div></div>')
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{T} bem avaliados",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["n"][:140]} for i, x in enumerate(itens[:10])]}
    rel = "".join(f'<a href="/buscar/{slug(r)}/">{html.escape(r)}</a>' for r in relacionados)
    q = termo.replace(" ", "+")
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T} barato e bem avaliado: a partir de {brl(menor['p'])} | Achados do Garimpo</title>
<meta name="description" content="{T} com boa nota e preço baixo, comparando {', '.join(lojas)}. Menor preço hoje: {brl(menor['p'])}. Lista atualizada todo dia.">
<link rel="canonical" href="{BASE}/buscar/{slug(termo)}/"><link rel="icon" href="/links/logo.jpg"><link rel="manifest" href="/buscar/manifest.webmanifest"><meta name="theme-color" content="#0f4c4a">
<meta property="og:title" content="{T} barato e bem avaliado"><meta property="og:image" content="{html.escape(menor['i'])}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style></head><body>
<header><a href="/buscar/">← Buscador do Achados do Garimpo</a><h1>{T}: os bem avaliados com menor preço</h1>
<p>{len(itens)} opções de {t} em {', '.join(lojas)}, escolhidas pela nota dos compradores. Lista atualizada em {agora}.</p></header>
<main><div class="dest">💰 <b>Menor preço hoje:</b> {html.escape(menor['n'][:90])} por <b>{brl(menor['p'])}</b> na {LOJA[menor['m']]}.</div>
<div class="grade">{''.join(cards)}</div>
<div class="acoes"><a href="/buscar/?q={q}&amp;fonte=pagina">🔎 Buscar outro modelo</a><a class="s" href="/buscar/?q={q}&amp;fonte=pagina-alerta">🔔 Ativar aviso de novas ofertas</a><a class="s" href="https://ofertas.achadosdogarimpo.com.br/grupo/?fonte=buscador">📲 Grupo de ofertas no WhatsApp</a></div>
<div class="rel"><b>Também em {html.escape(cat)}:</b><br>{rel}</div></main>
<footer>Preços e estoque mudam rápido: confira na loja antes de comprar. Contém links de afiliado: se comprar por eles, o Achados do Garimpo ganha uma comissão.</footer></body></html>"""


def main():
    itens = carregar()
    agora = (datetime.now(timezone.utc) - timedelta(hours=3)).strftime("%d/%m/%Y")
    feitas = []
    for cat, termos in TEMAS.items():
        for termo in termos:
            lst = do_termo(itens, termo)
            pasta = BUSCAR / slug(termo)
            if len(lst) < 4:
                continue
            rel = [r for r in termos if r != termo][:12]
            pasta.mkdir(exist_ok=True)
            (pasta / "index.html").write_text(pagina(termo, cat, lst, rel, agora), encoding="utf-8")
            feitas.append((cat, termo))
    # índice com todas as buscas
    blocos = "".join(f"<h2 style='margin:18px 0 6px;font-size:1rem'>{html.escape(c)}</h2>" + "".join(
        f'<a href="/buscar/{slug(t)}/">{html.escape(t)}</a>' for cc, t in feitas if cc == c) for c in TEMAS)
    (BUSCAR / "todas").mkdir(exist_ok=True)
    (BUSCAR / "todas" / "index.html").write_text(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Todas as buscas de ofertas | Achados do Garimpo</title><meta name="description" content="Listas atualizadas de ofertas bem avaliadas: casa, cozinha, eletrônicos, beleza, moda, esporte e pet.">
<link rel="canonical" href="{BASE}/buscar/todas/"><link rel="icon" href="/links/logo.jpg"><style>{CSS}</style></head><body>
<header><a href="/buscar/">← Buscador do Achados do Garimpo</a><h1>Todas as listas de ofertas</h1><p>{len(feitas)} listas atualizadas todo dia.</p></header>
<main class="rel">{blocos}</main></body></html>""", encoding="utf-8")
    (BUSCAR / "paginas.json").write_text(json.dumps([slug(t) for _, t in feitas]), encoding="utf-8")
    print(f"{len(feitas)} páginas de busca geradas")


if __name__ == "__main__":
    main()
