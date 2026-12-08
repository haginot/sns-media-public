# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw
from typeset import F, SHIPPORI_R, SHIPPORI_M, INK, INK_SOFT

HERE = Path(__file__).resolve().parent
BG = (226, 223, 217)
W = 2400
M = 70
sheet = Image.new("RGB", (W, 2600), BG)
d = ImageDraw.Draw(sheet)
ft = F(SHIPPORI_M, 58)
fs = F(SHIPPORI_R, 32)
fl = F(SHIPPORI_M, 38)
fc = F(SHIPPORI_R, 28)

d.text((M, 50), "AIシグナル通信　リデザイン案（雑誌表紙風）", font=ft, fill=INK, anchor="lt")
d.text((M, 135), "生成りの白地・墨の文字・朱の差し色は小さく。題字と見出しはしっぽり明朝。罫線は細い線を1本だけ。", font=fs, fill=INK_SOFT, anchor="lt")

def cell(path, x, y, w, label, cap):
    im = Image.open(HERE / path).convert("RGB")
    h = int(w * im.height / im.width)
    sheet.paste(im.resize((w, h), Image.LANCZOS), (x, y))
    d.rectangle((x, y, x + w - 1, y + h - 1), outline=(190, 186, 178), width=2)
    d.text((x, y + h + 18), label, font=fl, fill=INK, anchor="lt")
    d.text((x, y + h + 72), cap, font=fc, fill=INK_SOFT, anchor="lt")
    return h

y = 220
col = (W - 2 * M - 80) // 2
h1 = cell("logo_text_ja.png", M, y, col, "ロゴA　文字だけ", "題字1行と細い罫線1本。アイコンなし。")
h2 = cell("logo_monogram_ja.png", M + col + 80, y, col, "ロゴB　モノグラム「S」", "明朝の「S」を上に置き、細い罫線の下に題字。")
y += max(h1, h2) + 150
h3 = cell("thumb_ja_morning_A.png", M, y, col, "サムネイルA　左右組み", "題字は左上、通し番号・日付・号は右上。見出しは左揃えの2行。")
h4 = cell("thumb_ja_morning_B.png", M + col + 80, y, col, "サムネイルB　中央組み", "題字は上中央、見出しは中央揃え。通し番号・日付・号は下中央。")
y += max(h3, h4) + 130
sheet = sheet.crop((0, 0, W, y))
sheet.save(HERE / "redesign_sheet.jpg", quality=91)
print(sheet.size)
