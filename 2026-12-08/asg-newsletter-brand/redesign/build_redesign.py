# -*- coding: utf-8 -*-
"""雑誌表紙風リデザイン（日本語）：ロゴ2種（文字のみ / モノグラムS）＋朝刊サムネイル2種。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from typeset import *  # noqa

OUT = HERE
NAME = "AIシグナル通信"
HEADLINE_1 = "大手半導体メーカー、"          # B案の改行位置（文節）
HEADLINE_2 = "推論向けの新型チップを発表"
HEADLINE = HEADLINE_1 + HEADLINE_2
NO = "No.001"
DATE = "2026年12月9日（水）"
EDITION = "朝刊"


# ---------------- logos (1024×1024) ----------------

def logo_text():
    """文字だけのロゴ：題字1行＋細い罫線1本。左右の余白は8%以上。"""
    S = 1024
    img = paper(S, S)
    d = ImageDraw.Draw(img)
    size, tr = 112, 0.05
    f = F(SHIPPORI_R, size)
    while run_width(NAME, f, tr) > S * 0.80:
        size -= 2
        f = F(SHIPPORI_R, size)
    x0, y0, x1, y1 = ink_bbox(NAME, f)
    base = S / 2 - (y0 + y1) / 2 - 26   # 罫線ぶん少し上へ
    w = draw_centered(d, S / 2, base, NAME, f, INK, tracking=tr)
    rule_w = w * 0.36
    hairline(d, S / 2 - rule_w / 2, S / 2 + rule_w / 2, base + y1 + 58, INK, 2)
    return img


def logo_monogram():
    S = 1024
    img = paper(S, S)
    d = ImageDraw.Draw(img)
    fs = F(SHIPPORI_R, 330)
    sb = vcenter_baseline(fs, "S", 392)
    draw_centered(d, S / 2, sb, "S", fs, INK)
    x0, y0, x1, y1 = ink_bbox("S", fs)
    s_bottom = sb + y1
    rule_y = s_bottom + 70
    hairline(d, S / 2 - 150, S / 2 + 150, rule_y, INK, 2)
    fn = F(SHIPPORI_R, 84)
    draw_centered(d, S / 2, rule_y + 2 + 118, NAME, fn, INK, tracking=0.08)
    return img


# ---------------- thumbnails (1200×630) ----------------

W, H = 1200, 630
MX = 96   # 8%


def meta_items_width(f, items, gap=26):
    widths = [run_width(t, f, 0.06) for t, _ in items]
    return sum(widths) + (len(items) - 1) * 2 * gap, widths


def draw_meta(d, x, baseline, f, items, gap=26):
    """items: (text, color). Separated by a short drawn hairline (no glyph dependency)."""
    total, widths = meta_items_width(f, items, gap)
    for i, (t, c) in enumerate(items):
        draw_run(d, x, baseline, t, f, c, tracking=0.06)
        x += widths[i]
        if i < len(items) - 1:
            sx = x + gap
            top = baseline - f.size * 0.78
            bot = baseline + f.size * 0.12
            d.rectangle((sx, top, sx, bot), fill=(176, 168, 156))
            x += 2 * gap
    return total


def thumb_a():
    """A案：上に題字と付帯情報を左右に置き、細い罫線1本。見出しは左揃えの大きな明朝2行。"""
    img = paper(W, H)
    d = ImageDraw.Draw(img)
    # header
    fm = F(SHIPPORI_M, 44)
    hb = 118
    draw_run(d, MX, hb, NAME, fm, INK, tracking=0.05)
    fmeta = F(SHIPPORI_R, 25)
    items = [(NO, INK_SOFT), (DATE, INK_SOFT), (EDITION, VERMILION)]
    total, _ = meta_items_width(fmeta, items)
    # 付帯情報のインク中心を題字のインク中心にそろえる
    mx0, my0, mx1, my1 = ink_bbox(NAME, fm)
    mast_c = hb + (my0 + my1) / 2
    ix0, iy0, ix1, iy1 = ink_bbox(NO + DATE + EDITION, fmeta)
    draw_meta(d, W - MX - total, mast_c - (iy0 + iy1) / 2, fmeta, items)
    # one thin rule
    hairline(d, MX, W - MX, 150, INK, 1)
    # headline, two lines, left aligned; shrink until it fits the right margin
    lines = [HEADLINE_1, HEADLINE_2]
    size = 92
    while size > 48:
        fh = F(SHIPPORI_R, size)
        if max(run_width(ln, fh, 0.02) for ln in lines) <= W - 2 * MX:
            break
        size -= 2
    lh = int(size * 1.46)
    top, bottom = 151, H - 56
    block = lh + size * 0.86
    first_base = top + ((bottom - top) - block) / 2 + size * 0.86
    for i, ln in enumerate(lines):
        draw_run(d, MX - size * 0.04, first_base + i * lh, ln, fh, INK, tracking=0.02)
    print("A headline size", size)
    return img


def thumb_b():
    """B案：題字を上中央に置き、その下に細い罫線1本。見出しは中央揃えの大きな明朝2行。付帯情報は下中央。"""
    img = paper(W, H)
    d = ImageDraw.Draw(img)
    fm = F(SHIPPORI_M, 46)
    draw_centered(d, W / 2, 112, NAME, fm, INK, tracking=0.08)
    hairline(d, MX, W - MX, 146, INK, 1)
    lines = [HEADLINE_1, HEADLINE_2]
    size = 96
    while size > 48:
        fh = F(SHIPPORI_R, size)
        if max(run_width(ln, fh, 0.03) for ln in lines) <= W - 2 * MX:
            break
        size -= 2
    lh = int(size * 1.48)
    top, bottom = 147, H - 112
    block = lh + size * 0.86
    first_base = top + ((bottom - top) - block) / 2 + size * 0.86
    for i, ln in enumerate(lines):
        draw_centered(d, W / 2, first_base + i * lh, ln, fh, INK, tracking=0.03)
    fmeta = F(SHIPPORI_R, 25)
    items = [(NO, INK_SOFT), (DATE, INK_SOFT), (EDITION, VERMILION)]
    total, _ = meta_items_width(fmeta, items)
    draw_meta(d, W / 2 - total / 2, H - 62, fmeta, items)
    print("B headline size", size)
    return img


if __name__ == "__main__":
    logo_text().save(OUT / "logo_text_ja.png")
    logo_monogram().save(OUT / "logo_monogram_ja.png")
    thumb_a().save(OUT / "thumb_ja_morning_A.png")
    thumb_b().save(OUT / "thumb_ja_morning_B.png")
    print("built")
