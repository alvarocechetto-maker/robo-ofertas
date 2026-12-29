"""
Robô Achados do Garimpo
  python bot/main.py preparar   -> busca ofertas, gera arte e atualiza a página
  python bot/main.py publicar   -> posta no Instagram o que foi preparado
  python bot/main.py teste      -> simula tudo com produtos fictícios (sem APIs)
"""
import json
import random
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import requests
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import convite  # noqa: E402
import divulgar  # noqa: E402
import grupos_facebook  # noqa: E402
import imagem  # noqa: E402
import reel  # noqa: E402
import pagina  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data" / "estado.json"
PENDENTE = RAIZ / "data" / "pendente.json"
PENDENTE_TT = RAIZ / "data" / "pendente_tiktok.json"
DOCS = RAIZ / "docs"
MAX_NA_PAGINA = 60


def carregar_cfg():
    return yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))


def carregar_estado():
    if DADOS.exists():
        return json.loads(DADOS.read_text(encoding="utf-8"))
    return {"proximo_codigo": 1, "ofertas": []}


def salvar(caminho: Path, obj):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def passa_filtro(o, cfg):
    return (
        o["link"] and o["imagem"]
        and o["desconto"] >= cfg["desconto_minimo"]
        and o["desconto"] <= cfg.get("desconto_maximo", 100)
        and o["nota"] >= cfg["nota_minima"]
        and o["vendas"] >= cfg["vendas_minimas"]
        and (not cfg["preco_maximo"] or o["preco"] <= cfg["preco_maximo"])
    )


def recentes(estado, dias):
    limite = datetime.now() - timedelta(days=dias)
    return {o["id"] for o in estado["ofertas"] if datetime.fromisoformat(o["data"]) > limite}


def deve_reel(cfg) -> bool:
    """Reels só em alguns horários (config 'reel_horas', horário de Brasília) ou se forçado."""
    if os.environ.get("FORCAR_REEL", "").lower() in ("1", "true"):
        return True
    hora_brt = (datetime.utcnow() - timedelta(hours=3)).hour
    # o GitHub costuma atrasar as rodadas em 1-2 h: vale a janela de 3 h depois do horário
    return any(h <= hora_brt < h + 3 for h in cfg.get("reel_horas", []))


def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


GANCHOS = [
    "🔥 ACHADO DO DIA", "😱 OLHA ESSE PREÇO", "⚡ CORRE QUE ACABA", "💎 GARIMPEI PRA VOCÊ",
    "🤑 PREÇO DE QUEIMA", "🚨 ALERTA DE OFERTA", "👀 VOCÊ PRECISA VER ISSO",
]


def hashtags(cfg, tema=None):
    """Mistura fixas + do tema + algumas sorteadas (evita repetir sempre as mesmas)."""
    if "hashtags_base" not in cfg:
        return cfg.get("hashtags", "")
    tags = list(cfg["hashtags_base"])
    tags += (cfg.get("hashtags_por_tema") or {}).get(tema, [])
    extras = [t for t in cfg.get("hashtags_extra", []) if t not in tags]
    tags += random.sample(extras, min(cfg.get("hashtags_sorteadas", 4), len(extras)))
    vistos = []
    for t in tags:
        if t not in vistos:
            vistos.append(t)
    return " ".join(vistos[:cfg.get("hashtags_max", 5)])


# Convite para o grupo em toda legenda (regra do dono de 18/12/2026). No Instagram o link não é clicável:
# a palavra GRUPO no direct aciona a resposta automática. No TikTok, o endereço curto /zap conta a origem.
CONVITE_IG = "📲 Quer achados assim todo dia? Mande GRUPO no direct: o grupo do WhatsApp é grátis."


def convite_busca(cfg):
    """29/12/2026, pedido do dono: destacar o Buscar Produtos. /busca abre o buscador e conta a origem."""
    return f"🔎 Procurando outro produto? Use o Buscar Produtos, grátis: {cfg['pagina_links'].rstrip('/').replace('https://', '')}/busca"


