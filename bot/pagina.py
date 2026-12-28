"""Gera a página 'link na bio' (docs/index.html) com as ofertas e seus códigos."""
import html
from datetime import datetime, timedelta
from pathlib import Path


def _reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def gerar(ofertas: list[dict], cfg: dict, destino: Path):
    cards = []
    for o in ofertas:
        de = (
            f'<span class="de">{_reais(o["preco_original"])}</span>'
            if o.get("preco_original") else ""
        )
        selo = f'<span class="selo">-{o["desconto"]}%</span>' if o["desconto"] else ""
        cards.append(f"""
      <a class="card" href="{html.escape(o['link'])}" target="_blank" rel="noopener" data-cod="{o['codigo']}">
        <div class="foto"><img src="img/{o['codigo']}.jpg" alt="" loading="lazy">{selo}</div>
        <div class="info">
          <span class="cod">#{o['codigo']}</span>
          <p class="nome">{html.escape(o['nome'])}</p>
          <p class="preco">{de}<strong>{_reais(o['preco'])}</strong></p>
          <span class="btn">COMPRAR AGORA ›</span>
        </div>
      </a>""")

        if len(cards) == 8:  # quem rolou até aqui gostou: convite no meio da lista
            cards.append("""
      <a class="zap" style="width:100%;margin:0" href="/grupo/?fonte=site_lista"><b>Não quer ficar procurando?</b><span>As ofertas chegam no grupo grátis do WhatsApp. Toque para entrar</span></a>""")

    atualizado = (datetime.utcnow() - timedelta(hours=3)).strftime("%d/%m/%Y %H:%M")
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(cfg['nome_loja'])} — Ofertas</title>
<meta name="description" content="Ofertas de hoje com preço conferido e produtos bem avaliados. Entre no grupo grátis de ofertas no WhatsApp.">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #141414; color: #fff; }}
  header {{ text-align: center; padding: 24px 16px 12px; }}
  h1 {{ color: #e8b648; font-size: 1.5rem; letter-spacing: .05em; }}
  header p {{ color: #aaa; font-size: .9rem; margin-top: 4px; }}
  .busca {{ display: block; width: calc(100% - 32px); max-width: 560px; margin: 12px auto;
           padding: 12px 16px; border-radius: 999px; border: 0; font-size: 1rem; }}
  main {{ display: grid; gap: 12px; padding: 12px 16px 40px; max-width: 600px; margin: 0 auto; }}
  .card {{ display: flex; gap: 12px; background: #222; border-radius: 14px; overflow: hidden;
          color: inherit; text-decoration: none; }}
  .foto {{ position: relative; flex: 0 0 130px; background: #fff; }}
  .foto img {{ width: 130px; height: 100%; min-height: 140px; object-fit: cover; display: block; }}
  .selo {{ position: absolute; top: 6px; left: 6px; background: #dc2d2d; font-weight: 700;
          font-size: .8rem; padding: 2px 6px; border-radius: 6px; }}
  .info {{ padding: 10px 12px 12px 0; display: flex; flex-direction: column; gap: 4px; }}
  .cod {{ color: #e8b648; font-weight: 700; font-size: .85rem; }}
  .nome {{ font-size: .9rem; line-height: 1.25; display: -webkit-box; -webkit-line-clamp: 2;
          -webkit-box-orient: vertical; overflow: hidden; }}
  .de {{ color: #888; text-decoration: line-through; font-size: .8rem; margin-right: 6px; }}
  .preco strong {{ color: #e8b648; font-size: 1.1rem; }}
  .btn {{ align-self: flex-start; background: #e8b648; color: #141414; font-weight: 700;
         font-size: .95rem; padding: 9px 16px; border-radius: 999px; margin-top: 4px; }}
  .guias {{ display: inline-block; margin-top: 10px; color: #e8b648; font-size: .9rem; font-weight: 600;
            text-decoration: none; border: 1px solid #e8b648; border-radius: 999px; padding: 6px 14px; }}
  .zap {{ display: block; width: calc(100% - 32px); max-width: 568px; margin: 14px auto 4px; padding: 14px 16px; border-radius: 14px;
          background: #25d366; color: #0b2e17; text-align: center; text-decoration: none; }}
  .zap b {{ display: block; font-size: 1.05rem; }} .zap span {{ font-size: .85rem; }}
  footer {{ text-align: center; color: #666; font-size: .75rem; padding-bottom: 24px; }}
</style>
</head>
<body>
<header>
  <h1>{html.escape(cfg['nome_loja'].upper())}</h1>
  <p>Toque na oferta para comprar na Shopee 👇</p>
  <a class="guias" href="guias/">📖 Guias de compra: os mais bem avaliados</a>
</header>
<a class="zap" href="/grupo/?fonte=site_topo"><b>📲 Receba as ofertas no WhatsApp</b><span>Grupo grátis, só os administradores postam</span></a>
<input class="busca" id="busca" type="search" inputmode="numeric" placeholder="Procurar pelo número da oferta">
<main id="lista">{''.join(cards)}
</main>
<footer>Preços conferidos em {atualizado} (podem mudar) · Links de afiliado: podemos receber comissão sem custo extra para você.</footer>
<script>
  // /6, ?o=6 ou #6: abre direto a oferta #6 na Shopee (o /6 chega aqui pelo 404.html)
  const alvo = new URLSearchParams(location.search).get('o') || location.hash.replace('#', '');
  if (alvo) {{
    const c = document.querySelector('.card[data-cod="' + alvo + '"]');
    if (c) location.replace(c.href);
    else {{
      const av = document.createElement('p');
      av.style.cssText = 'margin:12px 16px;padding:12px 14px;border-radius:12px;background:#fff3cd;color:#5c4400;font:600 15px system-ui,sans-serif;text-align:center';
      av.textContent = 'A oferta ' + alvo + ' já saiu da lista (o preço mudou ou acabou). Veja as ofertas de hoje abaixo 👇';
      document.getElementById('lista').before(av);
    }}
  }}
  const b = document.getElementById('busca');
  b.addEventListener('input', () => {{
    const q = b.value.replace('#', '').trim();
    document.querySelectorAll('.card').forEach(c => {{
      c.style.display = !q || c.dataset.cod === q ? '' : 'none';
    }});
  }});
</script>
<a href="/buscar/?fonte=home" aria-label="Abrir o Buscador" style="position:fixed;right:14px;bottom:16px;z-index:999;display:flex;align-items:center;gap:8px;background:#0f4c4a;color:#fff;text-decoration:none;font:800 15px system-ui,sans-serif;padding:12px 16px 12px 12px;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.25)"><img src="/buscar/icone-192-any.png" alt="" width="28" height="28" style="border-radius:8px">Buscador</a>
</body>
</html>
"""
    destino.write_text(pagina, encoding="utf-8")
