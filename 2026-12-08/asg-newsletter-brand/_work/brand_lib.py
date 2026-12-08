# -*- coding: utf-8 -*-
"""Shared helpers for the AIシグナル通信 / AI Signal Brief brand set."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent          # .../brand/_work
BRAND = HERE.parent                               # .../brand

NAVY = (11, 30, 58)          # #0B1E3A
NAVY_DEEP = (7, 20, 40)      # #071428
CYAN = (63, 224, 242)        # #3FE0F2
CYAN_SOFT = (150, 236, 247)
WHITE = (240, 247, 252)
ORANGE = (255, 138, 31)      # #FF8A1F  new-arrival badge only

CJK_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CJK_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
PLEX = "/usr/share/fonts/truetype/sand-box/google/IBM Plex Sans/IBMPlexSans-VariableFont_wdth,wght.ttf"

NAMES = {"ja": "AIシグナル通信", "en": "AI Signal Brief"}


def font(lang, size, weight="bold"):
    if lang == "ja":
        return ImageFont.truetype(CJK_BOLD if weight == "bold" else CJK_REG, size, index=0)
    f = ImageFont.truetype(PLEX, size)
    f.set_variation_by_name({"bold": "Bold", "semibold": "SemiBold", "medium": "Medium"}.get(weight, "Regular"))
    return f


_SYM = None


def symbol():
    global _SYM
    if _SYM is None:
        _SYM = Image.open(HERE / "symbol_transparent.png").convert("RGBA")
    return _SYM


def paste_symbol(canvas, cx, cy, size):
    """Paste the network symbol centered at (cx, cy) with given pixel size."""
    s = symbol().resize((size, size), Image.Resampling.LANCZOS)
    canvas.paste(s, (int(round(cx - size / 2)), int(round(cy - size / 2))), s)


def navy_bg(w, h, vignette=True):
    img = Image.new("RGB", (w, h), NAVY)
    if vignette:
        # subtle radial lift toward upper-left, darker corners — calm news feel
        g = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(g)
        cx, cy = w * 0.35, h * 0.4
        steps = 40
        maxr = (w ** 2 + h ** 2) ** 0.5
        for i in range(steps, 0, -1):
            r = maxr * i / steps
            val = int(34 * (1 - i / steps))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=val)
        g = g.filter(ImageFilter.GaussianBlur(w / 40))
        lift = Image.new("RGB", (w, h), (22, 52, 92))
        img = Image.composite(lift, img, g)
    return img


def network_decor(w, h, nodes, edges, opacity=70, node_r=7, lw=2, hub=None):
    """Faint decorative network (dots + lines). nodes: list of (x,y)."""
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    col = CYAN + (opacity,)
    for a, b in edges:
        d.line((nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1]), fill=col, width=lw)
    for i, (x, y) in enumerate(nodes):
        r = node_r
        d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=lw)
    if hub is not None:
        x, y = nodes[hub]
        r = node_r * 1.6
        d.ellipse((x - r, y - r, x + r, y + r), fill=CYAN + (min(255, opacity + 60),))
    return layer
