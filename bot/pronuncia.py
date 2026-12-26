"""Pronúncia da narração (voz do edge-tts), usada por bot/reel.py e estudio/render_short.py.

falado(texto) devolve o texto como a voz deve ler: medidas por extenso, siglas soletradas e palavras estrangeiras na
grafia que a voz lê certo. A legenda continua sempre com a grafia original. Palavra saindo errada: acrescente em PALAVRAS.

A voz engole a última sílaba fraca ("Xópi" soa "shop", "story" soa "show"): por isso a sílaba vai separada ("Xó pi").
"""
import re

from nomes import extenso

# em minúsculas; vale para qualquer combinação de maiúsculas
PALAVRAS = {
    "shopee": "Xó pi", "story": "istó ri", "stories": "istó ris", "whatsapp": "Uótsap", "promo": "promo",
    "led": "lédi", "leds": "lédis", "body": "Bódi", "splash": "Spléch", "mop": "mó pi", "colcha": "côl cha", "colchas": "côl chas", "airfryer": "air fryer",
    "necessaire": "necessér", "necessaires": "necessér",
    # siglas
    "tws": "tê dábliu ésse", "usb": "u ésse bê", "rgb": "érre gê bê", "pvc": "pê vê cê", "pva": "pê vê á", "pu": "pê u",
    "uv": "u vê", "hd": "agá dê", "tv": "tevê", "gps": "gê pê ésse", "nfc": "ene éfe cê", "abs": "á bê ésse",
    "3d": "três dê", "5d": "cinco dê",
    # títulos da Shopee escritos sem acento
    "lencol": "lençol", "lencois": "lençóis", "rapido": "rápido", "relogio": "relógio", "termica": "térmica",
    "termico": "térmico", "eletrica": "elétrica", "eletrico": "elétrico", "ortopedica": "ortopédica", "oleo": "óleo",
}
UNIDADES = {
    "w": ("watt", "watts"), "v": ("volt", "volts"), "kg": ("quilo", "quilos"), "g": ("grama", "gramas"),
    "mg": ("miligrama", "miligramas"), "ml": ("mililitro", "mililitros"), "l": ("litro", "litros"),
    "mm": ("milímetro", "milímetros"), "cm": ("centímetro", "centímetros"), "m": ("metro", "metros"),
}
LETRAS = dict(zip("abcdefghijklmnopqrstuvwxyz", (
    "á bê cê dê é éfe gê agá i jota cá éle ême ene ó pê quê érre ésse tê u vê dábliu xis ípsilon zê").split()))
FEMININAS = r"(?=\s+(?:pe[çc]as|bolsas|unidades|formas|caixas|garrafas|toalhas|fronhas|cortinas|luzes|fitas|pulseiras|x[íi]caras)\b)"


def _numero(txt: str) -> str:
    inteiro, _, dec = txt.replace(".", ",").partition(",")
    dec = dec.rstrip("0")
    if not dec:
        return extenso(int(inteiro))
    zeros = len(dec) - len(dec.lstrip("0"))
    return f"{extenso(int(inteiro))} vírgula {'zero ' * zeros}{extenso(int(dec))}"


def _medida(m):
    n, un = m[1], UNIDADES[m[2].lower()]
    return f"{_numero(n)} {un[0] if n == '1' else un[1]}"


def _modelo(m):
    """P47 -> pê quarenta e sete."""
    return " ".join(LETRAS[c] for c in m[1].lower()) + " " + extenso(int(m[2]))


def falado(texto: str) -> str:
    t = re.sub(r"\bc/\s*", "com ", texto, flags=re.I)
    t = re.sub(r"\b(\d+)\s*x\s*(\d+)(?=\s?(?:mm|cm|m)?\b)", r"\1 por \2", t, flags=re.I)
    t = re.sub(r"(?<![\w.,])(\d{1,6}(?:[.,]\d{1,2})?)\s?(kg|mg|ml|mm|cm|w|v|g|l|m)\b", _medida, t, flags=re.I)
    t = re.sub(r"\b2" + FEMININAS, "duas", t, flags=re.I)
    t = re.sub(r"\b([A-Za-z]{1,3})(\d{1,3})\b", _modelo, t)
    return re.sub(r"\w+", lambda m: PALAVRAS.get(m[0].lower(), m[0]), t)
