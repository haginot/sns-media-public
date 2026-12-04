from figlib import *
def title(f,s,x=70,y=44,size=44,color='#111',serif=False,maxw=1860,lh=1.25):
    return f.para(x,y,s,size,maxw,color,lh=lh,bold=True,serif=serif)
def notes(f,lines,x,y,size=28,maxw=1860,color='#333',lh=1.38,mark='※'):
    for l in lines: y=f.para(x,y,mark+l,size,maxw,color,lh=lh)+4
    return y
def fmt(v,dec=0):
    return f'{v:,.{dec}f}'
def sign(v,dec=1):
    return ('＋' if v>0 else '−' if v<0 else '')+f'{abs(v):.{dec}f}'

import re as _re
_ASC=_re.compile(r"[0-9A-Za-z,.%+−/:÷×＋＝\-]+")
_NOEND=set('（「『〈([')
_NOSTART=set('。、）」』〉)]，．！？・：；')
def _wrap(self, s, size, maxw, bold=False, serif=False):
    lines=[]
    for para in s.split('\n'):
        units=[]; i=0
        while i<len(para):
            m=_ASC.match(para,i)
            if m: units.append(m.group()); i=m.end()
            else: units.append(para[i]); i+=1
        cur=''
        for u in units:
            if cur and self.tw(cur+u,size,bold,serif)>maxw and not (u[0] in _NOSTART):
                # avoid leaving an opener at line end
                if cur[-1] in _NOEND:
                    pass
                lines.append(cur); cur=u
            else: cur+=u
        lines.append(cur)
    return lines
Fig.wrap=_wrap

_orig_text = Fig.text
def _text(self, x, y, s, size, fill='#111', anchor='la', bold=False, serif=False):
    return _orig_text(self, x, y, s.replace('≒','≈'), size, fill, anchor, bold, serif)
Fig.text = _text

def chip(f,x,y,s,size,fill,fg='#fff',padx=18,pady=8,r=10,bold=True,anchor='l',outline=None,width=0):
    w=f.tw(s,size,bold)+padx*2; h=size+pady*2
    x0=x if anchor=='l' else (x-w if anchor=='r' else x-w/2)
    f.rect(x0,y,x0+w,y+h,fill=fill,r=r,outline=outline,width=width)
    f.text(x0+w/2,y+h/2,s,size,fg,'mm',bold=bold)
    return x0+w