def convite_tiktok(cfg):
    return f"📲 Grupo grátis de ofertas no WhatsApp: {cfg['pagina_links'].rstrip('/').replace('https://', '')}/zap"


def legenda(o, cfg):
    de = f"De {reais(o['preco_original'])} por " if o.get("preco_original") else "Por "
    return (
        f"{random.choice(GANCHOS)}\n"
        f"{o['nome']}\n\n"
        f"💰 {de}{reais(o['preco'])}"
        + (f" ({o['desconto']}% OFF)" if o["desconto"] else "") + "\n"
        f"⭐ Nota {o['nota']:.1f} · {o['vendas']}+ vendidos\n\n"
        f"💬 Mande PROMO no direct e receba o link na hora!\n"
        f"{CONVITE_IG}\n"
        f"{convite_busca(cfg)}\n"
        f"🛒 Link direto: {cfg['pagina_links'].rstrip('/').replace('https://', '')}/{o['codigo']}\n"
        f"⚠️ Preço e estoque podem mudar a qualquer momento.\n\n"
        f"{hashtags(cfg, o.get('tema'))}"
    )


def mil(n):
    """12345 -> '12 mil+'; 850 -> '850+'."""
    return f"{n // 1000} mil+" if n >= 1000 else f"{n}+"


def legenda_tiktok(o, cfg):
    """TikTok não tem link clicável na legenda: a pessoa digita o endereço curto ou usa o link do perfil."""
    site = cfg["pagina_links"].rstrip("/").replace("https://", "")
    de = f"De {reais(o['preco_original'])} por " if o.get("preco_original") else "Por "
    tags = " ".join(t for t in hashtags(cfg, o.get("tema")).split()[:6])
    return (
        f"{random.choice(GANCHOS)} {o['nome'][:80]}\n"
        f"💰 {de}{reais(o['preco'])}" + (f" ({o['desconto']}% OFF)" if o["desconto"] else "") + "\n"
        f"🔥 {mil(o['vendas'])} vendidos · ⭐ {o['nota']:.1f}\n"
        f"🛒 Link direto: {site}/{o['codigo']}\n"
        f"{convite_tiktok(cfg)}\n"
        f"⚠️ Preço pode mudar. {tags}"
    )


def hoje_brt() -> str:
    return (datetime.utcnow() - timedelta(hours=3)).date().isoformat()


def deve_carrossel(cfg, estado) -> bool:
    if os.environ.get("FORCAR_CARROSSEL", "").lower() in ("1", "true"):
        return True
    hora_brt = (datetime.utcnow() - timedelta(hours=3)).hour
    # a rodada das 21h às vezes começa só perto das 23h: vale qualquer hora a partir do horário
    return hora_brt >= cfg.get("carrossel_hora", 99) and estado.get("ultimo_carrossel") != hoje_brt()


