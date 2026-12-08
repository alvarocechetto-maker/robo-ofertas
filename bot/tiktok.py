"""
Publicação no TikTok (Content Posting API oficial).

Dois modos (variável TIKTOK_MODO):
  rascunho -> manda para a CAIXA DE ENTRADA do TikTok (notificação no celular; você toca em Publicar).
              Funciona enquanto o app ainda não passou na auditoria do TikTok.
  direto   -> publica sozinho, público. Só depois que o app for aprovado na auditoria.

Segredos (GitHub -> Settings -> Secrets -> Actions):
  TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN
"""
import os
import time
from pathlib import Path

import requests

API = "https://open.tiktokapis.com/v2"


class ErroTikTok(RuntimeError):
    pass


def configurado() -> bool:
    return all(os.environ.get(k) for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", "TIKTOK_REFRESH_TOKEN"))


def modo() -> str:
    return "direto" if os.environ.get("TIKTOK_MODO", "rascunho").strip().lower() == "direto" else "rascunho"


_token = None


def token() -> str:
    """Troca o refresh token (vale 1 ano) por um access token (vale 24 h)."""
    global _token
    if _token:
        return _token
    r = requests.post(
        f"{API}/oauth/token/",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_key": os.environ["TIKTOK_CLIENT_KEY"],
            "client_secret": os.environ["TIKTOK_CLIENT_SECRET"],
            "grant_type": "refresh_token",
            "refresh_token": os.environ["TIKTOK_REFRESH_TOKEN"],
        },
        timeout=30,
    )
    j = r.json()
    if "access_token" not in j:
        raise ErroTikTok(f"Não renovou o token do TikTok: {j.get('error')} {j.get('error_description')}")
    _token = j["access_token"]
    return _token


def _post(caminho: str, corpo: dict) -> dict:
    r = requests.post(
        f"{API}{caminho}",
        headers={"Authorization": f"Bearer {token()}", "Content-Type": "application/json; charset=UTF-8"},
        json=corpo,
        timeout=60,
    )
    j = r.json()
    err = (j.get("error") or {})
    if err.get("code") not in (None, "ok"):
        raise ErroTikTok(f"{caminho}: {err.get('code')} - {err.get('message')}")
    return j.get("data") or {}


def _privacidade() -> str:
    """No modo direto, usa PUBLIC_TO_EVERYONE se o perfil permitir."""
    opcoes = _post("/post/publish/creator_info/query/", {}).get("privacy_level_options", [])
    return "PUBLIC_TO_EVERYONE" if "PUBLIC_TO_EVERYONE" in opcoes else (opcoes[0] if opcoes else "SELF_ONLY")


def _status(publish_id: str, espera_max: int = 180) -> str:
    fim = time.time() + espera_max
    st = "PROCESSING"
    while time.time() < fim:
        st = _post("/post/publish/status/fetch/", {"publish_id": publish_id}).get("status", "")
        if st in ("PUBLISH_COMPLETE", "SEND_TO_USER_INBOX", "FAILED"):
            break
        time.sleep(8)
    if st == "FAILED":
        raise ErroTikTok(f"TikTok recusou a publicação {publish_id}")
    return st


def publicar_video(arquivo: Path, legenda: str) -> str:
    tam = arquivo.stat().st_size
    fonte = {"source": "FILE_UPLOAD", "video_size": tam, "chunk_size": tam, "total_chunk_count": 1}
    if modo() == "direto":
        dados = _post("/post/publish/video/init/", {
            "post_info": {"title": legenda[:2200], "privacy_level": _privacidade(),
                          "disable_duet": False, "disable_stitch": False, "disable_comment": False},
            "source_info": fonte,
        })
    else:
        dados = _post("/post/publish/inbox/video/init/", {"source_info": fonte})
    up = requests.put(
        dados["upload_url"],
        data=arquivo.read_bytes(),
        headers={"Content-Type": "video/mp4", "Content-Range": f"bytes 0-{tam - 1}/{tam}"},
        timeout=300,
    )
    if up.status_code not in (200, 201):
        raise ErroTikTok(f"Falha no envio do vídeo: HTTP {up.status_code}")
    return _status(dados["publish_id"])


def publicar_fotos(urls: list[str], titulo: str, descricao: str) -> str:
    """Carrossel (modo foto). As URLs precisam ser do domínio verificado no app do TikTok."""
    direto = modo() == "direto"
    info = {"title": titulo[:90], "description": descricao[:4000], "disable_comment": False,
            "auto_add_music": True}
    if direto:
        info["privacy_level"] = _privacidade()
    dados = _post("/post/publish/content/init/", {
        "media_type": "PHOTO",
        "post_mode": "DIRECT_POST" if direto else "MEDIA_UPLOAD",
        "post_info": info,
        "source_info": {"source": "PULL_FROM_URL", "photo_images": urls[:35], "photo_cover_index": 0},
    })
    return _status(dados["publish_id"])
