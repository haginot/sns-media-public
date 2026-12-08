#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
各号サムネイル生成（AIシグナル通信 / AI Signal Brief）

  python3 make_thumb.py --lang ja --headline "見出し" --date 2026-12-08 --edition 朝刊 --out out.png
  python3 make_thumb.py --lang en --headline "Headline" --date 2026-12-08 --edition Morning --out out.png

差し替えられるのは 見出し・日付・号（朝刊/昼刊/夕刊 = Morning/Midday/Evening）だけ。
背景（templates/thumb_bg_{ja,en}.png）にはブランドのロックアップと装飾ネットワークが入っている。
オレンジは右上の「新着 / NEW」バッジだけに使う（--no-badge で消せる）。
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_work"))
from brand_lib import NAVY, CYAN, WHITE, ORANGE, font  # noqa: E402

W, H = 1200, 630
SAFE_X = int(round(W * 0.08))   # 96
SAFE_Y = int(round(H * 0.08))   # 50 (top/bottom safe; header row sits at y≈58–134 by design of bg)

EDITIONS = {
    "ja": {"morning": "朝刊", "midday": "昼刊", "evening": "夕刊",
           "朝刊": "朝刊", "昼刊": "昼刊", "夕刊": "夕刊", "朝": "朝刊", "昼": "昼刊", "夕": "夕刊"},
    "en": {"morning": "Morning", "midday": "Midday", "evening": "Evening",
           "朝刊": "Morning", "昼刊": "Midday", "夕刊": "Evening"},
}
BADGE = {"ja": "新着", "en": "NEW"}
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December"]
JA_WD = "月火水木金土日"
EN_WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# headline area (inside 8% safe margins)
HL_LEFT = SAFE_X
HL_RIGHT = 1000          # 右側の装飾ネットワーク（x>=1000 で見える）に文字を重ねない
HL_TOP = 206
HL_BOTTOM = H - SAFE_Y - 6
HL_MAX = 84          # starting size
HL_MIN = 40          # never smaller than this (then error)
HL_MAX_LINES = 3
TWO_LINE_FLOOR = 56  # 2行でこのサイズ以上なら3行に分けない

NO_LINE_START = set("、。，．・：；？！!?ー）］｝」』】〉》〕”’%,.:;)]}")
NO_LINE_END = set("（［｛「『【〈《〔“‘([{$￥")


def normalize_edition(lang, edition):
    key = edition.strip()
    k = key.lower()
    table = EDITIONS[lang]
    if k in table:
        return table[k]
    if key in table:
        return table[key]
    raise SystemExit(f"unknown edition: {edition!r} (use 朝刊/昼刊/夕刊 or Morning/Midday/Evening)")


def format_date(lang, s):
    s = s.strip()
    m = re.fullmatch(r"(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", s)
    if not m:
        return s  # already formatted by the caller; use as-is
    d = dt.date(int(m[1]), int(m[2]), int(m[3]))
    if lang == "ja":
        return f"{d.year}年{d.month}月{d.day}日（{JA_WD[d.weekday()]}）"
    return f"{EN_MONTHS[d.month - 1]} {d.day}, {d.year} ({EN_WD[d.weekday()]})"


# ---------------- headline fitting ----------------

def _is_kata(ch):
    return "\u30A0" <= ch <= "\u30FF" or ch in "ーヽヾ"


def _char_units(text):
    """Fallback units: keep ASCII runs and katakana runs together."""
    units, buf, kind = [], "", None
    for ch in text:
        k = "a" if (ch.isascii() and (ch.isalnum() or ch in ".-_")) else ("k" if _is_kata(ch) else None)
        if k is not None and k == kind:
            buf += ch
            continue
        if buf:
            units.append(buf)
        buf, kind = ch, k
    if buf:
        units.append(buf)
    return units


_JA_PARSER = None


def _ja_phrases(text):
    """Japanese phrase segmentation with vendored budoux (Apache-2.0)."""
    global _JA_PARSER
    if _JA_PARSER is None:
        sys.path.insert(0, str(HERE / "_work" / "vendor"))
        import budoux  # noqa: E402
        _JA_PARSER = budoux.load_default_japanese_parser()
    phrases = [x for x in _JA_PARSER.parse(text) if x]
    merged = []
    for ph in phrases:
        # 「例：」のような短い前置きだけの区切りは次の文節とまとめる
        if merged and len(merged[-1]) <= 2 and merged[-1][-1] in "：:":
            merged[-1] += ph
        else:
            merged.append(ph)
    return merged