def preparar_carrossel(cfg, estado, fotos=None):
    """Carrossel diário "TOP N ACHADOS DO DIA" com as ofertas das últimas 24 h."""
    limite = datetime.now() - timedelta(hours=24)
    ofertas = [o for o in estado["ofertas"]
               if datetime.fromisoformat(o["data"]) > limite
               and (DOCS / "img" / f"{o['codigo']}.jpg").exists()][: cfg.get("carrossel_itens", 5)]
    if len(ofertas) < 3:
        print(f"Carrossel: só {len(ofertas)} ofertas nas últimas 24 h (mínimo 3); fica para amanhã.")
        return None
    ofertas.sort(key=lambda o: o["desconto"], reverse=True)
    marca = datetime.now().strftime("%Y%m%d%H%M")
    pasta = DOCS / "carrossel"
    lista_fotos = [fotos(o) for o in ofertas] if fotos else None
    imagem.gerar_capa_carrossel(ofertas, cfg["nome_loja"], pasta / f"{marca}_capa.jpg", lista_fotos)
    imagem.gerar_fim_carrossel(len(ofertas), pasta / f"{marca}_fim.jpg")
    # guarda só os 3 carrosséis mais recentes
    marcas = sorted({f.name.split("_")[0] for f in pasta.glob("*.jpg")})
    for velha in marcas[:-3]:
        for f in pasta.glob(f"{velha}_*.jpg"):
            f.unlink()
    numeros = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣"]
    site = cfg["pagina_links"].rstrip("/").replace("https://", "")
    linhas = []
    for n, o in enumerate(ofertas):
        nome = o["nome"] if len(o["nome"]) <= 48 else o["nome"][:47].rstrip() + "…"
        linhas.append(f"{numeros[n]} {nome}\n     {reais(o['preco'])} ({o['desconto']}% OFF)\n     👉 {site}/{o['codigo']}")
    leg = (
        f"🏆 TOP {len(ofertas)} ACHADOS DO DIA\n"
        f"Arraste para o lado e veja tudo 👉\n\n"
        + "\n".join(linhas) + "\n\n"
        f"💬 Mande PROMO no direct e receba os links!\n"
        f"{CONVITE_IG}\n"
        f"🛒 Toque ou digite o endereço de cada oferta para abrir direto na Shopee.\n"
        f"📌 Salve este post e envie para quem vai gostar.\n"
        f"⚠️ Preço e estoque podem mudar a qualquer momento.\n\n"
        f"{hashtags(cfg, ofertas[0].get('tema'))}"
    )
    estado["ultimo_carrossel"] = hoje_brt()
    print(f"Carrossel preparado com {len(ofertas)} ofertas.")
    leg_tt = (
        f"Top {len(ofertas)} achados de hoje 👉 arraste\n\n"
        + "\n".join(f"{reais(o['preco'])} ({o['desconto']}% OFF) 👉 {site}/{o['codigo']}" for o in ofertas)
        + f"\n\n🛒 Digite o endereço da oferta para abrir direto na Shopee.\n{convite_tiktok(cfg)}\n"
        f"⚠️ Preço pode mudar. #achadosshopee #achadinhos #ofertasdodia #shopeebrasil"
    )
    return {
        "titulo_tiktok": f"TOP {len(ofertas)} ACHADOS DO DIA 🔥",
        "legenda_tiktok": leg_tt,
        "tipo": "carrossel",
        "imagens": [f"carrossel/{marca}_capa.jpg"] + [f"img/{o['codigo']}.jpg" for o in ofertas]
                   + [f"carrossel/{marca}_fim.jpg"],
        "legenda": leg,
    }


def escolher_ofertas(cfg, estado, buscar):
    ja = recentes(estado, cfg["dias_sem_repetir"])
    palavras = cfg["palavras_chave"][:]
    random.shuffle(palavras)
    # mescla segmentos: temas já usados hoje vão para o fim da fila
    hoje = (datetime.utcnow() - timedelta(hours=3)).date().isoformat()
    usados_hoje = {o.get("tema") for o in estado["ofertas"] if str(o.get("data", "")).startswith(hoje)}
    palavras.sort(key=lambda p: p in usados_hoje)
    escolhidas = []
    erros = []
    # 11/12/2026: em vez de postar o 1º tema que achar, compara os campeões de vendas de
    # vários temas e posta o MAIS VENDIDO (o que já é viral/comprado em massa)
    campeoes = []
    n_temas = cfg.get("temas_por_rodada", 1) * cfg["posts_por_rodada"]
    for p in palavras:
        try:
            candidatos = [o for o in buscar(p) if passa_filtro(o, cfg) and o["id"] not in ja]
            loja = (cfg.get("lojas_por_tema") or {}).get(p)
            if loja:  # tema de marca: só a loja oficial
                candidatos = [o for o in candidatos if o.get("loja", "").strip().lower() == loja.strip().lower()]
        except Exception as e:  # uma palavra com erro não derruba a rodada
            print(f"Falha ao buscar '{p}': {e}")
            erros.append(str(e))
            continue
        candidatos.sort(key=lambda o: o["vendas"] * o["nota"], reverse=True)  # mais vendidos primeiro
        if candidatos:
            candidatos[0]["tema"] = p
            campeoes.append(candidatos[0])
        if len(campeoes) >= n_temas:
            break
    campeoes.sort(key=lambda o: o["vendas"] * o["nota"], reverse=True)
    for o in campeoes:
        if o["id"] not in ja:
            escolhidas.append(o)
            ja.add(o["id"])
        if len(escolhidas) >= cfg["posts_por_rodada"]:
            break
    # se TODAS as buscas falharam, é problema de credencial/API: deixa a execução ficar vermelha
    if erros and not escolhidas and len(erros) == len(palavras):
        raise RuntimeError(f"Todas as buscas na Shopee falharam. Primeiro erro: {erros[0]}")
    return escolhidas


