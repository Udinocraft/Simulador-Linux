"""Relógio com fusos horários (usado no topo da área de trabalho)."""
import unicodedata
from datetime import datetime, timedelta, timezone

from nucleo import idiomas
from nucleo.idiomas import t

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

# (nome exibido, fuso IANA, deslocamento aproximado de reserva em horas)
CIDADES = [
    ("Brasília", "America/Sao_Paulo", -3),
    ("Paris", "Europe/Paris", 1),
    ("Pequim (Beijing)", "Asia/Shanghai", 8),
    ("Tóquio (Tokyo)", "Asia/Tokyo", 9),
    ("Moscou (Moscow)", "Europe/Moscow", 3),
    ("Washington, D.C.", "America/New_York", -5),
    ("Berlim (Berlin)", "Europe/Berlin", 1),
    ("Londres (London)", "Europe/London", 0),
]
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def preencher(texto, largura):
    """Completa com espaços até `largura` colunas (letras chinesas/japonesas ocupam 2 colunas)."""
    ocupadas = sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in texto)
    return texto + " " * max(0, largura - ocupadas)


def _fuso(nome, reserva):
    """Usa o banco de fusos do sistema; sem ele (ex.: Windows sem 'tzdata'), usa o deslocamento fixo."""
    try:
        return ZoneInfo(nome)
    except Exception:  # noqa: BLE001
        return timezone(timedelta(hours=reserva))


class Relogio:
    def __init__(self):
        self.indice = 0
        self._fusos = [_fuso(n, r) for _, n, r in CIDADES]

    @property
    def cidade(self):
        return CIDADES[self.indice][0]

    def escolher(self, indice):
        self.indice = indice

    def agora(self, indice=None):
        i = self.indice if indice is None else indice
        return datetime.now(self._fusos[i])

    def hora(self, indice=None):
        return self.agora(indice).strftime("%H:%M:%S")

    def data_extenso(self):
        a = self.agora()
        return f"{t(DIAS[a.weekday()])}, {idiomas.data(a)}"