"""Busca produtos na Shopee (API de afiliados) e salva em data/busca_comparacao.json.
Uso: python tools/buscar_shopee.py "jbl go 4, echo pop" """
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bot"))
import shopee  # noqa: E402

saida = {}
for termo in [t.strip() for t in sys.argv[1].split(",") if t.strip()]:
    try:
        itens = [shopee.normalizar(x) for x in shopee.buscar(termo, 20)]
        itens.sort(key=lambda o: o["vendas"], reverse=True)
        saida[termo] = itens[:8]
    except Exception as e:
        saida[termo] = {"erro": str(e)}
Path("data/busca_comparacao.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in saida.items()}, ensure_ascii=False))