def preparar(buscar, fotos=None):
    cfg, estado = carregar_cfg(), carregar_estado()
    # Rodada agendada de reserva: se já saiu oferta há menos de 80 min, não posta de novo
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and estado["ofertas"]:
        ultima = max(datetime.fromisoformat(o["data"]) for o in estado["ofertas"])
        if datetime.now() - ultima < timedelta(minutes=80):
            print(f"Já houve oferta às {ultima:%H:%M} (UTC); esta rodada de reserva não posta.")
            salvar(PENDENTE, [])
            return
    novas = escolher_ofertas(cfg, estado, buscar)
    pend = []
    for o in novas:
        o["codigo"] = estado["proximo_codigo"]
        estado["proximo_codigo"] += 1
        o["data"] = datetime.now().isoformat(timespec="seconds")
        foto = fotos(o) if fotos else None
        imagem.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "img" / f"{o['codigo']}.jpg", foto)
        foto = foto or imagem.baixar_foto(o["imagem"])
        reel.story_foto(o, o["codigo"], DOCS / "img" / f"{o['codigo']}_story.jpg", foto)
        com_story = False
        try:  # 25/12/2026: story em vídeo, com voz e legenda; a imagem acima fica de reserva
            reel.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "stories" / "ofertas" / f"{o['codigo']}.mp4", foto, chamada="story")
            com_story = True
        except Exception as e:
            print(f"AVISO: story em vídeo não gerado: {e}")
        com_reel = False
        if deve_reel(cfg):
            try:
                reel.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "reels" / f"{o['codigo']}.mp4",
                           foto or imagem.baixar_foto(o["imagem"]))
                reel.capa(o, o["codigo"], cfg["nome_loja"], DOCS / "reels" / f"{o['codigo']}.jpg",
                          foto or imagem.baixar_foto(o["imagem"]))
                com_reel = True
                # no TikTok não existe a resposta automática do direct: a versão de lá chama para o grupo
                reel.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "reels_tt" / f"{o['codigo']}.mp4",
                           foto or imagem.baixar_foto(o["imagem"]), chamada="tiktok")
            except Exception as e:  # o Reels nunca derruba o post do feed
                print(f"AVISO: Reels não gerado: {e}")
        estado["ofertas"].insert(0, o)
        pend.append({"codigo": o["codigo"], "legenda": legenda(o, cfg), "reel": com_reel, "story_video": com_story,
                     "legenda_tiktok": legenda_tiktok(o, cfg)})
        print(f"Preparado #{o['codigo']}: {o['nome']} ({o['desconto']}% OFF)")

    # página mostra só as mais recentes; apaga artes antigas
    na_pagina = [o for o in estado["ofertas"] if not o.get("fora")][:MAX_NA_PAGINA]
    manter = {f"{o['codigo']}.jpg" for o in na_pagina} | {f"{o['codigo']}_story.jpg" for o in na_pagina}
    for arq in (DOCS / "img").glob("*.jpg"):
        if arq.name not in manter and arq.stem.split("_")[0].isdigit():  # só artes de oferta
            arq.unlink()
    # guarda só os 10 Reels mais recentes (economiza espaço no repositório)
    reels = sorted((DOCS / "reels").glob("*.mp4"), key=lambda f: int(f.stem)) if (DOCS / "reels").exists() else []
    for arq in reels[:-10]:
        arq.unlink()
        arq.with_suffix(".jpg").unlink(missing_ok=True)
    for arq in sorted((DOCS / "reels_tt").glob("*.mp4"), key=lambda f: int(f.stem))[:-10]:
        arq.unlink()
    for arq in sorted((DOCS / "stories" / "ofertas").glob("*.mp4"), key=lambda f: int(f.stem))[:-6]:
        arq.unlink()
    estado["ofertas"] = estado["ofertas"][:500]
    if deve_carrossel(cfg, estado):
        try:
            item = preparar_carrossel(cfg, estado, fotos)
            if item:
                pend.append(item)
        except Exception as e:  # o carrossel nunca derruba o post normal
            print(f"AVISO: carrossel não gerado: {e}")
    if not pend:
        print("Nenhuma oferta nova passou nos filtros.")
    pagina.gerar(na_pagina, cfg, DOCS / "index.html")
    divulgar.gerar(na_pagina, cfg, DOCS / "divulgar" / "index.html")
    grupos_facebook.gerar(na_pagina, cfg, DOCS / "divulgar" / "facebook" / "index.html")
    convite.gerar_pagina(na_pagina, cfg, DOCS / "grupo-de-ofertas-whatsapp" / "index.html")
    salvar(DADOS, estado)
    salvar(PENDENTE, pend)
    antigos = json.loads(PENDENTE_TT.read_text(encoding="utf-8")) if PENDENTE_TT.exists() else []
    salvar(PENDENTE_TT, (antigos + [i for i in pend if i.get("reel") or i.get("tipo") == "carrossel"])[-4:])


