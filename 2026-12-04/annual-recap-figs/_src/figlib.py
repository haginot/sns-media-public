from PIL import Image, ImageDraw, ImageFont
import os, re
S = 2
W, H = 2000, 1125
FD = '/usr/share/fonts/opentype/noto/'
_fc = {}
def font(size, bold=False, serif=False):
    k = (size, bold, serif)
    if k not in _fc:
        f = FD + ('NotoSerifCJK-' if serif else 'NotoSansCJK-') + ('Bold' if bold else 'Regular') + '.ttc'
        _fc[k] = ImageFont.truetype(f, int(size * S), index=0)
    return _fc[k]
def hexc(c):
    if isinstance(c, tuple): return c
    c = c.lstrip('#')
    if len(c)==3: c=''.join(ch*2 for ch in c)
    return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))

class Fig:
    def __init__(self, bg, article_path, brief_path):
        self.im = Image.new('RGB', (W*S, H*S), hexc(bg))
        self.d = ImageDraw.Draw(self.im)
        self.ref = open(article_path).read() + open(brief_path).read()
        self.labels = []
    # numeric/label token guard
    def need(self, *toks):
        for t in toks:
            assert t in self.ref, f'token not in article/brief: {t!r}'
    def tw(self, s, size, bold=False, serif=False):
        return self.d.textlength(s, font=font(size, bold, serif)) / S
    def text(self, x, y, s, size, fill='#111', anchor='la', bold=False, serif=False):
        self.d.text((x*S, y*S), s, font=font(size, bold, serif), fill=hexc(fill), anchor=anchor)
        self.labels.append((s, size, x, y))
    def wrap(self, s, size, maxw, bold=False, serif=False):
        lines = []; cur = ''
        for ch in s:
            if ch == '\n':
                lines.append(cur); cur = ''; continue
            if self.tw(cur + ch, size, bold, serif) > maxw:
                lines.append(cur); cur = ch
            else: cur += ch
        if cur: lines.append(cur)
        return lines
    def para(self, x, y, s, size, maxw, fill='#111', lh=1.4, bold=False, serif=False, anchor='l'):
        lines = self.wrap(s, size, maxw, bold, serif)
        for i, l in enumerate(lines):
            xx = x
            if anchor == 'c': xx = x
            self.text(xx, y + i*size*lh, l, size, fill, anchor=('ma' if anchor=='c' else 'la'), bold=bold, serif=serif)
        return y + len(lines)*size*lh
    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=0, r=0):
        b = [x0*S, y0*S, x1*S, y1*S]
        if r: self.d.rounded_rectangle(b, radius=r*S, fill=hexc(fill) if fill else None, outline=hexc(outline) if outline else None, width=int(width*S))
        else: self.d.rectangle(b, fill=hexc(fill) if fill else None, outline=hexc(outline) if outline else None, width=int(width*S))
    def line(self, x0, y0, x1, y1, fill='#111', width=2):
        self.d.line([x0*S, y0*S, x1*S, y1*S], fill=hexc(fill), width=int(width*S))
    def poly(self, pts, fill):
        self.d.polygon([(x*S, y*S) for x, y in pts], fill=hexc(fill))
    def dash(self, x0, y0, x1, y1, fill='#111', width=2, on=14, off=10):
        import math
        L = math.hypot(x1-x0, y1-y0); n = int(L // (on+off)) + 1
        ux, uy = (x1-x0)/L, (y1-y0)/L
        for i in range(n):
            a = i*(on+off); b = min(a+on, L)
            if a >= L: break
            self.line(x0+ux*a, y0+uy*a, x0+ux*b, y0+uy*b, fill, width)
    def dashrect(self, x0, y0, x1, y1, fill='#111', width=2, on=14, off=10):
        self.dash(x0, y0, x1, y0, fill, width, on, off); self.dash(x1, y0, x1, y1, fill, width, on, off)
        self.dash(x1, y1, x0, y1, fill, width, on, off); self.dash(x0, y1, x0, y0, fill, width, on, off)
    def arrow(self, x0, y0, x1, y1, fill='#111', width=3, head=16):
        import math
        self.line(x0, y0, x1, y1, fill, width)
        a = math.atan2(y1-y0, x1-x0)
        p = [(x1, y1), (x1-head*math.cos(a-0.45), y1-head*math.sin(a-0.45)), (x1-head*math.cos(a+0.45), y1-head*math.sin(a+0.45))]
        self.poly(p, fill)
    def circle(self, cx, cy, r, fill=None, outline=None, width=0):
        self.d.ellipse([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], fill=hexc(fill) if fill else None, outline=hexc(outline) if outline else None, width=int(width*S))

    def hatch(self, x0,y0,x1,y1, color='#fff', step=14, width=2, angle=1):
        """Diagonal stripes clipped to a rectangle. Call after filling the rect."""
        from PIL import Image, ImageDraw
        import math
        box=[int(x0*S),int(y0*S),int(x1*S),int(y1*S)]
        w=box[2]-box[0]; h=box[3]-box[1]
        if w<=0 or h<=0: return
        layer=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(layer)
        col=tuple(list(hexc(color))+[255])
        span=w+h; st=int(step*S)
        for i in range(-h, w+st, st):
            d.line([(i,0),(i+h,h)], fill=col, width=int(width*S))
        self.im.paste(layer, (box[0],box[1]), layer)

    def source(self, s, color='#444', y=1082, x=70):
        self.text(x, y, s, 28, color)
    def save(self, path):
        out = self.im.resize((W, H), Image.BOX)
        out.save(path, 'PNG', optimize=True)
        # min font guard
        for s, size, x, y in self.labels:
            assert size >= 28, (s, size)
        return out

def paths(slug):
    b = '/workspace/business-posts/annual-2026-recap/articles/' + slug
    return b + '/article.md', b + '/figure_brief.md'

import json
def load(slug):
    return json.load(open('/workspace/business-posts/annual-2026-recap/articles/%s/figs/fig_data.json' % slug))
