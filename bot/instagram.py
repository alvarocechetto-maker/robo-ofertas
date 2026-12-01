"""Publica no Instagram pela API oficial da Meta (gratuita para contas Profissionais)."""
import os
import time

import requests

API = "https://graph.facebook.com/v21.0"


def publicar(url_imagem: str, legenda: str, story: bool = False) -> str:
    token = os.environ["IG_TOKEN"]
    user = os.environ["IG_USER_ID"]

    # 1) cria o contêiner da mídia
    r = requests.post(
        f"{API}/{user}/media",
        data=(
            {"image_url": url_imagem, "media_type": "STORIES", "access_token": token}
            if story
            else {"image_url": url_imagem, "caption": legenda, "access_token": token}
        ),
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (criar mídia): {r.text}")
    cid = r.json()["id"]

    # 2) espera o Instagram processar a imagem
    for _ in range(20):
        s = requests.get(
            f"{API}/{cid}", params={"fields": "status_code", "access_token": token}, timeout=30
        ).json()
        if s.get("status_code") == "FINISHED":
            break
        if s.get("status_code") == "ERROR":
            raise RuntimeError(f"Instagram recusou a imagem: {s}")
        time.sleep(5)

    # 3) publica
    r = requests.post(
        f"{API}/{user}/media_publish",
        data={"creation_id": cid, "access_token": token},
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (publicar): {r.text}")
    return r.json()["id"]


def publicar_reel(url_video: str, legenda: str, url_capa: str = "") -> str:
    """Publica um Reels (vídeo MP4 9:16 hospedado em URL pública)."""
    token = os.environ["IG_TOKEN"]
    user = os.environ["IG_USER_ID"]
    dados = {
        "media_type": "REELS",
        "video_url": url_video,
        "caption": legenda,
        "share_to_feed": "true",
        "access_token": token,
    }
    if url_capa:
        dados["cover_url"] = url_capa
    r = requests.post(
        f"{API}/{user}/media",
        data=dados,
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (criar reel): {r.text}")
    cid = r.json()["id"]
    for _ in range(60):  # vídeo demora mais: até ~5 min
        st = requests.get(
            f"{API}/{cid}", params={"fields": "status_code,status", "access_token": token}, timeout=30
        ).json()
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram recusou o vídeo: {st}")
        time.sleep(5)
    else:
        raise RuntimeError("Instagram não terminou de processar o vídeo a tempo")
    r = requests.post(
        f"{API}/{user}/media_publish",
        data={"creation_id": cid, "access_token": token},
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (publicar reel): {r.text}")
    return r.json()["id"]


def _esperar(cid: str, token: str, tentativas: int = 30):
    for _ in range(tentativas):
        s = requests.get(
            f"{API}/{cid}", params={"fields": "status_code", "access_token": token}, timeout=30
        ).json()
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram recusou a mídia: {s}")
        time.sleep(5)
    raise RuntimeError("Instagram não terminou de processar a mídia a tempo")


def publicar_carrossel(urls_imagens: list[str], legenda: str) -> str:
    """Publica um carrossel (2 a 10 imagens hospedadas em URL pública)."""
    token = os.environ["IG_TOKEN"]
    user = os.environ["IG_USER_ID"]
    filhos = []
    for url in urls_imagens[:10]:
        r = requests.post(
            f"{API}/{user}/media",
            data={"image_url": url, "is_carousel_item": "true", "access_token": token},
            timeout=60,
        )
        if not r.ok:
            raise RuntimeError(f"Instagram (item do carrossel {url}): {r.text}")
        filhos.append(r.json()["id"])
    for cid in filhos:
        _esperar(cid, token)
    r = requests.post(
        f"{API}/{user}/media",
        data={"media_type": "CAROUSEL", "children": ",".join(filhos), "caption": legenda,
              "access_token": token},
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (criar carrossel): {r.text}")
    pai = r.json()["id"]
    _esperar(pai, token)
    r = requests.post(
        f"{API}/{user}/media_publish",
        data={"creation_id": pai, "access_token": token},
        timeout=60,
    )
    if not r.ok:
        raise RuntimeError(f"Instagram (publicar carrossel): {r.text}")
    return r.json()["id"]


def publicar_story(url_imagem: str) -> str:
    return publicar(url_imagem, "", story=True)


def renovar_token(token: str) -> str:
    """Renova o token de longa duração (vale 60 dias; renove pelo menos 1x por mês)."""
    r = requests.get(
        "https://graph.instagram.com/refresh_access_token",
        params={"grant_type": "ig_refresh_token", "access_token": token},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["access_token"]
