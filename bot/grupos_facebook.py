"""Gera docs/divulgar/facebook/index.html: o post do dia para os grupos de compras do Facebook.

O Facebook não deixa nenhum programa publicar em grupos (a API de grupos acabou em 2024), então a publicação é feita à mão,
pelo celular, com a Página Achados do Garimpo. Esta página deixa pronto o resto: qual é o grupo de hoje, a foto e o texto.
Um grupo por dia da semana: assim cada grupo recebe no máximo 1 post por semana, com produtos e texto diferentes.
Regras e histórico de cada grupo: estudio/achados/FACEBOOK_GRUPOS.md
"""
import html
import json
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

from nomes import nome_curto

# dia: 0 = domingo ... 6 = sábado (igual ao getDay do JavaScript). "casa": o grupo é só de coisas para casa.
GRUPOS = [
    {"dia": 5, "tag": "utensilios_cozinha", "id": "858754598865249", "nome": "Utensílios de cozinha", "membros": "10 mil", "casa": True, "cozinha": True},
    {"dia": 6, "tag": "achadinhos_shopee_40k", "id": "297583619700746", "nome": "🔥 Achadinhos da SHOPEE 🔥", "membros": "40 mil", "casa": False},
    {"dia": 0, "tag": "casa_cozinha_decoracao", "id": "871188912112465", "nome": "Casa, Cozinha e Decoração Tudo para sua casa", "membros": "11 mil", "casa": True},
    {"dia": 1, "tag": "achadinhos_shopee_31k", "id": "3518490865075933", "nome": "Achadinhos da Shopee", "membros": "31 mil", "casa": False},
    {"dia": 2, "tag": "achadinhos_casa_decoracao", "id": "1049035263941654", "nome": "Achadinhos de Casa & Decoração", "membros": "4,5 mil", "casa": True},
    {"dia": 3, "tag": "achadinhos_shopee_57k", "id": "420085810109939", "nome": "achadinhos da shopee", "membros": "57 mil", "casa": False},
    {"dia": 4, "tag": "utensilios_casa_cozinha", "id": "1196519241286826", "nome": "Utensílios de Casa e Cozinha da Cozinha", "membros": "7,2 mil", "casa": True, "cozinha": True},
]
LIBERADO_EM = "2027-01-01"  # a última rodada foi em 25/12/2026; 1 post por semana em cada grupo

TEMAS_CASA = ("travesseiro", "ventilador", "suporte banheiro", "percarbonato", "fita dupla", "mini mop", "air fryer", "lençol",
              "papel de parede", "umidificador", "veda porta", "organizador", "cozinha", "garrafa", "pote", "tapete", "toalha",
              "cortina blackout", "panela", "faca", "escorredor", "porta copos")
TEMAS_COZINHA = ("air fryer", "mini mop", "cozinha", "garrafa", "pote", "panela", "faca", "escorredor", "percarbonato", "porta copos")
FORA = ("natal", "creatina", "whey", "suplemento", "perfume")  # época que passou ou assunto que grupo costuma recusar

ABERTURAS = [
    "Três achados de hoje que valem a olhada 👇",
    "Separei 3 ofertas com preço conferido 🛒",
    "Olha o que apareceu de preço bom hoje:",
    "3 produtos bem avaliados e com desconto hoje ✨",
    "Para quem está procurando preço bom, 3 opções de hoje:",
    "Garimpo do dia: 3 produtos com desconto 🔎",
    "Alguém aqui estava procurando algum destes? Estão com desconto hoje:",
]
BUSCAS = ["achadinhos shopee", "promoções e cupons", "ofertas do dia", "divulgação livre", "links de grupos de whatsapp",
          "achadinhos para casa"]


def _reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def escolher(ofertas: list[dict]) -> list[list[dict]]:
    """3 ofertas por grupo, sem repetir produto entre os grupos nem tema dentro do mesmo post."""
    boas = [o for o in ofertas if o["desconto"] >= 15 and not any(f in (o.get("tema") or "").lower() for f in FORA)]
    usados, saida = set(), []
    # os grupos de cozinha e de casa escolhem primeiro, porque servem menos produtos
    for i in sorted(range(len(GRUPOS)), key=lambda i: (not GRUPOS[i].get("cozinha"), not GRUPOS[i]["casa"])):
        trio, temas, fila = [], set(), boas
        if GRUPOS[i].get("cozinha"):  # produto de cozinha primeiro; se faltar, completa com casa
            fila = sorted(boas, key=lambda o: not any(t in (o.get("tema") or "").lower() for t in TEMAS_COZINHA))
        for o in fila:
            tema = (o.get("tema") or "").lower()
            if o["codigo"] in usados or tema in temas:
                continue
            if GRUPOS[i]["casa"] and not any(t in tema for t in TEMAS_CASA):
                continue
            trio.append(o)
            temas.add(tema)
            if len(trio) == 3:
                break
        usados |= {o["codigo"] for o in trio}
        saida.append((i, trio))
    return [t for _, t in sorted(saida, key=lambda x: x[0])]