def publicar_instagram_buffer(pend, base):
    """Instagram pelo Buffer (sem token da Meta). Nunca derruba a rodada."""
    import buffer
    for item in pend:
        try:
            if item.get("tipo") == "carrossel":
                urls = [f"{base}/{c}" for c in item["imagens"]]
                for u in urls:
                    esperar_url(u)
                print(f"IG carrossel (Buffer): {buffer.publicar_instagram(urls, item['legenda'])}")
                continue
            url = f"{base}/img/{item['codigo']}.jpg"
            esperar_url(url)
            if carregar_cfg().get("instagram_foto_no_feed", True):
                print(f"IG post #{item['codigo']} (Buffer): {buffer.publicar_instagram([url], item['legenda'])}")
            try:
                if item.get("story_video"):
                    try:
                        svid = f"{base}/stories/ofertas/{item['codigo']}.mp4"
                        esperar_url(svid)
                        print(f"IG story em vídeo #{item['codigo']} (Buffer): {buffer.publicar_instagram([svid], '', 'story', video=True)}")
                        raise StopIteration
                    except (buffer.ErroBuffer, RuntimeError) as e:  # recusado: usa a imagem
                        print(f"AVISO: story em vídeo recusado ({e}); vai a imagem")
                surl = f"{base}/img/{item['codigo']}_story.jpg"
                esperar_url(surl)
                print(f"IG story #{item['codigo']} (Buffer): {buffer.publicar_instagram([surl], '', 'story')}")
            except StopIteration:
                pass
            except Exception as e:
                print(f"AVISO: story não enviado: {e}")
            if item.get("reel"):
                try:
                    vurl = f"{base}/reels/{item['codigo']}.mp4"
                    esperar_url(vurl)
                    print(f"IG reel #{item['codigo']} (Buffer): {buffer.publicar_instagram([vurl], item['legenda'], 'reel', video=True)}")
                except Exception as e:
                    print(f"AVISO: reel não enviado: {e}")
        except Exception as e:
            print(f"AVISO: Instagram (Buffer) não publicou: {e}")
    salvar(PENDENTE, [])