def tokenize(lang, text):
    """Split into units that may not be broken internally."""
    if lang == "en":
        return [t for t in re.split(r"(\s+)", text) if t]
    return _ja_phrases(text)


def text_w(d, s, f):
    return d.textlength(s, font=f)


def _split_oversized(lang, d, units, f, max_w):
    """If one unit alone is wider than max_w, break it into smaller fallback units."""
    out = []
    for u in units:
        if text_w(d, u.strip(), f) <= max_w:
            out.append(u)
            continue
        if lang == "en" and u.strip().isascii():
            out.extend(_hyphen_chunks(d, u, f, max_w))
        else:
            out.extend(_char_units(u))
    return out


def _hyphen_chunks(d, word, f, max_w):
    """Break an over-long Latin word into chunks ending with '-' (last chunk without)."""
    lead = word[: len(word) - len(word.lstrip())]
    trail = word[len(word.rstrip()):]
    core = word.strip()
    chunks, cur = [], ""
    for ch in core:
        if cur and text_w(d, cur + ch + "-", f) > max_w:
            chunks.append(cur + "-")
            cur = ch
        else:
            cur += ch
    if cur:
        chunks.append(cur)
    chunks[0] = lead + chunks[0]
    chunks[-1] = chunks[-1] + trail
    return chunks


