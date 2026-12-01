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
