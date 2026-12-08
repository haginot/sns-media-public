# -*- coding: utf-8 -*-
"""Typesetting helpers for the magazine-style redesign (生成り地・墨文字・朱の差し色)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SHIPPORI_R = str(HERE / "fonts" / "ShipporiMincho-Regular.ttf")
SHIPPORI_M = str(HERE / "fonts" / "ShipporiMincho-Medium.ttf")
INTER = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
RAQM = ImageFont.Layout.RAQM

PAPER = (245, 241, 232)     # 生成りの白
INK = (27, 25, 23)          # 墨
INK_SOFT = (92, 86, 78)     # 小さな付帯情報
RULE = (27, 25, 23)
VERMILION = (196, 62, 38)   # 朱


def F(path, size, weight=None):
    f = ImageFont.truetype(path, size, layout_engine=RAQM)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def paper(w, h, texture=True):
    img = Image.new("RGB", (w, h), PAPER)
    if texture:
        # very subtle paper grain
        import random
        rnd = random.Random(7)
        noise = Image.effect_noise((w, h), 18).convert("L")
        dark = Image.new("RGB", (w, h), (228, 222, 210))
        img = Image.composite(dark, img, noise.point(lambda v: int(max(0, v - 128) * 0.18)))
    return img


def ink_bbox(text, f):
    """Ink bounding box relative to the baseline origin used by anchor='ls'."""
    return f.getbbox(text, anchor="ls")


def run_width(text, f, tracking=0.0):
    """Width of a run with extra tracking (em fraction) between characters."""
    if not text:
        return 0
    w = f.getlength(text)
    return w + tracking * f.size * (len(text) - 1)


def draw_run(d, x, baseline, text, f, fill, tracking=0.0):
    """Draw text on a baseline; tracking in em. Returns advance width."""
    if tracking == 0:
        d.text((x, baseline), text, font=f, fill=fill, anchor="ls")
        return f.getlength(text)
    cx = x
    for i, ch in enumerate(text):
        d.text((cx, baseline), ch, font=f, fill=fill, anchor="ls")
        cx += f.getlength(ch) + tracking * f.size
    return cx - x - tracking * f.size


def draw_centered(d, cx, baseline, text, f, fill, tracking=0.0):
    w = run_width(text, f, tracking)
    return draw_run(d, cx - w / 2, baseline, text, f, fill, tracking)


def vcenter_baseline(f, text, cy):
    """Baseline so that the ink of `text` is vertically centered on cy."""
    x0, y0, x1, y1 = ink_bbox(text, f)
    return cy - (y0 + y1) / 2


def hairline(d, x0, x1, y, fill=RULE, width=1):
    d.rectangle((x0, y, x1, y + width - 1), fill=fill)


def waveform(d, x0, x1, cy, amp, color, width=2, cycles=2.0, dots=True):
    """One thin signal waveform (damped sine), drawn as a polyline."""
    n = 400
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        env = math.sin(math.pi * t) ** 0.6  # fade at both ends
        y = cy - amp * env * math.sin(2 * math.pi * cycles * t)
        pts.append((x, y))
    d.line(pts, fill=color, width=width, joint="curve")
    if dots:
        r = width * 1.6
        for (x, y) in (pts[0], pts[-1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=color)