def esperar_url(u):
    for _ in range(30):
        if requests.head(u, timeout=15).status_code == 200:
            return
        time.sleep(10)
    raise RuntimeError(f"Arquivo não ficou disponível: {u}")


def publicar():
    cfg = carregar_cfg()
    import buffer
    if buffer.tem_instagram():
        pend = json.loads(PENDENTE.read_text(encoding="utf-8")) if PENDENTE.exists() else []
        print("Instagram via Buffer")
        publicar_instagram_buffer(pend, cfg["pagina_links"].rstrip("/"))
        return
    import instagram
    pend = json.loads(PENDENTE.read_text(encoding="utf-8")) if PENDENTE.exists() else []
    # Endereço técnico das imagens/vídeos enviado ao Instagram (só a API vê; precisa de HTTPS válido)
    base = (cfg.get("midia_base") or cfg["pagina_links"]).rstrip("/")
    for item in pend:
        if item.get("tipo") == "carrossel":
            try:
                urls = [f"{base}/{c}" for c in item["imagens"]]
                for u in urls:
                    for _ in range(30):
                        if requests.head(u, timeout=15).status_code == 200:
                            break
                        time.sleep(10)
                    else:
                        raise RuntimeError(f"Imagem não ficou disponível: {u}")
                cid = instagram.publicar_carrossel(urls, item["legenda"])
                print(f"Carrossel publicado (id {cid})")
            except Exception as e:
                print(f"AVISO: carrossel não publicado: {e}")
            continue
        url = f"{base}/img/{item['codigo']}.jpg"
        # espera o GitHub Pages publicar a imagem (até ~5 min)
        for _ in range(30):
            if requests.head(url, timeout=15).status_code == 200:
                break
            time.sleep(10)
        else:
            raise RuntimeError(f"Imagem não ficou disponível: {url}")
        pid = instagram.publicar(url, item["legenda"])
        print(f"Publicado #{item['codigo']} no Instagram (id {pid})")
        try:
            sid = instagram.publicar_story(f"{base}/img/{item['codigo']}_story.jpg")
            print(f"Story #{item['codigo']} publicado (id {sid})")
        except Exception as e:  # o story nunca deve derrubar o post do feed
            print(f"AVISO: story não publicado: {e}")
        if item.get("reel"):
            try:
                vurl = f"{base}/reels/{item['codigo']}.mp4"
                for _ in range(30):
                    if requests.head(vurl, timeout=15).status_code == 200:
                        break
                    time.sleep(10)
                else:
                    raise RuntimeError(f"Vídeo não ficou disponível: {vurl}")
                rid = instagram.publicar_reel(vurl, item["legenda"], f"{base}/reels/{item['codigo']}.jpg")
                print(f"Reels #{item['codigo']} publicado (id {rid})")
            except Exception as e:
                print(f"AVISO: Reels não publicado: {e}")
        time.sleep(20)
    salvar(PENDENTE, [])


