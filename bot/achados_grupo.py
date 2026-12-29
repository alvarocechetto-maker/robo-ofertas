"""Vídeo "3 achados da semana": mostra três ofertas e termina chamando para o grupo do WhatsApp.

O Reel de cada dia vende UM produto. Este vende o GRUPO: prova, em uns 20 segundos, o que a pessoa recebe lá dentro.
Sai uma versão por rede, porque o caminho para entrar muda:
  instagram -> "Mande GRUPO no direct" (resposta automática já ligada)
  tiktok    -> endereço na tela (/zap, que conta a origem como TikTok)
O TikTok recebe todo dia (é onde há alcance); o Instagram, só terça, quinta e sábado. Sim do dono em 28/12/2026.

  python bot/achados_grupo.py preparar   gera os vídeos e data/pendente_grupo.json
  python bot/achados_grupo.py publicar   posta pelo Buffer o que foi preparado
"""
import json
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagem  # noqa: E402
import reel  # noqa: E402
from nomes import extenso, nome_curto, reais_falado, teto  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "reels_grupo"
PENDENTE = RAIZ / "data" / "pendente_grupo.json"
HISTORICO = RAIZ / "data" / "videos_grupo.json"
# o mesmo cuidado do Reel do Facebook: nada de suplemento, remédio, adulto ou arma
PROIBIDO = ("creatina", "whey", "suplement", "termog", "pré-treino", "pre-treino", "colágeno", "vitamina", "remédio",
            "emagrec", "anti-idade", "antirrugas", "clareador", "sexual", "erótic", "faca", "canivete", "arma", "airsoft",
            "vape", "cigarro", "cerveja", "vinho")
CHAMADAS = {"instagram": "grupo_ig", "tiktok": "tiktok"}
DIAS = {"instagram": (1, 3, 5)}  # segunda = 0; rede fora daqui sai todo dia


def redes_do_dia(dia) -> dict:
    return {r: c for r, c in CHAMADAS.items() if dia.weekday() in DIAS.get(r, range(7))}


def escolher(estado: dict, ja: set, agora: datetime, n: int = 3) -> list[dict]:
    """Os maiores descontos dos últimos 7 dias que continuam no ar, um por tema, sem repetir os dos últimos vídeos."""
    limite, temas, saida = agora - timedelta(days=7), set(), []
    validas = [o for o in estado["ofertas"]
               if not o.get("fora") and o["codigo"] not in ja and o.get("imagem") and datetime.fromisoformat(o["data"]) > limite
               and not any(t in o["nome"].lower() for t in PROIBIDO)]
    for o in sorted(validas, key=lambda x: x["desconto"], reverse=True):
        if o.get("tema") in temas:
            continue
        temas.add(o.get("tema"))
        saida.append(o)
        if len(saida) == n:
            break
    return sorted(saida, key=lambda x: x["preco"], reverse=True)  # o mais barato fica por último


def escolher_sem_repetir(estado: dict, hist: list, agora: datetime) -> list[dict]:
    """Evita as ofertas dos 3 últimos vídeos; faltando novidade, aceita as mais antigas deles, nunca as do último."""
    for n in (3, 2, 1):
        ofertas = escolher(estado, {c for h in hist[-n:] for c in h["codigos"]}, agora)
        if len(ofertas) == 3:
            break
    return ofertas


