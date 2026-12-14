"""
Caçador de Nichos (grátis, pela API oficial do YouTube)
  python bot/nichos.py            -> usa nichos.yaml (ou as variáveis do botão "Run workflow")
  python bot/nichos.py teste      -> gera o relatório com dados fictícios (sem API)

O que faz:
  1. NICHOS: para cada palavra-chave, acha vídeos que bombaram nos últimos dias,
     pega os canais por trás deles e fica só com os canais NOVOS (criados há pouco).
     Ordena pelos mais recentes (o nicho que está funcionando agora).
  2. CONCORRENTE: analisa um canal: mediana de views, vídeos que fugiram da média
     (outliers), palavras que se repetem nesses títulos, ritmo de postagem e
     canais parecidos.
  3. Monta um prompt pronto para pedir ao Claude títulos no padrão dos outliers.

Resultado: docs/nichos/index.html (ofertas.achadosdogarimpo.com.br/nichos/, fora do Google)
           data/nichos.json (histórico, para marcar canais NOVOS na lista)
Precisa do segredo YOUTUBE_API_KEY (Google Cloud → APIs → YouTube Data API v3 → Credenciais).
"""
import html
import json
import os
import re
import statistics
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
import yaml

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "docs" / "nichos" / "index.html"
HIST = RAIZ / "data" / "nichos.json"
API = "https://www.googleapis.com/youtube/v3/"
CHAVE = os.environ.get("YOUTUBE_API_KEY", "").strip()
gasto = {"unidades": 0}
CUSTO = {"search": 100}

STOP = set("""a o e é de da do das dos em no na nos nas um uma uns umas para pra por com sem que se
não nao mais menos muito como quando onde qual quem isso isto esse essa este esta seu sua seus suas
ao aos à às ou já ja foi ser ter tem vai vou eu você voce ele ela eles elas nós nos me te lhe the of
and to in on for is are was with this that you your how why what from at by it be an as my i we
vs x | - — – ? ! . , : ; ( ) [ ] # shorts short video vídeo""".split())


# ---------------------------------------------------------------- API
def api(recurso, **params):
    if not CHAVE:
        raise SystemExit("Falta o segredo YOUTUBE_API_KEY.")
    params["key"] = CHAVE
    for tentativa in range(3):
        r = requests.get(API + recurso, params=params, timeout=30)
        if r.status_code == 200:
            gasto["unidades"] += CUSTO.get(recurso, 1)
            return r.json()
        msg = r.text[:300]
        if "quotaExceeded" in msg:
            raise CotaEsgotada()
        if r.status_code >= 500:
            time.sleep(2 * (tentativa + 1))
            continue
        raise RuntimeError(f"YouTube API {r.status_code}: {msg}")
    raise RuntimeError("YouTube API não respondeu.")


class CotaEsgotada(Exception):
    pass


def em_lotes(ids, n=50):
    ids = list(dict.fromkeys(i for i in ids if i))
    for i in range(0, len(ids), n):
        yield ids[i:i + n]