def publicar_tiktok():
    """Manda Reels e carrossel também para o TikTok (etapa separada: falha de um não afeta o outro)."""
    cfg = carregar_cfg()
    pend = json.loads(PENDENTE_TT.read_text(encoding="utf-8")) if PENDENTE_TT.exists() else []
    salvar(PENDENTE_TT, [])
    if not pend:
        print("TikTok: nada novo para enviar.")
        return
    # fotos do TikTok precisam vir do domínio verificado no app (não do raw.githubusercontent)
    base = cfg["pagina_links"].rstrip("/")
    import buffer
    usar_buffer = buffer.configurado()
    if not usar_buffer:
        import tiktok
        if not tiktok.configurado():
            print("TikTok: sem BUFFER_API_KEY e sem segredos TIKTOK_*; pulando.")
            return
        print(f"TikTok (API própria): modo {tiktok.modo()}")
    else:
        print("TikTok via Buffer")
    for item in pend:
        try:
            if item.get("tipo") == "carrossel":
                urls = [f"{base}/{c}" for c in item["imagens"]]
                for u in urls:  # espera o GitHub Pages publicar as imagens
                    for _ in range(30):
                        if requests.head(u, timeout=15).status_code == 200:
                            break
                        time.sleep(10)
                leg = item.get("legenda_tiktok", item["legenda"])
                if usar_buffer:
                    st = buffer.publicar_fotos(urls, leg)
                else:
                    st = tiktok.publicar_fotos(urls, item.get("titulo_tiktok", "Achados do dia"), leg)
                print(f"TikTok carrossel: {st}")
            elif item.get("reel"):
                leg = item.get("legenda_tiktok", item["legenda"])
                pasta = "reels_tt" if (DOCS / "reels_tt" / f"{item['codigo']}.mp4").exists() else "reels"
                if usar_buffer:
                    vurl = f"{base}/{pasta}/{item['codigo']}.mp4"
                    for _ in range(30):
                        if requests.head(vurl, timeout=15).status_code == 200:
                            break
                        time.sleep(10)
                    st = buffer.publicar_video(vurl, leg)
                else:
                    st = tiktok.publicar_video(DOCS / pasta / f"{item['codigo']}.mp4", leg)
                print(f"TikTok vídeo #{item['codigo']}: {st}")
        except Exception as e:
            print(f"AVISO: TikTok não publicou: {e}")


ITEM_QUERY = """
query Item {
  productOfferV2(itemId: ITEMID, page: 1, limit: 1) {
    nodes { itemId productName price priceMin priceMax priceDiscountRate imageUrl offerLink sales ratingStar shopName }
  }
}
"""


