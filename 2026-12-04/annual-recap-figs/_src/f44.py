from hx import *
SL='44-marvell-lumentum'
BG='#EEF2F4'; INK='#1C2830'; MV='#2A5A6E'; LM='#8A5A28'; FOG='#D4DCE2'; GREY='#4E5860'; PALE='#F4F7F8'
def deco(f):
    # fiber-ferrule end-face rings + connector alignment-key slots (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(40,1960,56):
        f.circle(x,9,6,outline=MV,width=2)
        f.circle(x,9,2,fill=MV)
        f.rect(x-6,1110,x+6,1122,outline=LM,width=2)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.rect(cx-8,cy-14,cx+8,cy+14,outline=MV,width=3)
def stamp(f,x,y,s,col=MV):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,160,'成立した場合の見込み・完全希薄化ベース')
    stamp(f,70,220,'12/4時点で未完了')
    # one 100% stacked bar
    x0,x1,y0,y1=120,1880,400,700
    xm=x0+(x1-x0)*0.67
    f.rect(x0,y0,xm,y1,fill=MV)
    f.hatch(x0+6,y0+6,xm-6,y1-6,'#8AA8B4',step=18,width=3)
    f.dashrect(x0,y0,x1,y1,INK,4,12,8)
    f.rect(xm,y0,x1,y1,fill=LM)
    f.hatch(xm+6,y0+6,x1-6,y1-6,'#E6D0A8',step=18,width=3)
    f.text((x0+xm)/2,y0+100,'既存Marvell株主',32,'#fff','mm',bold=True)
    f.text((x0+xm)/2,y0+160,'約67%',44,'#fff','mm',bold=True)
    f.text((xm+x1)/2,y0+100,'既存Lumentum株主',32,'#fff','mm',bold=True)
    f.text((xm+x1)/2,y0+160,'約33%',44,'#fff','mm',bold=True)
    f.text(x0,y1+24,'0%',28,GREY,'lt')
    f.text(x1,y1+24,'100%',28,GREY,'rt')
    notes(f,D['notes'],70,800,28,1860,INK,lh=1.28)
    f.source('出典：MarvellとLumentumの発表（完全希薄化ベースの見積もり）。',GREY,1080)
    return f
