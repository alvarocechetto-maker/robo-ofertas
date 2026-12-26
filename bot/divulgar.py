"""Gera docs/divulgar/index.html: textos prontos (um toque para copiar ou mandar no WhatsApp)
para divulgar o perfil e as ofertas mais recentes em grupos, status e conversas."""
import html
import urllib.parse
from pathlib import Path


def _reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def gerar(ofertas: list[dict], cfg: dict, destino: Path):
    base = cfg["pagina_links"].rstrip("/")
    entrar = f"{base}/grupo/?fonte=kit"
    blocos = [(
        "Convite para o grupo",
        f"🛍️ Grupo grátis de ofertas no WhatsApp: produtos bem avaliados, com preço conferido, todo dia. Só os administradores postam.\n"
        f"Entra aqui (grátis): {entrar}",
    )]
    for o in ofertas[:6]:
        de = f" (de {_reais(o['preco_original'])})" if o.get("preco_original") else ""
        blocos.append((
            f"Oferta #{o['codigo']}",
            f"🔥 {o['nome'][:70]}\n💰 {_reais(o['preco'])}{de} · {o['desconto']}% OFF\n"
            f"👉 Toque e compre: {base}/?o={o['codigo']}\n"
            f"Mais ofertas todo dia: {entrar}",
        ))
    itens = []
    for titulo, texto in blocos:
        wa = "https://wa.me/?text=" + urllib.parse.quote(texto)
        itens.append(f"""
  <section class="c">
    <h2>{html.escape(titulo)}</h2>
    <pre>{html.escape(texto)}</pre>
    <div class="a"><button data-t="{html.escape(texto, quote=True)}">Copiar</button>
    <a href="{wa}">Mandar no WhatsApp</a></div>
  </section>""")
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Kit de divulgação</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:system-ui,sans-serif;background:#141414;color:#fff;padding:20px 16px 40px;max-width:560px;margin:0 auto}}
h1{{color:#e8b648;font-size:1.3rem;margin-bottom:6px}}p.s{{color:#aaa;font-size:.9rem;margin-bottom:16px}}
.c{{background:#222;border-radius:14px;padding:14px;margin-bottom:12px}}h2{{font-size:.95rem;color:#e8b648;margin-bottom:8px}}
pre{{white-space:pre-wrap;font:inherit;font-size:.9rem;line-height:1.4;color:#ddd}}.a{{display:flex;gap:8px;margin-top:10px}}
button,.a a{{flex:1;text-align:center;text-decoration:none;font:inherit;font-weight:700;padding:11px;border-radius:10px;border:0;cursor:pointer}}
button{{background:#e8b648;color:#141414}}.a a{{background:#25d366;color:#0b2e17}}
</style></head><body>
<h1>Kit de divulgação</h1>
<p class="s">Textos prontos. Cole em grupos, status e conversas (um por vez, nos grupos onde for permitido).</p>
{''.join(itens)}
<script>document.querySelectorAll('button').forEach(function(b){{b.onclick=function(){{
 navigator.clipboard.writeText(b.dataset.t).then(function(){{b.textContent='Copiado ✓';setTimeout(function(){{b.textContent='Copiar'}},1500)}})}}}})</script>
</body></html>
"""
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")
