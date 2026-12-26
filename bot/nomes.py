"""Nome curto do produto (os títulos da Shopee são listas de palavras-chave) e números por extenso para a narração."""
import re

LIGA = {"de", "da", "do", "das", "dos", "para", "pra", "com", "sem", "e", "em", "a", "o", "à", "ao", "por", "no", "na",
        "tipo", "estilo", "ou"}
# palavras que só enchem o título; o nome curto termina antes delas
CORTA = {"original", "originais", "oficial", "promoção", "novo", "nova", "pronta", "entrega", "envio", "imediato", "atacado",
         "premium", "top", "qualidade", "alta", "luxo", "barato", "oferta", "lançamento", "acessível", "masculino", "feminino",
         "unissex", "homens", "mulheres", "dia", "kit6"}
# não podem ficar por último (o corte deixaria a frase pela metade)
PONTA = LIGA | {"tira", "prova", "ponto", "extra", "festa", "super", "fácil", "metros", "extensões", "unidades", "pares",
                "ideal", "várias", "alto", "mais", "kit"}
SIGLAS = {"LED", "RGB", "TWS", "USB", "PVC", "HD", "TV", "UV", "3D", "ABS", "NFC", "GPS"}


def nome_curto(nome: str, tema: str = "", max_letras: int = 36, max_palavras: int = 6) -> str:
    nome = re.sub(r"[^\w\s%+\-/.,|()ºª°'’&]", " ", nome).replace("_", " ")
    nome = re.sub(r"^\s*(20\d\d|promoção|oferta|novo|nova)\s+", "", nome, flags=re.I)
    nome = re.sub(r"^\s*(kit\s+)?\d+\s*(ou|a|/)\s*\d+\s+(unidades\s+de\s+)?", "", nome, flags=re.I)
    partes = [p.strip() for p in re.split(r"\s*[|,()/]\s*|\s+-\s+", nome) if p.strip()]
    base = partes[0] if partes else nome.strip()
    if len(base.split()) < 2 and len(partes) > 1:
        base += " " + partes[1]
    saida = []
    for p in base.split():
        if saida and (p.lower() in CORTA) and len(saida) >= 2:
            break
        if len(saida) >= max_palavras or len(" ".join(saida + [p])) > max_letras:
            break
        if p.lower() in LIGA and saida:
            p = p.lower()
        elif p.upper() in SIGLAS:
            p = p.upper()
        elif not re.search(r"\d", p):
            p = p[:1].upper() + p[1:].lower()
        saida.append(p)
    while len(saida) > 1 and (saida[-1].lower().strip(".") in PONTA or re.fullmatch(r"[\d.]+|[A-Za-z]", saida[-1])):
        saida.pop()
    curto = " ".join(saida)
    if len(curto) < 7 and tema:  # título ruim demais: usa o tema da busca
        curto = tema[:1].upper() + tema[1:]
    return curto or nome[:max_letras]


_U = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze", "treze",
      "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]
_D = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]
_C = ["", "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos", "seiscentos", "setecentos", "oitocentos",
      "novecentos"]


def extenso(n: int) -> str:
    if n < 20:
        return _U[n]
    if n < 100:
        return _D[n // 10] + (f" e {_U[n % 10]}" if n % 10 else "")
    if n == 100:
        return "cem"
    if n < 1000:
        return _C[n // 100] + (f" e {extenso(n % 100)}" if n % 100 else "")
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        t = "mil" if m == 1 else f"{extenso(m)} mil"
        if r:
            t += (" e " if r < 100 or r % 100 == 0 else " ") + extenso(r)
        return t
    return str(n)


def reais_falado(v: float) -> str:
    r, c = divmod(round(v * 100), 100)
    partes = []
    if r:
        partes.append(f"{extenso(r)} {'real' if r == 1 else 'reais'}")
    if c:
        partes.append(extenso(c) + (" centavos" if c < 10 or not r else ""))  # "cinco reais e cinco" confunde
    return " e ".join(partes) or "zero reais"


def teto(preco: float) -> int:
    """Menor valor redondo ACIMA do preço ("por menos de R$ X")."""
    for t in (5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 800, 1000):
        if preco < t:
            return t
    return (int(preco) // 500 + 1) * 500


def vendidos(n: int) -> tuple[str, str]:
    """(escrito, falado), sempre arredondado para baixo."""
    if n >= 1000:
        k = n // 1000
        return f"+{k} mil", f"mais de {extenso(k * 1000)}"
    k = n // 100 * 100
    return (f"+{k}", f"mais de {extenso(k)}") if k else ("", "")
