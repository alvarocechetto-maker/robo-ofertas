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
import divulgar  # noqa: E402
import imagem  # noqa: E402
import pagina  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data" / "estado.json"
PENDENTE = RAIZ / "data" / "pendente.json"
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
    return hora_brt in cfg.get("reel_horas", [])


def legenda(o, cfg):
    def reais(v):
        return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    de = f"De {reais(o['preco_original'])} por " if o.get("preco_original") else "Por "
    return (
        f"🔥 {o['nome']}\n\n"
        f"💰 {de}{reais(o['preco'])}"
        + (f" ({o['desconto']}% OFF)" if o["desconto"] else "") + "\n"
        f"⭐ Nota {o['nota']:.1f} · {o['vendas']}+ vendidos\n\n"
        f"💬 Comente PROMO (ou mande no direct) e receba o link na hora!\n"
        f"🛒 Ou acesse: {cfg['pagina_links'].rstrip('/').replace('https://', '')}/?o={o['codigo']}\n"
        f"(abre direto na Shopee · oferta #{o['codigo']})\n"
        f"⚠️ Preço e estoque podem mudar a qualquer momento.\n\n"
        f"{cfg['hashtags']}"
    )


def escolher_ofertas(cfg, estado, buscar):
    ja = recentes(estado, cfg["dias_sem_repetir"])
    palavras = cfg["palavras_chave"][:]
    random.shuffle(palavras)
    escolhidas = []
    erros = []
    for p in palavras:
        try:
            candidatos = [o for o in buscar(p) if passa_filtro(o, cfg) and o["id"] not in ja]
        except Exception as e:  # uma palavra com erro não derruba a rodada
            print(f"Falha ao buscar '{p}': {e}")
            erros.append(str(e))
            continue
        candidatos.sort(key=lambda o: o["vendas"] * o["nota"], reverse=True)  # mais confiáveis primeiro
        if candidatos:
            escolhidas.append(candidatos[0])
            ja.add(candidatos[0]["id"])
        if len(escolhidas) >= cfg["posts_por_rodada"]:
            break
    # se TODAS as buscas falharam, é problema de credencial/API: deixa a execução ficar vermelha
    if erros and not escolhidas and len(erros) == len(palavras):
        raise RuntimeError(f"Todas as buscas na Shopee falharam. Primeiro erro: {erros[0]}")
    return escolhidas


def preparar(buscar, fotos=None):
    cfg, estado = carregar_cfg(), carregar_estado()
    novas = escolher_ofertas(cfg, estado, buscar)
    if not novas:
        print("Nenhuma oferta nova passou nos filtros.")
        salvar(PENDENTE, [])
        return
    pend = []
    for o in novas:
        o["codigo"] = estado["proximo_codigo"]
        estado["proximo_codigo"] += 1
        o["data"] = datetime.now().isoformat(timespec="seconds")
        foto = fotos(o) if fotos else None
        imagem.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "img" / f"{o['codigo']}.jpg", foto)
        imagem.gerar_story(DOCS / "img" / f"{o['codigo']}.jpg", o["codigo"], DOCS / "img" / f"{o['codigo']}_story.jpg", cfg["pagina_links"])
        com_reel = False
        if deve_reel(cfg):
            try:
                import reel
                reel.gerar(o, o["codigo"], cfg["nome_loja"], DOCS / "reels" / f"{o['codigo']}.mp4",
                           foto or imagem.baixar_foto(o["imagem"]))
                reel.capa(o, o["codigo"], cfg["nome_loja"], DOCS / "reels" / f"{o['codigo']}.jpg",
                          foto or imagem.baixar_foto(o["imagem"]))
                com_reel = True
            except Exception as e:  # o Reels nunca derruba o post do feed
                print(f"AVISO: Reels não gerado: {e}")
        estado["ofertas"].insert(0, o)
        pend.append({"codigo": o["codigo"], "legenda": legenda(o, cfg), "reel": com_reel})
        print(f"Preparado #{o['codigo']}: {o['nome']} ({o['desconto']}% OFF)")

    # página mostra só as mais recentes; apaga artes antigas
    na_pagina = estado["ofertas"][:MAX_NA_PAGINA]
    manter = {f"{o['codigo']}.jpg" for o in na_pagina} | {f"{o['codigo']}_story.jpg" for o in na_pagina}
    for arq in (DOCS / "img").glob("*.jpg"):
        if arq.name not in manter:
            arq.unlink()
    # guarda só os 10 Reels mais recentes (economiza espaço no repositório)
    reels = sorted((DOCS / "reels").glob("*.mp4"), key=lambda f: int(f.stem)) if (DOCS / "reels").exists() else []
    for arq in reels[:-10]:
        arq.unlink()
        arq.with_suffix(".jpg").unlink(missing_ok=True)
    estado["ofertas"] = estado["ofertas"][:500]
    pagina.gerar(na_pagina, cfg, DOCS / "index.html")
    divulgar.gerar(na_pagina, cfg, DOCS / "divulgar" / "index.html")
    salvar(DADOS, estado)
    salvar(PENDENTE, pend)


def publicar():
    import instagram
    cfg = carregar_cfg()
    pend = json.loads(PENDENTE.read_text(encoding="utf-8")) if PENDENTE.exists() else []
    base = cfg["pagina_links"].rstrip("/")
    for item in pend:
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
    else:
        teste()
