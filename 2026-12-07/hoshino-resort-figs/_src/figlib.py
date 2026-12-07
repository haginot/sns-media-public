from PIL import Image, ImageDraw, ImageFont
import math, os, json

S = 2
W, H = 1600, 900
FD = '/usr/share/fonts/opentype/noto/'
_fc = {}

FOREST = '#2F4A3A'
KINARI = '#F4EFE6'
WOOD = '#8A6A4A'
VERM = '#C8553D'
INK = '#243028'
PALE = '#FAF7F1'
MIST = '#E4DDD0'
GREY = '#5A5248'

def font(size, bold=False):
    k = (size, bold)
    if k not in _fc:
        f = FD + 'NotoSansCJK-' + ('Bold' if bold else 'Regular') + '.ttc'
        _fc[k] = ImageFont.truetype(f, int(size * S), index=0)
    return _fc[k]

def hexc(c):
    if isinstance(c, tuple):
        return c
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

class Fig:
    def __init__(self, bg, article_path, brief_path):
        self.im = Image.new('RGB', (W * S, H * S), hexc(bg))
        self.d = ImageDraw.Draw(self.im)
        self.ref = open(article_path, encoding='utf-8').read() + open(brief_path, encoding='utf-8').read()
        self.labels = []

    def need(self, *toks):
        for t in toks:
            assert t in self.ref, f'token not in article/brief: {t!r}'

    def tw(self, s, size, bold=False):
        return self.d.textlength(s, font=font(size, bold)) / S

    def text(self, x, y, s, size, fill=INK, anchor='la', bold=False):
        self.d.text((x * S, y * S), s, font=font(size, bold), fill=hexc(fill), anchor=anchor)
        self.labels.append((s, size, x, y))

    def wrap(self, s, size, maxw, bold=False):
        lines, cur = [], ''
        for ch in s:
            if ch == '\n':
                lines.append(cur); cur = ''
                continue
            if cur and self.tw(cur + ch, size, bold) > maxw:
                lines.append(cur); cur = ch
            else:
                cur += ch
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, size, maxw, fill=INK, lh=1.35, bold=False, anchor='l'):
        lines = self.wrap(s, size, maxw, bold)
        for i, l in enumerate(lines):
            anc = 'ma' if anchor == 'c' else 'la'
            xx = x
            self.text(xx, y + i * size * lh, l, size, fill, anc, bold)
        return y + len(lines) * size * lh

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=0, r=0):
        b = [x0 * S, y0 * S, x1 * S, y1 * S]
        if r:
            self.d.rounded_rectangle(b, radius=r * S, fill=hexc(fill) if fill else None,
                                     outline=hexc(outline) if outline else None, width=int(width * S))
        else:
            self.d.rectangle(b, fill=hexc(fill) if fill else None,
                             outline=hexc(outline) if outline else None, width=int(width * S))

    def line(self, x0, y0, x1, y1, fill=INK, width=2):
        self.d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=hexc(fill), width=int(width * S))

    def poly(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=hexc(fill))

    def dash(self, x0, y0, x1, y1, fill=INK, width=2, on=12, off=8):
        L = math.hypot(x1 - x0, y1 - y0)
        if L == 0:
            return
        n = int(L // (on + off)) + 1
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        for i in range(n):
            a = i * (on + off)
            b = min(a + on, L)
            if a >= L:
                break
            self.line(x0 + ux * a, y0 + uy * a, x0 + ux * b, y0 + uy * b, fill, width)

    def dashrect(self, x0, y0, x1, y1, fill=INK, width=2, on=12, off=8):
        self.dash(x0, y0, x1, y0, fill, width, on, off)
        self.dash(x1, y0, x1, y1, fill, width, on, off)
        self.dash(x1, y1, x0, y1, fill, width, on, off)
        self.dash(x0, y1, x0, y0, fill, width, on, off)

    def arrow(self, x0, y0, x1, y1, fill=INK, width=3, head=14, dashed=False):
        if dashed:
            self.dash(x0, y0, x1, y1, fill, width)
        else:
            self.line(x0, y0, x1, y1, fill, width)
        a = math.atan2(y1 - y0, x1 - x0)
        p = [(x1, y1),
             (x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)),
             (x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))]
        self.poly(p, fill)

    def circle(self, cx, cy, r, fill=None, outline=None, width=0):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                       fill=hexc(fill) if fill else None,
                       outline=hexc(outline) if outline else None, width=int(width * S))

    def hatch(self, x0, y0, x1, y1, color='#fff', step=12, width=2):
        box = [int(x0 * S), int(y0 * S), int(x1 * S), int(y1 * S)]
        w, h = box[2] - box[0], box[3] - box[1]
        if w <= 0 or h <= 0:
            return
        layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        col = tuple(list(hexc(color)) + [255])
        st = int(step * S)
        for i in range(-h, w + st, st):
            d.line([(i, 0), (i + h, h)], fill=col, width=int(width * S))
        self.im.paste(layer, (box[0], box[1]), layer)

    def save(self, path):
        out = self.im.resize((W, H), Image.BOX)
        out.save(path, 'PNG', optimize=True)
        for s, size, x, y in self.labels:
            assert size >= 24, (s, size)
        return out

ROOT = '/workspace/note-hoshino-resort'

def paths():
    return ROOT + '/article.md', ROOT + '/figure_brief.md'

def load():
    return json.load(open(ROOT + '/figs/fig_data.json', encoding='utf-8'))

def deco(f):
    """hinoki bath-bucket stave seams + yubune overflow notches (new world)."""
    f.rect(0, 0, W, 16, fill=FOREST)
    f.rect(0, H - 16, W, H, fill=FOREST)
    for x in range(10, W, 18):
        f.line(x, 2, x, 14, KINARI, 2)
        f.line(x + 6, H - 14, x + 6, H - 2, KINARI, 2)
    # overflow notches at corners
    for cx, cy, flip in ((28, 40, 1), (W - 28, 40, 1), (28, H - 40, -1), (W - 28, H - 40, -1)):
        f.poly([(cx - 10, cy), (cx - 4, cy - 10 * flip), (cx + 4, cy - 10 * flip), (cx + 10, cy)], WOOD)
        f.line(cx - 10, cy, cx + 10, cy, FOREST, 2)

def title(f, s, y=22):
    f.text(50, y, s, 32, FOREST, 'la', bold=True)

def sources(f, s, y=800):
    sep=chr(0xFF0F)
    raw='出典：'+s
    # force line breaks at fullwidth slash, then wrap remaining at 1500
    raw=raw.replace(sep, chr(10)+sep)
    return f.para(50, y, raw, 24, 1500, GREY, lh=1.28)
