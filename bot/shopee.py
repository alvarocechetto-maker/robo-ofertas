"""Busca ofertas na API de afiliados da Shopee Brasil (gratuita)."""
import hashlib
import json
import os
import time

import requests

URL = "https://open-api.affiliate.shopee.com.br/graphql"

QUERY = """
query Ofertas($keyword: String, $page: Int, $limit: Int, $sortType: Int) {
  productOfferV2(keyword: $keyword, page: $page, limit: $limit, sortType: $sortType) {
    nodes {
      itemId
      productName
      price
      priceMin
      priceMax
      priceDiscountRate
      imageUrl
      offerLink
      sales
      ratingStar
      commissionRate
      shopName
    }
  }
}
"""


def _assinatura(app_id: str, segredo: str, payload: str, ts: int) -> str:
    base = f"{app_id}{ts}{payload}{segredo}"
    return hashlib.sha256(base.encode("utf-8")).hexdigest()


def _buscar_uma(palavra: str, limite: int = 50) -> list[dict]:
    app_id = os.environ["SHOPEE_APP_ID"].strip()
    segredo = os.environ["SHOPEE_SECRET"].strip()
    corpo = {
        "query": QUERY,
        # sortType 2 = mais vendidos
        "variables": {"keyword": palavra, "page": 1, "limit": limite, "sortType": 2},
    }
    payload = json.dumps(corpo, separators=(",", ":"), ensure_ascii=False)
    ts = int(time.time())
    headers = {
        "Content-Type": "application/json",
        "Authorization": (
            f"SHA256 Credential={app_id}, Timestamp={ts}, "
            f"Signature={_assinatura(app_id, segredo, payload, ts)}"
        ),
    }
    r = requests.post(URL, data=payload.encode("utf-8"), headers=headers, timeout=30)
    r.raise_for_status()
    dados = r.json()
    if dados.get("errors"):
        raise RuntimeError(f"Erro da Shopee: {dados['errors']}")
    return dados["data"]["productOfferV2"]["nodes"] or []


def consulta(query: str, variaveis: dict) -> dict:
    """Consulta genérica na API de afiliados (usada pelas comparações)."""
    app_id = os.environ["SHOPEE_APP_ID"].strip()
    segredo = os.environ["SHOPEE_SECRET"].strip()
    payload = json.dumps({"query": query, "variables": variaveis}, separators=(",", ":"), ensure_ascii=False)
    ts = int(time.time())
    headers = {
        "Content-Type": "application/json",
        "Authorization": (f"SHA256 Credential={app_id}, Timestamp={ts}, "
                          f"Signature={_assinatura(app_id, segredo, payload, ts)}"),
    }
    r = requests.post(URL, data=payload.encode("utf-8"), headers=headers, timeout=30)
    r.raise_for_status()
    dados = r.json()
    if dados.get("errors"):
        raise RuntimeError(f"Erro da Shopee: {dados['errors']}")
    return dados["data"]


def buscar(palavra: str, limite: int = 50) -> list[dict]:
    """A API às vezes responde 'System Error' (10000) por instantes: tenta de novo antes de desistir."""
    erro = None
    for tentativa in range(4):
        try:
            return _buscar_uma(palavra, limite)
        except RuntimeError as e:
            erro = e
            if "10000" not in str(e) and "System Error" not in str(e):
                raise
            time.sleep(3 + tentativa * 4)
    raise erro


def normalizar(p: dict) -> dict:
    """Converte o produto da Shopee para o formato usado pelo robô."""
    preco = float(p.get("priceMin") or p.get("price") or 0)
    desconto = int(p.get("priceDiscountRate") or 0)
    preco_original = round(preco / (1 - desconto / 100), 2) if 0 < desconto < 100 else None
    return {
        "id": str(p["itemId"]),
        "nome": p.get("productName", "").strip(),
        "preco": preco,
        "preco_original": preco_original,
        "desconto": desconto,
        "imagem": p.get("imageUrl"),
        "link": p.get("offerLink"),
        "vendas": int(p.get("sales") or 0),
        "nota": float(p.get("ratingStar") or 0),
        "loja": p.get("shopName", ""),
    }
