from pathlib import Path

from qgis.PyQt.QtGui import QFont, QFontInfo


ICON_PATH = str(Path(__file__).with_name("icon.png"))

ANCHORS = (
    "Top left", "Top centre", "Top right",
    "Middle left", "Centre", "Middle right",
    "Bottom left", "Bottom centre", "Bottom right",
)
CENTRE = ANCHORS.index("Centre")

METRES_PER_UNIT = {
    "m": 1.0,
    "km": 1000.0,
    "cm": 0.01,
    "mm": 0.001,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
    "in": 0.0254,
}

# One greeting per language. Qt can fall back to installed fonts for other scripts.
GREETINGS = (
    "こんにちは", "Hello", "你好", "안녕하세요", "Hola", "Bonjour",
    "Hallo", "Ciao", "Olá", "Hoi", "Hej", "Hei", "Moi", "Góðan dag",
    "Cześć", "Ahoj", "Dobrý deň", "Szia", "Salut", "Здравейте",
    "Здраво", "Bok", "Živjo", "Përshëndetje", "Γεια σας", "Merhaba",
    "Բարև", "გამარჯობა", "Привет", "Привіт", "Прывітанне", "Labas",
    "Sveiki", "Tere", "Dia dhuit", "Shwmae", "Kaixo", "Salam",
    "שלום", "مرحبًا", "درود", "ہیلو", "नमस्ते", "নমস্কার",
    "வணக்கம்", "నమస్కారం", "สวัสดี", "Xin chào", "Kumusta", "Habari",
)


def default_font():
    """Prefer installed sans-serif fonts with consistent cross-platform metrics."""
    for family in ("Arial", "Liberation Sans", "DejaVu Sans"):
        font = QFont(family)
        if QFontInfo(font).family().casefold() == family.casefold():
            return font

    font = QFont()
    font.setStyleHint(QFont.StyleHint.SansSerif)
    return QFont(QFontInfo(font).family())