def texto(i: int, trio: list[dict], base: str) -> str:
    itens = "\n".join(f"• {nome_curto(o['nome'], o.get('tema') or '')}: a partir de {_reais(o['preco'])}" for o in trio)
    # o robô grava em UTC; vale a conferência mais antiga das três
    visto = min(datetime.fromisoformat(o.get("conferido") or o["data"]) for o in trio) - timedelta(hours=3)
    link = f"{base}/grupo/?fonte=grupos_facebook&utm_campaign={GRUPOS[i]['tag']}"
    return (f"{ABERTURAS[i]}\n\n{itens}\n\nPreços vistos em {visto:%d/%m}, podem mudar.\n\n"
            f"Quem quiser receber ofertas assim todo dia, tem grupo grátis no WhatsApp, e só os administradores postam:\n{link}\n\n"
            f"Os links destes 3 estão em {base.split('//')[-1]}\n(contém links de afiliado)")


def gerar(ofertas: list[dict], cfg: dict, destino: Path):
    base = cfg["pagina_links"].rstrip("/")
    dados = []
    for i, trio in enumerate(escolher(ofertas)):
        if len(trio) < 3:
            print(f"AVISO: sem 3 ofertas para o grupo {GRUPOS[i]['nome']}")
            continue
        g = GRUPOS[i]
        dados.append({"dia": g["dia"], "id": g["id"], "nome": g["nome"], "membros": g["membros"], "texto": texto(i, trio, base),
                      "itens": [{"img": f"/img/{o['codigo']}.jpg", "nome": nome_curto(o["nome"], o.get("tema") or ""),
                                 "preco": _reais(o["preco"])} for o in trio]})
    buscas = "".join(f'<a href="https://www.facebook.com/search/groups?q={urllib.parse.quote(b)}">{html.escape(b)}</a>' for b in BUSCAS)
    pagina = MODELO.replace("__DADOS__", json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")) \
        .replace("__LIBERADO__", LIBERADO_EM).replace("__BUSCAS__", buscas)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")


