"""Idiomas do simulador: idioma atual, tradução de textos, datas e formato do dinheiro.

Cada idioma está ligado a um país (moeda + salário mínimo usado no banco).
Os textos do código continuam em português: t("Bloquear sessão") devolve a versão no idioma atual.
"""
from collections import namedtuple

from nucleo.traducoes import INGLES_BRITANICO, ORDEM, TEXTOS

# salario e passo estão em centavos. `passo` = arredondamento dos preços da loja naquela moeda.
# formato: como escrever o valor; milhar/decimal: separadores; casas: casas decimais exibidas.
Idioma = namedtuple("Idioma", "nome pais moeda salario passo formato milhar decimal casas data")

IDIOMAS = {
    "pt-BR": Idioma("Português (BR)", "Brasil", "Real", 1743_00, 1_00, "R$ {}", ".", ",", 2, "%d/%m/%Y"),
    "en-US": Idioma("English (US)", "Estados Unidos", "Dólar americano", 1160_00, 1_00, "${}", ",", ".", 2, "%m/%d/%Y"),
    "en-GB": Idioma("English (UK)", "Reino Unido", "Libra esterlina", 2290_00, 1_00, "£{}", ",", ".", 2, "%d/%m/%Y"),
    "zh-CN": Idioma("中文（普通话）", "China", "Yuan", 2740_00, 1_00, "¥{}", ",", ".", 2, "%Y/%m/%d"),
    "ja-JP": Idioma("日本語", "Japão", "Iene", 188320_00, 100_00, "¥{}", ",", ".", 0, "%Y/%m/%d"),
    "ru-RU": Idioma("Русский", "Rússia", "Rublo", 28935_00, 10_00, "{} ₽", "\u00a0", ",", 2, "%d.%m.%Y"),
    "de-DE": Idioma("Deutsch", "Alemanha", "Euro", 2214_33, 1_00, "{} €", ".", ",", 2, "%d.%m.%Y"),
}
PADRAO = "pt-BR"
_atual = PADRAO


def atual():
    """Código do idioma em uso (ex.: 'pt-BR')."""
    return _atual


def dados(codigo=None):
    return IDIOMAS[codigo or _atual]


def definir(codigo):
    global _atual
    if codigo not in IDIOMAS:
        raise ValueError(f"Idioma desconhecido: {codigo}")
    _atual = codigo


def t(texto, **valores):
    """Traduz `texto` (em português) e preenche os {campos}. Sem tradução, fica em português."""
    if _atual != "pt-BR":
        lingua = _atual[:2]
        traduzido = INGLES_BRITANICO.get(texto) if _atual == "en-GB" else None
        if traduzido is None and texto in TEXTOS:
            traduzido = TEXTOS[texto][ORDEM.index(lingua)]
        texto = traduzido or texto
    return texto.format(**valores) if valores else texto


def data(d):
    return d.strftime(dados().data)


def dinheiro(centavos, codigo=None):
    """1743_00 -> 'R$ 1.743,00' (no formato do país do idioma)."""
    i = dados(codigo)
    inteiro, resto = divmod(abs(centavos), 100)
    texto = f"{inteiro:,}".replace(",", i.milhar)
    if i.casas:
        texto += f"{i.decimal}{resto:02d}"
    return ("-" if centavos < 0 else "") + i.formato.format(texto)