def atualizar_pagina():
    """Confere na Shopee o preço de cada oferta da página de links (ofertas.achadosdogarimpo.com.br).
    Produto que saiu do ar ou ficou sem desconto sai da página; preço mudado é atualizado (e a arte refeita)."""
    import shopee
    cfg, estado = carregar_cfg(), carregar_estado()
    agora = datetime.now()
    visiveis, conferidas, tiradas, mudadas = 0, 0, 0, 0
    for o in estado["ofertas"]:
        if visiveis >= MAX_NA_PAGINA:
            break
        if o.get("fora"):
            continue
        try:
            nodes = None
            for t in range(3):
                try:
                    nodes = shopee.consulta(ITEM_QUERY.replace("ITEMID", str(int(o["id"]))), {})["productOfferV2"]["nodes"] or []
                    break
                except RuntimeError as e:
                    if t == 2 or ("10000" not in str(e) and "System Error" not in str(e)):
                        raise
                    time.sleep(3 + t * 4)
        except Exception as e:  # API instável: mantém como está e segue
            print(f"AVISO #{o['codigo']}: não conferido ({e})")
            visiveis += 1
            continue
        conferidas += 1
        time.sleep(0.4)
        if not nodes:
            o["fora"] = "indisponivel"; tiradas += 1
            print(f"#{o['codigo']} fora (indisponível): {o['nome'][:50]}")
            continue
        n = shopee.normalizar(nodes[0])
        if n["desconto"] < 10 or (cfg["preco_maximo"] and n["preco"] > cfg["preco_maximo"]):
            o["fora"] = "sem_desconto"; tiradas += 1
            print(f"#{o['codigo']} fora (desconto {n['desconto']}%): {o['nome'][:50]}")
            continue
        arte = DOCS / "img" / f"{o['codigo']}.jpg"
        mudou = abs(n["preco"] - o["preco"]) >= 0.01 or n["desconto"] != o["desconto"]
        if mudou:
            mudadas += 1
            print(f"#{o['codigo']}: R$ {o['preco']} -> R$ {n['preco']} ({n['desconto']}%)")
            for k in ("preco", "preco_original", "desconto", "vendas", "nota"):
                o[k] = n[k]
            if n.get("link"):
                o["link"] = n["link"]
        o["conferido"] = agora.isoformat(timespec="seconds")
        if mudou or not arte.exists():
            try:
                foto = imagem.baixar_foto(o["imagem"])
                imagem.gerar(o, o["codigo"], cfg["nome_loja"], arte, foto)
                reel.story_foto(o, o["codigo"], DOCS / "img" / f"{o['codigo']}_story.jpg", foto)
            except Exception as e:
                print(f"AVISO #{o['codigo']}: arte não refeita ({e})")
                if not arte.exists():
                    o["fora"] = "sem_arte"; tiradas += 1
                    continue
        visiveis += 1
    if conferidas >= 10 and tiradas > conferidas * 0.6:
        raise SystemExit(f"Seguranca: {tiradas} de {conferidas} sairiam da pagina; nada foi alterado.")
    na_pagina = [o for o in estado["ofertas"] if not o.get("fora")][:MAX_NA_PAGINA]
    manter = {f"{o['codigo']}.jpg" for o in na_pagina} | {f"{o['codigo']}_story.jpg" for o in na_pagina}
    for arq in (DOCS / "img").glob("*.jpg"):
        if arq.name not in manter and arq.stem.split("_")[0].isdigit():
            arq.unlink()
    pagina.gerar(na_pagina, cfg, DOCS / "index.html")
    divulgar.gerar(na_pagina, cfg, DOCS / "divulgar" / "index.html")
    grupos_facebook.gerar(na_pagina, cfg, DOCS / "divulgar" / "facebook" / "index.html")
    convite.gerar_pagina(na_pagina, cfg, DOCS / "grupo-de-ofertas-whatsapp" / "index.html")
    salvar(DADOS, estado)
    print(f"Conferidas {conferidas}, preço mudado {mudadas}, tiradas {tiradas}, na página {len(na_pagina)}.")


def teste():
    """Simula uma rodada com produtos fictícios e fotos geradas localmente."""
    from PIL import Image, ImageDraw
    falsos = [
        {"id": "1", "nome": "Air Fryer Fritadeira Elétrica 4L Antiaderente Digital 1500W",
         "preco": 279.9, "preco_original": 499.9, "desconto": 44, "imagem": "x",
         "link": "https://s.shopee.com.br/exemplo1", "vendas": 3200, "nota": 4.8, "loja": "Loja A"},
        {"id": "2", "nome": "Kit 6 Potes Herméticos Organizadores de Cozinha",
         "preco": 59.9, "preco_original": 99.9, "desconto": 40, "imagem": "x",
         "link": "https://s.shopee.com.br/exemplo2", "vendas": 850, "nota": 4.7, "loja": "Loja B"},
    ]

    def foto_falsa(o):
        im = Image.new("RGB", (800, 800), (235, 235, 235))
        ImageDraw.Draw(im).ellipse((150, 150, 650, 650), fill=(90, 120, 200))
        return im

    preparar(lambda p: falsos, fotos=foto_falsa)


if __name__ == "__main__":
    etapa = sys.argv[1] if len(sys.argv) > 1 else "teste"
    if etapa == "preparar":
        import shopee
        preparar(lambda p: [shopee.normalizar(x) for x in shopee.buscar(p)])
    elif etapa == "publicar":
        publicar()
    elif etapa == "atualizar":
        atualizar_pagina()
    elif etapa == "tiktok":
        publicar_tiktok()
    else:
        teste()
