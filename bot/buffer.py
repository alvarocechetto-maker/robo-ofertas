"""
Publica no TikTok pelo Buffer (API grátis, chave pessoal).
O Buffer já é aprovado pelo TikTok, então a postagem sai pública e sozinha.

Segredo no GitHub: BUFFER_API_KEY  (Buffer -> Settings -> API -> Personal Access -> + New Key)
Opcional:          BUFFER_TIKTOK_CHANNEL (id do canal; se faltar, usa o primeiro canal TikTok da conta)
"""
import json
import os
import time
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.buffer.com"
UPLOAD_URL = "https://uploads.buffer.com/uploads/url"


class ErroBuffer(RuntimeError):
    pass


def configurado() -> bool:
    return bool(os.environ.get("BUFFER_API_KEY"))


def _h():
    return {"Authorization": f"Bearer {os.environ['BUFFER_API_KEY']}", "Content-Type": "application/json"}


def _gql(query: str, variables: dict | None = None) -> dict:
    r = requests.post(API, headers=_h(), json={"query": query, "variables": variables or {}}, timeout=60)
    j = r.json()
    if j.get("errors"):
        raise ErroBuffer(str(j["errors"])[:400])
    return j["data"]


_cache = {}


def organizacao() -> str:
    if "org" not in _cache:
        orgs = _gql("query { account { organizations { id } } }")["account"]["organizations"]
        if not orgs:
            raise ErroBuffer("Conta do Buffer sem organização")
        _cache["org"] = orgs[0]["id"]
    return _cache["org"]


def canal_tiktok() -> str:
    if os.environ.get("BUFFER_TIKTOK_CHANNEL"):
        return os.environ["BUFFER_TIKTOK_CHANNEL"]
    if "canal" not in _cache:
        canais = _gql('query { channels(input: {organizationId: %s}) { id service } }'
                      % json.dumps(organizacao()))["channels"]
        tt = [c for c in canais if (c.get("service") or "").lower() == "tiktok"]
        if not tt:
            raise ErroBuffer("Nenhum canal TikTok conectado no Buffer")
        _cache["canal"] = tt[0]["id"]
    return _cache["canal"]


def enviar_midia(url: str, nome: str) -> str:
    """Buffer baixa o arquivo da URL pública e devolve o id do asset."""
    r = requests.post(UPLOAD_URL, headers=_h(),
                      json={"url": url, "metadata": {"name": nome, "organizationId": organizacao()}}, timeout=120)
    if r.status_code not in (200, 201, 202):
        raise ErroBuffer(f"Upload recusado ({r.status_code}): {r.text[:200]}")
    j = r.json()
    asset = j.get("asset") or j
    if not asset.get("id"):
        raise ErroBuffer(f"Upload sem id: {str(j)[:200]}")
    return asset["id"]


def _criar(texto: str, assets: list[dict]) -> str:
    quando = (datetime.now(timezone.utc) + timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    def lit_asset(a):
        if "image" in a:
            return "{ image: { id: %s } }" % json.dumps(a["image"]["id"])
        return "{ video: { id: %s, metadata: { thumbnailOffset: %d } } }" % (
            json.dumps(a["video"]["id"]), a["video"].get("metadata", {}).get("thumbnailOffset", 1500))
    q = """
    mutation {
      createPost(input: {
        text: %s
        channelId: %s
        schedulingType: automatic
        mode: customScheduled
        dueAt: %s
        assets: [%s]
      }) {
        ... on PostActionSuccess { post { id } }
        ... on MutationError { message }
      }
    }""" % (json.dumps(texto[:2200], ensure_ascii=False), json.dumps(canal_tiktok()), json.dumps(quando),
            ", ".join(lit_asset(a) for a in assets))
    ultimo = ""
    for tentativa in range(6):  # vídeo pode ainda estar processando no Buffer
        res = _gql(q)["createPost"]
        if res.get("post"):
            return res["post"]["id"]
        ultimo = res.get("message", "erro desconhecido")
        if "process" not in ultimo.lower() and "ready" not in ultimo.lower():
            break
        time.sleep(20)
    raise ErroBuffer(ultimo)


def publicar_video(url_video: str, legenda: str) -> str:
    vid = enviar_midia(url_video, url_video.rsplit("/", 1)[-1])
    return _criar(legenda, [{"video": {"id": vid, "metadata": {"thumbnailOffset": 1500}}}])


def publicar_fotos(urls: list[str], legenda: str) -> str:
    ids = [enviar_midia(u, u.rsplit("/", 1)[-1]) for u in urls[:10]]  # Buffer aceita até 10 fotos no TikTok
    return _criar(legenda, [{"image": {"id": i}} for i in ids])
