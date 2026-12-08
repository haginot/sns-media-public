# -*- coding: utf-8 -*-
"""Background template for issue thumbnails (1200x630). Fixed brand lockup + faint network."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand_lib import *

W, H = 1200, 630
SAFE = int(round(W * 0.08))  # 96


def build(lang):
    img = navy_bg(W, H).convert("RGBA")
    # faint network on the right, partly off-canvas
    nodes = [
        (1380, 150),   # 0 off right
        (1190, 30),    # 1 off top
        (1140, 270),   # 2
        (1290, 360),   # 3
        (1300, 590),   # 4
        (1130, 560),   # 5
        (1035, 440),   # 6  leftmost node, kept right of the headline limit
        (1060, 680),   # 7 off bottom
    ]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (4, 5), (5, 6), (2, 6), (5, 7), (4, 7)]
    deco = network_decor(W, H, nodes, edges, opacity=58, node_r=11, lw=3)
    # fade the decoration toward the left so text area stays clean
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(W):
        a = 0 if x < 1000 else int(255 * min(1, (x - 1000) / 80))
        fd.line((x, 0, x, H), fill=a)
    deco.putalpha(Image.frombytes("L", (W, H), bytes(
        int(p * m / 255) for p, m in zip(deco.getchannel("A").tobytes(), fade.tobytes()))))
    img.alpha_composite(deco)

    d = ImageDraw.Draw(img)
    # brand lockup top-left
    sym = 76
    cx = SAFE + sym / 2
    cy = 58 + sym / 2
    paste_symbol(img, cx, cy, sym)
    d = ImageDraw.Draw(img)
    name = NAMES[lang]
    f = font(lang, 40, "bold" if lang == "ja" else "semibold")
    bbox = d.textbbox((0, 0), name, font=f)
    d.text((SAFE + sym + 20, cy - (bbox[3] - bbox[1]) / 2 - bbox[1]), name, font=f, fill=WHITE)
    # thin cyan rule separating header row from headline
    d.rectangle((SAFE, 176, W - SAFE, 178), fill=CYAN + (70,))
    return img.convert("RGB")


if __name__ == "__main__":
    out = BRAND / "templates"
    out.mkdir(exist_ok=True)
    for lang in ("ja", "en"):
        build(lang).save(out / f"thumb_bg_{lang}.png")
        print("bg", lang)
