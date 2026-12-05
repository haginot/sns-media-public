from hx import *
SL='45-us-discount-nov'
BG='#F3F1EA'; INK='#26221C'; COMP='#2C5A48'; OUT='#C47A3A'; FOG='#E4DFD4'; GREY='#5A5448'; PALE='#F8F6F0'
def deco(f):
    # hanging-strip price-well punches + checkout-divider coin-slot lips (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(30,1970,36):
        f.rect(x,3,x+16,15,outline=COMP,width=2)
        f.rect(x+6,1110,x+10,1122,fill=OUT)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.rect(cx-14,cy-6,cx+14,cy+6,outline=COMP,width=3)
def stamp(f,x,y,s,col=COMP):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,150,'Five Below　2026年度第3四半期の増収額')
    a,b=160.4,102.9
    tot=a+b
    x0,x1,y0,y1=120,1880,380,680
    xm=x0+(x1-x0)*a/tot
    f.rect(x0,y0,xm,y1,fill=COMP)
    f.rect(xm,y0,x1,y1,fill=OUT)
    f.text((x0+xm)/2,y0+90,'既存店指標の対象分',32,'#fff','mm',bold=True)
    f.text((x0+xm)/2,y0+150,'160.4百万ドル',36,'#fff','mm',bold=True)
    f.text((x0+xm)/2,y0+210,'（開店満15か月以上の店舗とEC）',28,'#E8F0EC','mm')
    f.text((xm+x1)/2,y0+90,'対象外',32,'#fff','mm',bold=True)
    f.text((xm+x1)/2,y0+150,'102.9百万ドル',36,'#fff','mm',bold=True)
    f.para(xm+20,y0+200,'主に2026年度の新店と、2025年度開店で満15か月未達の店舗',28,(x1-xm)-40,'#fff',lh=1.25)
    notes(f,D['notes'],70,740,28,1860,INK,lh=1.26)
    f.source('出典：Five Below Form 10-Q（2026年10月31日終了）および決算資料。',GREY,1080)
    return f