class VideoGrupo(reel.Video):
    def __init__(self, ofertas, fotos, chamada, cenas, total):
        nomes = [nome_curto(o["nome"], o.get("tema") or "") for o in ofertas]
        gancho = cenas[0]
        # a base (marca, fundo, legendas, tela final) é a do Reel; só as cenas do meio mudam
        super().__init__(ofertas[-1], ofertas[-1]["codigo"], fotos[-1], chamada, cenas, nomes[-1], total)
        self.g1 = reel.texto([gancho["cima"]], reel.fonte(66, "ExtraBold"))
        self.itens = []
        for n, (o, f, nome) in enumerate(zip(ofertas, fotos, nomes)):
            ls, fn = reel.quebrar(nome, 70, 900)
            foto = reel._dentro(f, reel.LADO).convert("RGBA")
            foto.putalpha(reel.mascara(reel.LADO, reel.LADO, 48))
            self.itens.append({"nome": reel.texto(ls, fn), "foto": foto,
                               "mini": reel._dentro(f, 380).convert("RGBA"),
                               "num": reel.com_sombra(reel.pilula(str(n + 1), reel.fonte(84, "Black"), px=44, py=10), 12, 8, 110),
                               "preco": reel.com_sombra(reel.pilula(reel.reais(o["preco"]), reel.caber(reel.reais(o["preco"]), 104, 700),
                                                                    px=46, py=12), 14, 8, 120)})
            self.itens[-1]["mini"].putalpha(reel.mascara(380, 380, 40))
        self.mini_moldura = reel.com_sombra(reel.placa(396, 396, 46, reel.BRANCO), 18, 12, 130)

    def quadro(self, t):
        atual = [i for i in self.cenas if self.cenas[i]["ini"] <= t][-1]
        if atual in ("busca", "fim"):
            return super().quadro(t)
        p, s = t / self.total, t - self.cenas[atual]["ini"]
        x, y = int(80 * p), int(120 * (1 - p))
        img = self.fundo.crop((x, y, x + reel.W, y + reel.H))
        meio = reel.W / 2
        reel.por(img, self.marca, meio, reel.Y_MARCA)
        if atual == "gancho":
            reel.por(img, self.g1, meio, reel.Y_TITULO + 32)
            reel.por(img, self.g2, meio, reel.Y_TITULO + 150, 0.88 + 0.12 * reel.mola((s + 0.12) / 0.4))
            for n, (cx, cy) in enumerate(((315, 780), (765, 780), (meio, 1215))):
                e = 0.94 + 0.06 * reel.suave((s + 0.1 - n * 0.1) / 0.3)
                reel.por(img, self.mini_moldura, cx, cy, e)
                reel.por(img, self.itens[n]["mini"], cx, cy, e)
        else:
            it = self.itens[int(atual[-1])]
            cy, e = reel.Y_CARTAO + reel.LADO / 2 + 10, 1 + 0.05 * (1 - reel.suave(s / 0.22))
            reel.por(img, it["nome"], meio, reel.Y_TITULO + 110, 1, reel.suave(s / 0.2), 30 * (1 - reel.suave(s / 0.25)))
            reel.por(img, self.moldura, meio, cy, e)
            reel.por(img, it["foto"], meio, cy, e)
            reel.por(img, it["num"], meio - reel.LADO / 2 + 40, reel.Y_CARTAO + 40, reel.mola(s / 0.35))
            ini = self.cenas[atual]["tempos"][-1][0] - self.cenas[atual]["ini"] - 0.15
            reel.por(img, it["preco"], meio, reel.Y_CARTAO + reel.LADO - 40, reel.mola((s - ini) / 0.4))
        self._legenda(img, t)
        reel.por(img, self.aviso, meio, reel.Y_AVISO)
        return img


def roteiro(ofertas: list[dict], chamada: str) -> list[dict]:
    lim = teto(max(o["preco"] for o in ofertas))
    quantos = extenso(len(ofertas))
    cenas = [{"id": "gancho", "cima": f"{len(ofertas)} ACHADOS DA SEMANA", "baixo": f"ATÉ R$ {lim}",
              "partes": [("", f"{quantos.capitalize()} achados da semana, todos até {extenso(lim)} reais.")]}]
    for n, o in enumerate(ofertas):
        nome = nome_curto(o["nome"], o.get("tema") or "")
        cenas.append({"id": f"item{n}", "partes": [(p, p) for p in nome.split()] + [("por", "por"), (reel.reais(o["preco"]), reais_falado(o["preco"]))]})
    cenas += reel.cena_busca(chamada)
    cenas.append({"id": "fim", "partes": [(p, p) for p in ("Todo dia tem mais. " + reel.FIM[chamada]).split()]})
    return cenas


def gerar(ofertas: list[dict], fotos: list[Image.Image], chamada: str, destino: Path) -> float:
    cenas = roteiro(ofertas, chamada)
    with tempfile.TemporaryDirectory() as td:
        total, vozes = reel.narrar(cenas, Path(td))
        v = VideoGrupo(ofertas, [f.convert("RGB") for f in fotos], chamada, cenas, total)
        reel.gravar(v, vozes, destino, ofertas[-1]["codigo"])
    return total


