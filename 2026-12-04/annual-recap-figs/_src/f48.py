from hx import *
SL='48-hershey-built'
BG='#F5F1E8'; INK='#2A241C'; EV='#6B3A28'; TAX='#3A5A4A'; FOG='#E6DCCE'; GREY='#5A5448'; PALE='#F8F4EC'
def deco(f):
    # nutrition-panel rule ticks + bar-wrapper tear nicks (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(24,1976,20):
        f.line(x,4,x,14,EV,2)
        f.poly([(x+6,1109),(x+12,1116),(x+6,1123)], EV)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.line(cx-14,cy-8,cx-4,cy-8,TAX,3)
        f.line(cx-4,cy-8,cx-4,cy+8,TAX,3)
        f.line(cx-4,cy+8,cx+10,cy+8,TAX,3)
def stamp(f,x,y,s,col=EV):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,118,'合意・決済前　倍率は予想売上に基づく筆者計算')
    x0,x1=200,1500
    xmax=7.0
    def X(v): return x0+(x1-x0)*v/xmax
    # axis first, well below bars
    axx_y=700
    for tk in range(0,8):
        f.line(X(tk),250,X(tk),axx_y,FOG,2)
        f.text(X(tk),axx_y+10,f'{tk}倍',28,GREY,'mt')
    rows=[
        (270,EV,'決済時支払額の算定基準となる企業価値 28億ドル（現金そのものではない）','約5.6倍','28億ドル ÷ 予想純売上高 約5億ドル'),
        (470,TAX,'税務上の便益控除後の参考額 約23億ドル','約4.6倍','約23億ドル ÷ 予想純売上高 約5億ドル'),
    ]
    for y,col,lab,mult,how in rows:
        f.text(x0,y-8,lab,28,INK,'lb',bold=True)
        v=float(mult.replace('約','').replace('倍',''))
        f.rect(x0,y+8,X(v),y+100,fill=col)
        f.hatch(x0+4,y+12,X(v)-4,y+96,'#E8D8C0',step=16,width=3)
        f.dashrect(x0,y+8,X(v),y+100,INK,3,8,6)
        f.text(X(v)+16,y+54,mult+'（筆者計算）',32,col,'lm',bold=True)
        f.text(x0+8,y+54,how,28,'#fff','lm')
    f.dashrect(1540,500,1960,640,EV,2,8,6)
    f.para(1560,518,'条件付き対価の上限は最大4億ドル。棒には含めない。',28,380,EV,lh=1.25)
    f.text(200,660,'分母はBUILTの2026暦年の予想純売上高 約5億ドル（共通）。条件付き対価と決済時の調整は含めていない。',28,INK,'lt')
    notes(f,D['notes'],70,760,28,1860,INK,lh=1.2)
    f.source('出典：The Hershey Companyの発表および8-K。倍率は筆者計算。28億ドルは現金支払額そのものではない。',GREY,1080)
    return f