MODELO = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Post do dia nos grupos do Facebook</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,sans-serif;background:#141414;color:#fff;padding:20px 16px 48px;max-width:560px;margin:0 auto;line-height:1.45}
h1{color:#e8b648;font-size:1.35rem;margin-bottom:4px}h2{color:#e8b648;font-size:1.05rem;margin:28px 0 8px}
p{color:#c4c4c4;font-size:.95rem}.c{background:#222;border-radius:14px;padding:16px;margin-top:14px}
.g{font-weight:700;font-size:1.1rem;overflow-wrap:anywhere}.aviso{background:#3a2f12;color:#ffe2a0;border-radius:10px;padding:10px 12px;margin-top:12px;font-size:.92rem}
img.f{width:100%;border-radius:10px;margin-top:12px;display:block;background:#111;aspect-ratio:4/5}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;font-size:.92rem;color:#ddd;background:#1a1a1a;border-radius:10px;padding:12px;margin-top:12px}
button,a.b{display:block;width:100%;min-height:48px;margin-top:10px;padding:12px;border:0;border-radius:10px;font:inherit;font-weight:700;text-align:center;text-decoration:none;cursor:pointer;background:#e8b648;color:#141414}
a.b{background:#1877f2;color:#fff}button.ok{background:#333;color:#fff}
ol{padding-left:20px;color:#c4c4c4;font-size:.95rem}li{margin-bottom:8px}
.l button{display:flex;justify-content:space-between;gap:12px;background:#222;color:#fff;font-weight:400;text-align:left;margin-top:8px}.l small{color:#aaa;white-space:nowrap}
.l button[aria-pressed=true]{outline:2px solid #e8b648}
.q{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.q a{background:#222;color:#fff;text-decoration:none;padding:12px 14px;border-radius:99px;font-size:.9rem}
</style></head><body>
<h1>Post do dia nos grupos</h1>
<p>Um grupo por dia. Leva cerca de um minuto.</p>
<section class="c" id="post">
  <p id="quando"></p><p class="g" id="nome" style="color:#fff"></p><p id="situacao"></p>
  <div class="aviso" id="aviso" hidden></div>
  <img class="f" id="foto" alt="Foto do post com as três ofertas">
  <button id="salvar">1. Salvar a foto</button>
  <pre id="texto"></pre>
  <button id="copiar">2. Copiar o texto</button>
  <a class="b" id="abrir" target="_blank" rel="noopener">3. Abrir o grupo no Facebook</a>
  <button class="ok" id="feito">4. Já postei</button>
</section>
<h2>Antes de postar</h2>
<ol><li>No Facebook, toque no menu, depois na seta ao lado do seu nome, e escolha <b>Achados do Garimpo</b>. Nunca poste com o perfil pessoal.</li>
<li>Poste só no grupo do dia. O mesmo post em vários grupos seguidos é o que faz o Facebook bloquear.</li>
<li>Se o post sumir ou for recusado, não repita naquele grupo.</li></ol>
<h2>Os 7 grupos da semana</h2><div class="l" id="lista"></div>
<h2>Encontrar grupos novos</h2>
<p>Entre com a Página, no máximo 3 por dia. Vale a pena quando há posts de hoje, os membros postam ofertas e a regra não proíbe links nem divulgação de outro grupo.</p>
<div class="q">__BUSCAS__</div>
<script>
var G=__DADOS__,LIB=new Date("__LIBERADO__T00:00:00"),D=["domingo","segunda","terça","quarta","quinta","sexta","sábado"],SEMANA=6.5*864e5;
var $=function(i){return document.getElementById(i)},atual,arquivo,vez=0;
function lido(id){try{return +localStorage.getItem("fb_"+id)||0}catch(e){return 0}}
function curta(d){return d.toLocaleDateString("pt-BR",{day:"2-digit",month:"2-digit"})}
function foto(url){return new Promise(function(ok){var i=new Image();i.onload=function(){ok(i)};i.onerror=function(){ok(null)};i.src=url})}
function desenhar(g){var minha=++vez;arquivo=null;$("salvar").disabled=true;
 Promise.all(g.itens.map(function(x){return foto(x.img)})).then(function(fs){if(minha!==vez)return;
  var c=document.createElement("canvas");c.width=1080;c.height=1350;var x=c.getContext("2d");
  x.fillStyle="#141414";x.fillRect(0,0,1080,1350);x.textAlign="left";x.fillStyle="#e8b648";x.font="800 58px system-ui,sans-serif";x.fillText("3 achados de hoje",60,108);
  g.itens.forEach(function(it,n){var y=160+n*365;x.fillStyle="#242424";x.fillRect(60,y,960,335);
   if(fs[n])x.drawImage(fs[n],180,230,620,620,75,y+15,305,305);
   x.fillStyle="#fff";x.font="600 42px system-ui,sans-serif";var ls=[""],w=it.nome.split(" ");
   w.forEach(function(p){var t=(ls[ls.length-1]+" "+p).trim();if(x.measureText(t).width>580&&ls[ls.length-1])ls.push(p);else ls[ls.length-1]=t});
   ls.slice(0,3).forEach(function(l,k){x.fillText(l,410,y+68+k*50)});
   x.fillStyle="#bbb";x.font="400 32px system-ui,sans-serif";x.fillText("a partir de",410,y+232);
   x.fillStyle="#e8b648";x.font="800 66px system-ui,sans-serif";x.fillText(it.preco,410,y+300)});
  x.textAlign="center";x.fillStyle="#fff";x.font="600 38px system-ui,sans-serif";x.fillText("Achados do Garimpo · grupo grátis de ofertas",540,1312);
  c.toBlob(function(b){if(minha!==vez)return;arquivo=new File([b],"achados-do-dia.jpg",{type:"image/jpeg"});$("foto").src=URL.createObjectURL(b);$("salvar").disabled=false},"image/jpeg",.9)})}
function mostrar(g){atual=g;var hoje=new Date(),u=lido(g.id),livre=u?new Date(u+SEMANA):null,trava=hoje<LIB?LIB:(livre&&hoje<livre?livre:null);
 $("quando").textContent=(g.dia===hoje.getDay()?"Grupo de hoje, ":"Grupo de ")+D[g.dia];$("nome").textContent=g.nome;
 $("situacao").textContent=g.membros+" membros"+(u?" · último post em "+curta(new Date(u)):"");
 $("aviso").hidden=!trava;if(trava)$("aviso").textContent="Ainda não poste aqui: este grupo já recebeu um post nesta semana. Libera em "+curta(trava)+".";
 $("texto").textContent=g.texto;$("abrir").href="https://www.facebook.com/groups/"+g.id;desenhar(g);lista()}
function lista(){var l=$("lista");l.textContent="";G.forEach(function(g){var b=document.createElement("button"),a=document.createElement("span"),s=document.createElement("small");
 a.textContent=g.nome;s.textContent=D[g.dia];b.append(a,s);b.setAttribute("aria-pressed",g===atual);b.onclick=function(){mostrar(g);scrollTo(0,0)};l.append(b)})}
$("salvar").onclick=function(){if(!arquivo)return;if(navigator.canShare&&navigator.canShare({files:[arquivo]}))navigator.share({files:[arquivo]}).catch(function(){});
 else{var a=document.createElement("a");a.href=$("foto").src;a.download=arquivo.name;a.click()}};
$("copiar").onclick=function(){var b=this;navigator.clipboard.writeText(atual.texto).then(function(){b.textContent="Texto copiado ✓"},function(){b.textContent="Não copiou: selecione o texto acima"});
 setTimeout(function(){b.textContent="2. Copiar o texto"},2500)};
$("feito").onclick=function(){try{localStorage.setItem("fb_"+atual.id,Date.now())}catch(e){}mostrar(atual)};
var h=new Date().getDay();if(G.length)mostrar(G.filter(function(g){return g.dia===h})[0]||G[0]);
</script></body></html>
"""
