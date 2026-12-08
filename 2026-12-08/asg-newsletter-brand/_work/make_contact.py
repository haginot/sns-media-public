# -*- coding: utf-8 -*-
"""Contact sheet of the newsletter brand set."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand_lib import font, NAVY
from PIL import Image, ImageDraw

B = Path(__file__).resolve().parent.parent
BG = (232, 236, 240)
INK = (20, 30, 45)
SUB = (80, 95, 115)

def checker(w, h, s=16):
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for y in range(0, h, s):
        for x in range(0, w, s):
            if (x // s + y // s) % 2:
                d.rectangle((x, y, x + s - 1, y + s - 1), fill=(214, 218, 222))
    return im

def fit(im, w, h):
    r = min(w / im.width, h / im.height)
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)

W = 2400
M = 60
sheet_h = 5000
sheet = Image.new("RGB", (W, sheet_h), BG)
d = ImageDraw.Draw(sheet)
fj = lambda s: font("ja", s, "bold")
fjr = lambda s: font("ja", s, "regular")

d.text((M, 40), "AIシグナル通信 / AI Signal Brief  ブランド画像一式", font=fj(60), fill=INK)
d.text((M, 125), "シンボルは日英共通。色：濃紺 #0B1E3A ／ シアン #3FE0F2 ／ オレンジ #FF8A1F（新着バッジのみ）", font=fjr(34), fill=SUB)

y = 200
def section(title, y):
    d.text((M, y), title, font=fj(40), fill=INK)
    d.line((M, y + 58, W - M, y + 58), fill=(170, 180, 192), width=2)
    return y + 80

def cell(im, x, y, w, h, label, sub="", bgcheck=False):
    box = checker(w, h) if bgcheck else Image.new("RGB", (w, h), (255, 255, 255))
    f = fit(im, w - 8, h - 8)
    box.paste(f, ((w - f.width) // 2, (h - f.height) // 2), f if f.mode == "RGBA" else None)
    sheet.paste(box, (x, y))
    d.rectangle((x, y, x + w, y + h), outline=(190, 198, 208), width=2)
    d.text((x, y + h + 12), label, font=fj(32), fill=INK)
    if sub:
        d.text((x, y + h + 56), sub, font=fjr(28), fill=SUB)

y = section("1. シンボル・正方形ロゴ", y)
sym = Image.open(B / "symbol_transparent.png").convert("RGBA")
col = (W - 2 * M - 3 * 40) // 4
cell(sym, M, y, col, col, "symbol_transparent.png", "1024×1024 透過（SVGあり）", bgcheck=True)
cell(Image.open(B / "logo_ja.png"), M + (col + 40), y, col, col, "logo_ja.png", "1024×1024 日本語版ロゴ")
cell(Image.open(B / "logo_en.png"), M + 2 * (col + 40), y, col, col, "logo_en.png", "1024×1024 英語版ロゴ")
# small-size check
small = Image.new("RGB", (col, col), (11, 30, 58))
x = 30
for z in (32, 48, 64, 128):
    s = sym.resize((z, z), Image.LANCZOS)
    small.paste(s, (x, (col - z) // 2), s)
    x += z + 30
cell(small, M + 3 * (col + 40), y, col, col, "小サイズ確認", "32 / 48 / 64 / 128px")
y += col + 110

y = section("2. ワードマーク（1344×256）・メールバナー（1100×220）", y)
half = (W - 2 * M - 40) // 2
hh = int(half * 256 / 1344)
cell(Image.open(B / "wordmark_ja.png"), M, y, half, hh + 20, "wordmark_ja.png", "1344×256")
cell(Image.open(B / "wordmark_en.png"), M + half + 40, y, half, hh + 20, "wordmark_en.png", "1344×256")
y += hh + 20 + 110
hb = int(half * 220 / 1100)
cell(Image.open(B / "email_banner_ja.png"), M, y, half, hb + 20, "email_banner_ja.png", "1100×220 濃紺ベタ（透過ではない）")
cell(Image.open(B / "email_banner_en.png"), M + half + 40, y, half, hb + 20, "email_banner_en.png", "1100×220 濃紺ベタ（透過ではない）")
y += hb + 20 + 110

y = section("3. 各号サムネイルの背景テンプレート（1200×630）", y)
ht = int(half * 630 / 1200)
cell(Image.open(B / "templates/thumb_bg_ja.png"), M, y, half, ht, "templates/thumb_bg_ja.png", "日本語版の背景")
cell(Image.open(B / "templates/thumb_bg_en.png"), M + half + 40, y, half, ht, "templates/thumb_bg_en.png", "英語版の背景")
y += ht + 110

y = section("4. 各号サムネイルのサンプル（1200×630、make_thumb.py で生成）", y)
names = [("thumb_ja_morning", "日本語 朝刊"), ("thumb_en_morning", "英語 Morning"),
         ("thumb_ja_midday", "日本語 昼刊"), ("thumb_en_midday", "英語 Midday"),
         ("thumb_ja_evening", "日本語 夕刊"), ("thumb_en_evening", "英語 Evening")]
for i, (n, lab) in enumerate(names):
    x = M + (i % 2) * (half + 40)
    yy = y + (i // 2) * (ht + 110)
    cell(Image.open(B / "samples" / f"{n}.png"), x, yy, half, ht, f"samples/{n}.png", lab)
y += 3 * (ht + 110)
sheet = sheet.crop((0, 0, W, y - 110 + 30 + 28 + 60))  # 最終行のラベル2行ぶんを残す
sheet.save(B / "contact_sheet.jpg", quality=90)
print("contact", sheet.size)