def balanced_wrap(lang, d, text, f, max_w, n_lines):
    """Split text into exactly n_lines lines at unit boundaries, balancing line widths.

    Returns the list of lines, or None if impossible. Breaks respect kinsoku
    (no line starts with closing punctuation, no line ends with opening punctuation).
    """
    units = _split_oversized(lang, d, tokenize(lang, text), f, max_w)
    n = len(units)
    if n_lines == 1:
        s = "".join(units).strip()
        return [s] if text_w(d, s, f) <= max_w else None

    def join(i, j):
        return "".join(units[i:j]).strip()

    def break_ok(k):
        prev = join(0, k)
        nxt = join(k, n)
        if not prev or not nxt:
            return False
        if nxt[0] in NO_LINE_START:
            return False
        if prev[-1] in NO_LINE_END:
            return False
        return True

    if n_lines == 2:
        combos = [(k,) for k in range(1, n)]
    else:
        combos = [(k1, k2) for k1 in range(1, n) for k2 in range(k1 + 1, n)]
    best = None
    for cuts in combos:
        if any(not break_ok(c) for c in cuts):
            continue
        bounds = [0, *cuts, n]
        lines = [join(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
        widths = [text_w(d, ln, f) for ln in lines]
        if max(widths) > max_w:
            continue
        avg = sum(widths) / len(widths)
        cost = sum((w - avg) ** 2 for w in widths) / (avg ** 2 + 1)
        if widths[-1] < 0.35 * max(widths):
            cost += 1.0
        for i in range(len(lines) - 1):
            if lines[i] and lines[i][-1] in "：:、。，,":
                cost -= 0.15
        if lang == "en":
            for i in range(len(lines) - 1):
                words = lines[i].split()
                last = words[-1].lower().strip(".,:;") if words else ""
                if last in {"a", "an", "the", "of", "to", "in", "for", "and", "on", "with", "at", "by", "as"}:
                    cost += 0.2
        if best is None or cost < best[0]:
            best = (cost, lines)
    return best[1] if best else None


def fit_headline(lang, d, text, max_w):
    """Return (font, lines, size).

    1) one line if it fits at >= 60px
    2) otherwise choose between balanced 2-line and 3-line layouts by the largest
       font size that fits (ties -> fewer lines). Sizes step down by 2px to HL_MIN.
    """
    one_line_floor = 60
    for size in range(HL_MAX, one_line_floor - 1, -2):
        f = font(lang, size)
        if text_w(d, text, f) <= max_w:
            return f, [text], size
    area_h = HL_BOTTOM - HL_TOP
    cand = {}
    for n_lines in (2, HL_MAX_LINES):
        for size in range(72, HL_MIN - 1, -2):
            f = font(lang, size)
            lines = balanced_wrap(lang, d, text, f, max_w, n_lines)
            if lines and len(lines) * line_height(f, size) <= area_h:
                cand[n_lines] = (size, f, lines)
                break
    best = None
    if 2 in cand and cand[2][0] >= TWO_LINE_FLOOR:
        best = cand[2]            # 2行で十分大きければ3行にしない
    else:
        for n_lines in (2, HL_MAX_LINES):
            if n_lines in cand and (best is None or cand[n_lines][0] > best[0]):
                best = cand[n_lines]
    if best is None:
        raise SystemExit("headline too long to fit in 3 lines inside the safe area; shorten it")
    return best[1], best[2], best[0]


def line_height(f, size):
    return int(round(size * 1.28))


# ---------------- pills ----------------

def pill(d, right, cy, text, f, fill, fg, outline=None, pad_x=22, h=50):
    tw = d.textlength(text, font=f)
    w = tw + pad_x * 2
    x0, x1 = right - w, right
    y0, y1 = cy - h / 2, cy + h / 2
    d.rounded_rectangle((x0, y0, x1, y1), radius=h / 2, fill=fill, outline=outline, width=2 if outline else 0)
    bbox = d.textbbox((0, 0), text, font=f)
    d.text((x0 + pad_x - bbox[0], cy - (bbox[3] - bbox[1]) / 2 - bbox[1]), text, font=f, fill=fg)
    return x0


def make(lang, headline, date, edition, badge=True):
    bg = HERE / "templates" / f"thumb_bg_{lang}.png"
    img = Image.open(bg).convert("RGB")
    d = ImageDraw.Draw(img)
    edition_label = normalize_edition(lang, edition)
    date_label = format_date(lang, date)

    # header row, right side: [date]  [edition pill]  [NEW badge]
    cy = 58 + 38  # vertical center of brand lockup (symbol 76px starting at y=58)
    right = W - SAFE_X
    if badge:
        fb = font(lang, 26, "bold" if lang == "ja" else "semibold")
        right = pill(d, right, cy, BADGE[lang], fb, fill=ORANGE, fg=(20, 16, 10), pad_x=20, h=46) - 14
    fe = font(lang, 28, "bold" if lang == "ja" else "semibold")
    right = pill(d, right, cy, edition_label, fe, fill=None, fg=CYAN, outline=CYAN, pad_x=22, h=48) - 22
    fd = font(lang, 30, "medium" if lang == "en" else "bold")
    bbox = d.textbbox((0, 0), date_label, font=fd)
    dw = bbox[2] - bbox[0]
    d.text((right - dw - bbox[0], cy - (bbox[3] - bbox[1]) / 2 - bbox[1]), date_label, font=fd, fill=(214, 228, 240))

    # headline
    max_w = HL_RIGHT - HL_LEFT
    f, lines, size = fit_headline(lang, d, headline.strip(), max_w)
    lh = line_height(f, size)
    block_h = lh * len(lines)
    y = HL_TOP + ((HL_BOTTOM - HL_TOP) - block_h) / 2
    for ln in lines:
        bbox = d.textbbox((0, 0), ln, font=f)
        d.text((HL_LEFT - bbox[0], y + (lh - (bbox[3] - bbox[1])) / 2 - bbox[1]), ln, font=f, fill=WHITE)
        y += lh
    info = {"size": size, "lines": lines}
    return img, info


def main():
    ap = argparse.ArgumentParser(description="AIシグナル通信 / AI Signal Brief 各号サムネイル")
    ap.add_argument("--lang", choices=["ja", "en"], required=True)
    ap.add_argument("--headline", required=True)
    ap.add_argument("--date", required=True, help="YYYY-MM-DD（または表示したい文字列そのまま）")
    ap.add_argument("--edition", required=True, help="朝刊/昼刊/夕刊 または Morning/Midday/Evening")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-badge", action="store_true", help="オレンジの新着/NEWバッジを付けない")
    a = ap.parse_args()
    img, info = make(a.lang, a.headline, a.date, a.edition, badge=not a.no_badge)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"saved {out}  headline_size={info['size']}px lines={len(info['lines'])}")
    for ln in info["lines"]:
        print("   |", ln)


if __name__ == "__main__":
    main()
