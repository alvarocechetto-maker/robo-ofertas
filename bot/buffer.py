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


def _canais() -> list:
    if "canais" not in _cache:
        _cache["canais"] = _gql('query { channels(input: {organizationId: %s}) { id service } }'
                                % json.dumps(organizacao()))["channels"]
    return _cache["canais"]


def canal(servico: str) -> str | None:
    env = os.environ.get(f"BUFFER_{servico.upper()}_CHANNEL")
    if env:
        return env
    achados = [c for c in _canais() if (c.get("service") or "").lower().startswith(servico)]
    return achados[0]["id"] if achados else None


def canal_tiktok() -> str:
    c = canal("tiktok")
    if not c:
        raise ErroBuffer("Nenhum canal TikTok conectado no Buffer")
    return c


def tem_instagram() -> bool:
    try:
        return configurado() and canal("instagram") is not None
    except Exception as e:
        print(f"AVISO: não consegui listar canais do Buffer: {e}")
        return False


def enviar_midia(url: str, nome: str) -> str:
    """Buffer baixa o arquivo da URL pública e devolve o id do asset."""
    # 25/12/2026: o Buffer às vezes não alcança o arquivo recém-publicado (502 "could not fetch"). Nada foi criado nesse
    # caso, então é seguro tentar de novo; nas últimas tentativas usa o mesmo arquivo direto do GitHub.
    site = "https://ofertas.achadosdogarimpo.com.br/"
    direto = url.replace(site, "https://raw.githubusercontent.com/alvarocechetto-maker/robo-ofertas/main/docs/")
    for n, (u, espera) in enumerate(((url, 30), (url, 45), (direto, 30), (direto, 0))):
        r = requests.post(UPLOAD_URL, headers=_h(),
                          json={"url": u, "metadata": {"name": nome, "organizationId": organizacao()}}, timeout=120)
        if r.status_code in (200, 201, 202):
            break
        if r.status_code < 500 or not espera:
            raise ErroBuffer(f"Upload recusado ({r.status_code}): {r.text[:200]}")
        print(f"Buffer não baixou {nome} (tentativa {n + 1}, {r.status_code}); tentando de novo em {espera} s")
        time.sleep(espera)
    j = r.json()
    asset = j.get("asset") or j
    if not asset.get("id"):
        raise ErroBuffer(f"Upload sem id: {str(j)[:200]}")
    return asset["id"]


def _criar(texto: str, assets: list[dict], canal_id: str | None = None, meta: str = "") -> str:
    # shareNow: publica na hora e não ocupa as 10 vagas de agendamento do plano grátis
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
        schedulingType: automatic%s
        mode: shareNow
        assets: [%s]
      }) {
        ... on PostActionSuccess { post { id } }
        ... on MutationError { message }
      }
    }""" % (json.dumps(texto[:2200], ensure_ascii=False), json.dumps(canal_id or canal_tiktok()),
            ("\n        metadata: " + meta) if meta else "",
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


def publicar_instagram(urls: list[str], legenda: str, tipo: str = "post", video: bool = False) -> str:
    """tipo: post (foto ou carrossel), story ou reel. Publica pelo canal Instagram do Buffer."""
    cid = canal("instagram")
    if not cid:
        raise ErroBuffer("Nenhum canal Instagram conectado no Buffer")
    if video:
        assets = [{"video": {"id": enviar_midia(urls[0], urls[0].rsplit("/", 1)[-1]), "metadata": {"thumbnailOffset": 1500}}}]
    else:
        assets = [{"image": {"id": enviar_midia(u, u.rsplit("/", 1)[-1])}} for u in urls[:10]]
    meta = "{ instagram: { type: %s, shouldShareToFeed: true } }" % tipo
    return _criar("" if tipo == "story" else legenda, assets, cid, meta)
