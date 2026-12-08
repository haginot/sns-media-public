# -*- coding: utf-8 -*-
"""Build logo (square), wordmark, email banner for JA / EN."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from brand_lib import *

OUT = BRAND


def draw_center_text(d, cx, cy, text, f, fill, tracking=0):
    if tracking == 0:
        bbox = d.textbbox((0, 0), text, font=f)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        d.text((cx - w / 2 - bbox[0], cy - h / 2 - bbox[1]), text, font=f, fill=fill)
        return w
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    bbox = d.textbbox((0, 0), text, font=f)
    h = bbox[3] - bbox[1]
    for ch, cw in zip(text, widths):
        d.text((x, cy - h / 2 - bbox[1]), ch, font=f, fill=fill)
        x += cw + tracking
    return total


def logo_square(lang, size=1024):
    img = navy_bg(size, size).convert("RGBA")
    # faint orbit ring behind symbol
    ring = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    r = size * 0.36
    cx, cy = size / 2, size * 0.41
    rd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=CYAN + (38,), width=3)
    img.alpha_composite(ring)
    paste_symbol(img, cx, cy, int(size * 0.56))
    d = ImageDraw.Draw(img)
    name = NAMES[lang]
    if lang == "ja":
        f = font("ja", int(size * 0.105))
        draw_center_text(d, size / 2, size * 0.815, name, f, WHITE, tracking=size * 0.006)
    else:
        f = font("en", int(size * 0.098), "semibold")
        draw_center_text(d, size / 2, size * 0.815, name, f, WHITE, tracking=size * 0.002)
    # thin cyan rule under the name
    rule_w = size * 0.16
    y = size * 0.905
    d.rounded_rectangle((size / 2 - rule_w / 2, y, size / 2 + rule_w / 2, y + 6), radius=3, fill=CYAN)
    return img.convert("RGB")


def lockup_horizontal(lang, w, h, sym_ratio=0.74, left_ratio=None):
    """Symbol left + name right, optically centered group."""
    img = navy_bg(w, h).convert("RGBA")
    d = ImageDraw.Draw(img)
    sym_size = int(h * sym_ratio)
    name = NAMES[lang]
    if lang == "ja":
        f = font("ja", int(h * 0.50))
        tracking = h * 0.02
    else:
        f = font("en", int(h * 0.50), "semibold")
        tracking = h * 0.005
    widths = [d.textlength(ch, font=f) for ch in name]
    text_w = sum(widths) + tracking * (len(name) - 1)
    gap = h * 0.16
    group_w = sym_size + gap + text_w
    x0 = (w - group_w) / 2
    paste_symbol(img, x0 + sym_size / 2, h / 2, sym_size)
    d = ImageDraw.Draw(img)
    bbox = d.textbbox((0, 0), name, font=f)
    th = bbox[3] - bbox[1]
    x = x0 + sym_size + gap
    for ch, cw in zip(name, widths):
        d.text((x, h / 2 - th / 2 - bbox[1]), ch, font=f, fill=WHITE)
        x += cw + tracking
    return img.convert("RGB")


if __name__ == "__main__":
    for lang in ("ja", "en"):
        logo_square(lang).save(OUT / f"logo_{lang}.png")
        lockup_horizontal(lang, 1344, 256, sym_ratio=0.78).save(OUT / f"wordmark_{lang}.png")
        lockup_horizontal(lang, 1100, 220, sym_ratio=0.76).save(OUT / f"email_banner_{lang}.png")
        print("built", lang)