def segundos(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def data(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00"))


AGORA = datetime.now(timezone.utc)


# ---------------------------------------------------------------- canais e vídeos
def dados_canais(ids):
    out = {}
    for lote in em_lotes(ids):
        for c in api("channels", part="snippet,statistics,contentDetails", id=",".join(lote),
                     maxResults=50).get("items", []):
            st = c.get("statistics", {})
            out[c["id"]] = {
                "id": c["id"],
                "nome": c["snippet"]["title"],
                "handle": c["snippet"].get("customUrl", ""),
                "criado": c["snippet"]["publishedAt"],
                "pais": c["snippet"].get("country", ""),
                "foto": c["snippet"].get("thumbnails", {}).get("default", {}).get("url", ""),
                "inscritos": int(st.get("subscriberCount", 0) or 0),
                "views": int(st.get("viewCount", 0) or 0),
                "n_videos": int(st.get("videoCount", 0) or 0),
                "uploads": c.get("contentDetails", {}).get("relatedPlaylists", {}).get("uploads", ""),
            }
    return out


def dados_videos(ids):
    out = []
    for lote in em_lotes(ids):
        for v in api("videos", part="snippet,statistics,contentDetails", id=",".join(lote),
                     maxResults=50).get("items", []):
            st = v.get("statistics", {})
            out.append({
                "id": v["id"],
                "titulo": v["snippet"]["title"],
                "canal": v["snippet"]["channelId"],
                "publicado": v["snippet"]["publishedAt"],
                "views": int(st.get("viewCount", 0) or 0),
                "likes": int(st.get("likeCount", 0) or 0),
                "comentarios": int(st.get("commentCount", 0) or 0),
                "seg": segundos(v.get("contentDetails", {}).get("duration")),
                "capa": v["snippet"].get("thumbnails", {}).get("medium", {}).get("url", ""),
            })
    return out


def ultimos_videos(playlist, n=30):
    if not playlist:
        return []
    ids, token = [], None
    while len(ids) < n:
        r = api("playlistItems", part="contentDetails", playlistId=playlist,
                maxResults=min(50, n - len(ids)), **({"pageToken": token} if token else {}))
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        token = r.get("nextPageToken")
        if not token:
            break
    vids = dados_videos(ids)
    vids.sort(key=lambda v: v["publicado"], reverse=True)
    return vids


def analisar(canal, vids, multiplo=3.0):
    """Mediana, outliers e ritmo de um canal."""
    canal = dict(canal)
    views = [v["views"] for v in vids] or [0]
    med = statistics.median(views)
    for v in vids:
        v["x"] = round(v["views"] / med, 1) if med else 0
    outs = sorted([v for v in vids if med and v["x"] >= multiplo], key=lambda v: -v["x"])
    datas = sorted(data(v["publicado"]) for v in vids)
    semanas = max((datas[-1] - datas[0]).days / 7, 1) if len(datas) > 1 else 1
    curtos = sum(1 for v in vids if v["seg"] <= 180)
    canal.update({
        "mediana": int(med),
        "media": int(statistics.mean(views)),
        "outliers": outs[:6],
        "por_semana": round(len(vids) / semanas, 1) if len(vids) > 1 else len(vids),
        "pct_shorts": round(100 * curtos / len(vids)) if vids else 0,
        "dur_media_min": round(statistics.mean([v["seg"] for v in vids]) / 60, 1) if vids else 0,
        "dias": (AGORA - data(canal["criado"])).days,
        "videos": vids,
    })
    canal["palavras"] = palavras_que_bombam(vids, outs)
    return canal


def palavras_que_bombam(vids, outs):
    def toks(t):
        return [w for w in re.findall(r"[\wÀ-ÿ']+", t.lower()) if w not in STOP and len(w) > 2]
    if not outs:
        return []
    fora = Counter(w for v in vids if v not in outs for w in set(toks(v["titulo"])))
    dentro = Counter(w for v in outs for w in set(toks(v["titulo"])))
    n_fora = max(len(vids) - len(outs), 1)
    pont = {w: c / len(outs) - fora[w] / n_fora for w, c in dentro.items() if c >= 1}
    return [w for w, p in sorted(pont.items(), key=lambda x: -x[1]) if p > 0][:8]


# ---------------------------------------------------------------- modos
CATEGORIAS = {"1": "Filmes e animação", "2": "Carros", "10": "Música", "15": "Animais", "17": "Esportes",
              "19": "Viagens", "20": "Games", "22": "Pessoas e blogs", "23": "Comédia", "24": "Entretenimento",
              "25": "Notícias", "26": "Dicas e estilo", "27": "Educação", "28": "Ciência e tecnologia"}


def buscar_nicho(palavra, cfg, categoria=None, regiao=None, idioma=None):
    p = dict(part="snippet", type="video", order="viewCount", maxResults=50,
             publishedAfter=(AGORA - timedelta(days=int(cfg["dias_busca"]))).strftime("%Y-%m-%dT%H:%M:%SZ"),
             relevanceLanguage=idioma or cfg["idioma"], regionCode=regiao or cfg["regiao"])
    if palavra:
        p["q"] = palavra
    if categoria:
        p["videoCategoryId"] = categoria
    if cfg["formato"] == "shorts":
        p["videoDuration"] = "short"
    elif cfg["formato"] == "longo":
        p["videoDuration"] = "medium"
    achados = api("search", **p).get("items", [])
    vids = {v["id"]: v for v in dados_videos([i["id"]["videoId"] for i in achados])}
    bons = [v for v in vids.values() if v["views"] >= int(cfg["views_min"])]
    canais = dados_canais({v["canal"] for v in bons})
    limite = AGORA - timedelta(days=30 * float(cfg["idade_max_meses"]))
    novos = [c for c in canais.values() if data(c["criado"]) >= limite]
    novos.sort(key=lambda c: c["criado"], reverse=True)
    res = []
    for c in novos[: int(cfg["max_canais"])]:
        gatilho = max((v for v in bons if v["canal"] == c["id"]), key=lambda v: v["views"])
        a = analisar(c, ultimos_videos(c["uploads"], 20))
        a["gatilho"] = gatilho
        a["views_dia"] = int(a["views"] / max(a["dias"], 1))
        a["origem"] = palavra or CATEGORIAS.get(categoria, "")
        a["regiao_busca"] = regiao or cfg["regiao"]
        a.pop("videos")
        res.append(a)
    return res


def resolver_canal(ref):
    ref = ref.strip()
    m = re.search(r"(UC[\w-]{22})", ref)
    if m:
        return m.group(1)
    m = re.search(r"@([\w.\-]+)", ref)
    if m:
        r = api("channels", part="id", forHandle="@" + m.group(1)).get("items", [])
        if r:
            return r[0]["id"]
    r = api("search", part="snippet", q=ref, type="channel", maxResults=1).get("items", [])
    return r[0]["id"]["channelId"] if r else None


def analisar_concorrente(ref, cfg):
    cid = resolver_canal(ref)
    if not cid:
        return None
    c = dados_canais([cid]).get(cid)
    if not c:
        return None
    a = analisar(c, ultimos_videos(c["uploads"], 50))
    # canais parecidos: busca de canais com as palavras que mais bombam
    termos = " ".join(a["palavras"][:3]) or c["nome"]
    achados = api("search", part="snippet", q=termos, type="channel", maxResults=15,
                  relevanceLanguage=cfg["idioma"], regionCode=cfg["regiao"]).get("items", [])
    ids = [i["id"]["channelId"] for i in achados if i["id"]["channelId"] != cid]
    viz = sorted(dados_canais(ids).values(), key=lambda x: -x["views"])
    a["parecidos"] = [dict(v, dias=(AGORA - data(v["criado"])).days) for v in viz[:12]]
    a["termos_parecidos"] = termos
    a["prompt"] = prompt_titulos(a)
    return a


def prompt_titulos(a):
    linhas = "\n".join(f'- "{v["titulo"]}" ({v["views"]:,} views, {v["x"]}x a mediana)'.replace(",", ".")
                       for v in a["outliers"][:5])
    return (f"Estes são os vídeos que mais fugiram da média no canal {a['nome']} "
            f"(mediana de {a['mediana']:,} views):\n{linhas}\n\n".replace(",", ".") +
            "1) Diga em 3 linhas o padrão em comum entre esses títulos (tema, palavra, emoção, promessa).\n"
            "2) Escreva 10 títulos novos, em português, que sigam esse padrão sem copiar nenhum.\n"
            "3) Marque os 3 melhores e diga por quê, comparando com os outliers acima.\n"
            "4) Para o melhor, descreva a capa (texto curto + imagem principal).")


# ---------------------------------------------------------------- relatório
def esc(x):
    return html.escape(str(x), quote=True)


def n(v):
    v = int(v)
    if v >= 1_000_000:
        return f"{v / 1_000_000:.1f} mi".replace(".", ",")
    if v >= 1_000:
        return f"{v / 1_000:.1f} mil".replace(".", ",")
    return str(v)


def idade(d):
    return f"{d} dias" if d < 60 else f"{d // 30} meses"


def link_canal(c):
    url = f"https://www.youtube.com/{c['handle']}" if c.get("handle") else f"https://www.youtube.com/channel/{c['id']}"
    return f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(c["nome"])}</a>'


def link_video(v):
    return f'<a href="https://www.youtube.com/watch?v={esc(v["id"])}" target="_blank" rel="noopener">{esc(v["titulo"])}</a>'


def cartao_canal(c, vistos):
    novo = '<span class="tag">novo</span>' if c["id"] not in vistos else ""
    outs = "".join(f"<li>{link_video(v)} <b>{n(v['views'])}</b> · {v['x']}x</li>" for v in c["outliers"][:3])
    pal = " ".join(f"<code>{esc(w)}</code>" for w in c["palavras"][:6])
    g = c["gatilho"]
    return f"""<article class="card">
<h3>{link_canal(c)} {novo}</h3>
<p class="meta">criado há {idade(c['dias'])} · {n(c['inscritos'])} inscritos · {c['n_videos']} vídeos ·
{c['por_semana']} por semana · {c['pct_shorts']}% Shorts · {c['dur_media_min']} min em média</p>
<div class="nums"><div><b>{n(c['mediana'])}</b><span>mediana de views</span></div>
<div><b>{n(g['views'])}</b><span>vídeo que achou o canal</span></div>
<div><b>{len(c['outliers'])}</b><span>outliers (3x+)</span></div></div>
<p class="g">Achado por: {link_video(g)}</p>
{f'<p class="lbl">Vídeos que fugiram da média</p><ul>{outs}</ul>' if outs else ''}
{f'<p class="lbl">Palavras que bombam</p><p>{pal}</p>' if pal else ''}
</article>"""


def formato(seg):
    return "Short" if seg <= 180 else f"{seg // 60} min"


def bloco_concorrente(a):
    vids = "".join(
        f"<tr><td>{link_video(v)}</td><td>{n(v['views'])}</td><td>{v['x']}x</td>"
        f"<td>{formato(v['seg'])}</td>"
        f"<td>{v['publicado'][:10]}</td></tr>" for v in a["outliers"]) or "<tr><td colspan=5>Nenhum vídeo 3x acima da mediana nos últimos 50.</td></tr>"
    viz = "".join(f"<li>{link_canal(v)} · {n(v['inscritos'])} inscritos · {n(v['views'])} views · criado há {idade(v['dias'])}</li>"
                  for v in a["parecidos"])
    pal = " ".join(f"<code>{esc(w)}</code>" for w in a["palavras"])
    return f"""<section class="conc">
<h2>Concorrente: {link_canal(a)}</h2>
<p class="meta">{n(a['inscritos'])} inscritos · criado há {idade(a['dias'])} · mediana {n(a['mediana'])} views ·
{a['por_semana']} vídeos por semana · {a['pct_shorts']}% Shorts · {a['dur_media_min']} min em média</p>
<h3>Vídeos que fugiram da média (últimos 50)</h3>
<div class="scroll"><table class="stack"><thead><tr><th>Título</th><th>Views</th><th>vs mediana</th><th>Formato</th><th>Data</th></tr></thead>
<tbody>{vids}</tbody></table></div>
<h3>Palavras que aparecem nos outliers e não nos outros</h3><p>{pal or '—'}</p>
<h3>Prompt pronto para o Claude (títulos no padrão)</h3>
<pre id="p-{esc(a['id'])}">{esc(a['prompt'])}</pre>
<button class="copiar" data-alvo="p-{esc(a['id'])}">Copiar prompt</button>
<h3>Canais parecidos <small>(busca: {esc(a['termos_parecidos'])})</small></h3><ul>{viz or '<li>—</li>'}</ul>
</section>"""


def bloco_ranking(rank, vistos):
    if not rank:
        return ""
    linhas = "".join(
        f"<tr><td>{i}</td><td>{link_canal(c)}{' <span class=tag>novo</span>' if c['id'] not in vistos else ''}</td>"
        f"<td>{esc(c['origem'])} · {esc(c['regiao_busca'])}</td><td>{n(c['views_dia'])}</td><td>{n(c['mediana'])}</td>"
        f"<td>{idade(c['dias'])}</td><td>{c['por_semana']}</td><td>{c['pct_shorts']}%</td></tr>"
        for i, c in enumerate(rank[:40], 1))
    return f"""<section><h2>Ranking geral por métricas <small>todas as categorias · canais de até {''}3 meses</small></h2>
<div class="scroll"><table class="stack"><thead><tr><th>#</th><th>Canal</th><th>Achado em</th><th>Views por dia de vida</th>
<th>Mediana</th><th>Idade</th><th>Vídeos/sem</th><th>Shorts</th></tr></thead><tbody>{linhas}</tbody></table></div></section>"""


def gerar_html(cfg, nichos, concs, vistos, aviso="", rank=None):
    quando = (AGORA - timedelta(hours=3)).strftime("%d/%m/%Y %H:%M")
    secs = []
    for palavra, canais in nichos:
        corpo = "".join(cartao_canal(c, vistos) for c in canais) or \
            '<p class="vazio">Nenhum canal novo com vídeo acima do mínimo nesse período.</p>'
        secs.append(f'<section><h2>“{esc(palavra)}” <small>{len(canais)} canais novos</small></h2><div class="grid">{corpo}</div></section>')
    filtros = (f"canais criados há até {cfg['idade_max_meses']} meses · vídeo com {n(cfg['views_min'])}+ views "
               f"nos últimos {cfg['dias_busca']} dias · idioma {cfg['idioma']} · {cfg['regiao']} · formato {cfg['formato']}")
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Caçador de Nichos</title>
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#10191e);--ink:light-dark(#121212,#eef2f4);--mut:light-dark(#555,#a8b4ba);--pan:light-dark(#e3ecf0,#1b2a31);--red:#e3120b;--sl:light-dark(#2e6f8e,#7fb6d1)}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}}
header,main{{max-width:1240px;margin:auto;padding:16px}}header{{border-top:6px solid var(--red)}}
h1{{font-size:36px;line-height:1.05;margin:8px 0}}h2{{font-size:24px;margin:32px 0 12px;border-bottom:1px solid var(--pan);padding-bottom:6px}}
h2 small,h3 small,.meta,.g,.vazio{{color:var(--mut);font-size:14px;font-weight:400}}a{{color:var(--sl)}}
.grid{{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr))}}
.card,.conc{{background:var(--pan);padding:14px 16px;border-radius:6px}}.card h3{{margin:0 0 4px;font-size:18px}}
.nums{{display:flex;gap:18px;flex-wrap:wrap;margin:8px 0}}.nums b{{display:block;font-size:22px}}.nums span{{font-size:13px;color:var(--mut)}}
.lbl{{font-size:13px;font-weight:600;margin:10px 0 2px}}ul{{margin:4px 0;padding-left:18px}}li{{margin:3px 0;font-size:15px}}
.tag{{background:var(--red);color:#fff;font-size:12px;padding:1px 7px;border-radius:9px;vertical-align:middle}}
code{{background:var(--bg);padding:1px 6px;border-radius:4px;font-size:13px}}pre{{white-space:pre-wrap;background:var(--bg);padding:10px;font-size:14px;overflow-x:auto}}
table{{width:100%;border-collapse:collapse}}td,th{{text-align:left;padding:6px;border-bottom:1px solid var(--bg);font-size:14px}}
button{{font:inherit;padding:10px 16px;min-height:44px;border:0;background:var(--red);color:#fff;border-radius:6px;cursor:pointer}}
.aviso{{background:#ffe600;color:#121212;padding:10px 14px;border-radius:6px}}.scroll{{overflow-x:auto}}
@media(max-width:600px){{.stack thead{{display:none}}.stack tr{{display:grid;padding:8px 0}}.stack td{{border:0;padding:2px 0}}}}
</style></head><body>
<header><h1>Caçador de Nichos</h1>
<p class="meta">Atualizado em {quando} · {filtros} · cota usada: {gasto['unidades']} de 10.000</p>
{f'<p class="aviso">{esc(aviso)}</p>' if aviso else ''}
<p class="meta">“novo” = canal que não apareceu na busca anterior. Mediana = views do vídeo típico do canal; outlier = vídeo com 3x ou mais a mediana.</p></header>
<main>{bloco_ranking(rank or [], vistos)}{''.join(bloco_concorrente(a) for a in concs)}{''.join(secs)}</main>
<script>{{for(const b of document.querySelectorAll('.copiar'))b.onclick=async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.alvo).textContent);b.textContent='Copiado'}}catch(e){{b.textContent='Selecione e copie'}}}}}}</script>
</body></html>"""


# ---------------------------------------------------------------- execução
def config():
    cfg = yaml.safe_load((RAIZ / "nichos.yaml").read_text(encoding="utf-8"))
    env = {k: os.environ.get("NICHO_" + k.upper(), "").strip() for k in
           ("palavras", "concorrentes", "idioma", "regiao", "formato", "idade_max_meses", "views_min", "dias_busca")}
    for k, v in env.items():
        if v:
            cfg[k] = [x.strip() for x in v.split(",") if x.strip()] if k in ("palavras", "concorrentes") else v
    # botão só com concorrente: não refaz a busca de nichos inteira
    if env["concorrentes"] and not env["palavras"]:
        cfg["palavras"] = []
    return cfg


def ficticio():
    hoje = AGORA.strftime("%Y-%m-%dT%H:%M:%SZ")
    v = lambda i, t, views, x: {"id": f"x{i}", "titulo": t, "views": views, "x": x, "seg": 600, "publicado": hoje}
    c = {"id": "UCteste", "nome": "Canal Exemplo", "handle": "@exemplo", "criado": hoje, "inscritos": 4200,
         "views": 900000, "n_videos": 38, "mediana": 3100, "media": 9000, "por_semana": 7.0, "pct_shorts": 0,
         "dur_media_min": 9.5, "dias": 41, "palavras": ["segredo", "proibido", "ninguém"],
         "outliers": [v(1, "O segredo que ninguém te contou", 210000, 67.7)],
         "gatilho": v(1, "O segredo que ninguém te contou", 210000, 67.7)}
    a = dict(c, parecidos=[dict(c, nome="Outro Canal", dias=80)], termos_parecidos="segredo proibido")
    a["prompt"] = prompt_titulos(a)
    return [("curiosidades (dados fictícios)", [c])], [a]


def main():
    cfg = config()
    hist = json.loads(HIST.read_text(encoding="utf-8")) if HIST.exists() else {"vistos": []}
    vistos = set(hist.get("vistos", []))
    if sys.argv[1:] == ["teste"]:
        nichos, concs = ficticio()
        SAIDA.parent.mkdir(parents=True, exist_ok=True)
        SAIDA.write_text(gerar_html(cfg, nichos, concs, vistos, "Dados fictícios de teste."), encoding="utf-8")
        print("ok (teste)", SAIDA)
        return
    nichos, concs, aviso, explorados = [], [], "", []
    try:
        for ref in cfg.get("concorrentes") or []:
            a = analisar_concorrente(ref, cfg)
            if a:
                a.pop("videos", None)
                concs.append(a)
                print("concorrente:", a["nome"], len(a["outliers"]), "outliers")
            else:
                print("canal não encontrado:", ref)
        for p in cfg.get("palavras") or []:
            res = buscar_nicho(p, cfg)
            nichos.append((p, res))
            print(f"{p}: {len(res)} canais novos")
        exp = cfg.get("explorar") or {}
        if exp.get("ligado") and not os.environ.get("NICHO_CONCORRENTES"):
            for reg in exp.get("regioes", []):
                for cat in exp.get("categorias", list(CATEGORIAS)):
                    res = buscar_nicho("", dict(cfg, max_canais=exp.get("max_canais", 8)), str(cat), reg["regiao"], reg["idioma"])
                    explorados.extend(res)
                    print(f"explorar {reg['regiao']} {CATEGORIAS.get(str(cat))}: {len(res)}")
    except CotaEsgotada:
        aviso = "A cota diária grátis do YouTube acabou no meio da busca; o resto entra amanhã."
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    unicos = {}
    for c in explorados + [c for _, cs in nichos for c in cs]:
        if c["id"] not in unicos or c["views_dia"] > unicos[c["id"]]["views_dia"]:
            unicos[c["id"]] = c
    rank = sorted(unicos.values(), key=lambda c: -c["views_dia"])
    SAIDA.write_text(gerar_html(cfg, nichos, concs, vistos, aviso, rank), encoding="utf-8")
    novos = set(unicos)
    HIST.parent.mkdir(parents=True, exist_ok=True)
    HIST.write_text(json.dumps({
        "atualizado": AGORA.isoformat(), "vistos": sorted(vistos | novos),
        "ultima": {p: [{"id": c["id"], "nome": c["nome"], "mediana": c["mediana"], "dias": c["dias"]} for c in cs]
                   for p, cs in nichos},
        "ranking": [{k: c[k] for k in ("id", "nome", "handle", "origem", "regiao_busca", "views_dia", "mediana", "dias",
                                       "inscritos", "n_videos", "por_semana", "pct_shorts", "dur_media_min", "palavras")}
                    | {"outliers": [{"titulo": v["titulo"], "views": v["views"], "x": v["x"]} for v in c["outliers"][:3]],
                       "gatilho": {"id": c["gatilho"]["id"], "titulo": c["gatilho"]["titulo"], "views": c["gatilho"]["views"]}}
                    for c in rank[:60]],
        "concorrentes": [{"id": a["id"], "nome": a["nome"], "mediana": a["mediana"],
                          "outliers": [{"titulo": v["titulo"], "views": v["views"], "x": v["x"]} for v in a["outliers"]],
                          "palavras": a["palavras"]} for a in concs],
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print("cota usada:", gasto["unidades"])


if __name__ == "__main__":
    main()