def legendas(ofertas: list[dict], cfg: dict) -> dict:
    import main as robo
    linhas = "\n".join(f"{n + 1}. {nome_curto(o['nome'], o.get('tema') or '')}: {reel.reais(o['preco'])} (oferta #{o['codigo']})"
                       for n, o in enumerate(ofertas))
    site = cfg["pagina_links"].rstrip("/").replace("https://", "")
    pe = "⚠️ Preço pode mudar. #publi com link de afiliado."
    return {
        "instagram": f"{len(ofertas)} achados da semana 👇\n\n{linhas}\n\n{robo.CONVITE_IG}\n{robo.convite_busca(cfg)}\n🛒 Links das ofertas: {site}\n📌 Envie para quem vai gostar.\n"
                     f"{pe}\n\n#achadosdogarimpo #achadinhos #achadosshopee #ofertas",
        "tiktok": f"{len(ofertas)} achados da semana 👇\n{linhas}\n\n{robo.convite_tiktok(cfg)}\n{pe} #achadinhos #achadosshopee #ofertas",
    }


def preparar(agora: datetime | None = None):
    agora = agora or datetime.now()
    cfg = yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))
    estado = json.loads((RAIZ / "data" / "estado.json").read_text(encoding="utf-8"))
    hist = json.loads(HISTORICO.read_text(encoding="utf-8")) if HISTORICO.exists() else []
    dia = (datetime.now(timezone.utc) - timedelta(hours=3)).date()
    hoje = dia.isoformat()
    PENDENTE.write_text("[]", encoding="utf-8")
    if any(h["dia"] == hoje for h in hist):
        print("O vídeo do grupo de hoje já saiu.")
        return
    ofertas = escolher_sem_repetir(estado, hist, agora)
    if len(ofertas) < 3:
        print(f"Só {len(ofertas)} ofertas novas nesta semana; o vídeo do grupo fica para a próxima rodada.")
        return
    fotos = [imagem.baixar_foto(o["imagem"]) for o in ofertas]
    leg, pend = legendas(ofertas, cfg), []
    for rede, chamada in redes_do_dia(dia).items():
        destino = PASTA / f"{hoje}_{rede}.mp4"
        print(f"{destino.name}: {gerar(ofertas, fotos, chamada, destino):.1f} s")
        pend.append({"rede": rede, "arquivo": f"reels_grupo/{destino.name}", "legenda": leg[rede]})
    for velho in sorted(PASTA.glob("*.mp4"))[:-6]:
        velho.unlink()
    PENDENTE.write_text(json.dumps(pend, ensure_ascii=False, indent=2), encoding="utf-8")
    hist.append({"dia": hoje, "codigos": [o["codigo"] for o in ofertas]})
    HISTORICO.write_text(json.dumps(hist[-60:], ensure_ascii=False, indent=2), encoding="utf-8")


def publicar():
    import buffer
    import main as robo
    base = robo.carregar_cfg()["pagina_links"].rstrip("/")
    pend = json.loads(PENDENTE.read_text(encoding="utf-8")) if PENDENTE.exists() else []
    PENDENTE.write_text("[]", encoding="utf-8")  # esvazia antes: uma nova tentativa nunca posta em dobro
    falhas = 0
    for item in pend:
        url = f"{base}/{item['arquivo']}"
        try:
            robo.esperar_url(url)
            if item["rede"] == "instagram":
                pid = buffer.publicar_instagram([url], item["legenda"], "reel", video=True)
            else:
                pid = buffer.publicar_video(url, item["legenda"])
            print(f"Vídeo do grupo no {item['rede']}: {pid}")
        except Exception as e:  # uma rede não derruba a outra
            falhas += 1
            print(f"AVISO: vídeo do grupo não saiu no {item['rede']}: {e}")
    if falhas and falhas == len(pend):
        raise SystemExit("O vídeo do grupo não saiu em nenhuma rede.")


if __name__ == "__main__":
    {"preparar": preparar, "publicar": publicar}[sys.argv[1]]()
