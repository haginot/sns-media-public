from hx import *
SL='36-ge-aerospace-cpp'
BG='#E8EAEE'; INK='#1C2430'; NAV='#2C3E55'; BRZ='#8A6A3E'; ALU='#C5CAD1'; PALE='#F4F5F7'; GREY='#6A727C'; CASH='#2C3E55'; DEBT='#8A6A3E'
def deco(f):
    # rivet row along pale aluminum skin (new world)
    f.rect(0,0,2000,28,fill=ALU); f.rect(0,1097,2000,1125,fill=ALU)
    for x in range(40,1960,36):
        f.circle(x,14,5,fill='#9AA1A8',outline='#6A727C',width=1)
        f.circle(x,1111,5,fill='#9AA1A8',outline='#6A727C',width=1)
    for y in (80,1045):
        for x in (40,1960):
            f.circle(x,y,6,fill='#9AA1A8',outline=NAV,width=2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,40,38,INK,maxw=1860)
    chip(f,70,170,'計画（取得は未完了・完了は2027年後半の見込み）',28,NAV,'#fff',padx=14,pady=6)
    x0,x1=120,1760
    def X(v): return x0+(x1-x0)*v/117.5
    # purchase
    y,h=280,130
    f.text(x0,y-16,'購入価格 117.5億ドル',32,INK,'lb',bold=True)
    f.rect(x0,y,X(D['cash']),y+h,fill=CASH)
    f.rect(X(D['cash']),y,X(D['price']),y+h,fill=DEBT)
    f.hatch(X(D['cash'])+4,y+4,X(D['price'])-4,y+h-4,'#C4A882',step=16,width=3)
    f.text((x0+X(D['cash']))/2,y+h/2-16,'現金 70億ドル',30,'#fff','mm',bold=True)
    f.text((x0+X(D['cash']))/2,y+h/2+22,'手元の現金',28,ALU,'mm')
    f.text((X(D['cash'])+X(D['price']))/2,y+h/2-16,'新規借入 47.5億ドル',30,'#fff','mm',bold=True)
    f.text((X(D['cash'])+X(D['price']))/2,y+h/2+22,'筆者計算',28,'#F4EFE4','mm')
    f.text(X(D['price'])+16,y+h/2,'117.5',34,INK,'lm',bold=True)
    # liquidity same scale
    y=500
    f.text(x0,y-16,'GEの手元流動性 103億ドル（2026年9月30日時点）',32,INK,'lb',bold=True)
    f.rect(x0,y,X(D['cash_eq']),y+h,fill='#4A5C72')
    f.rect(X(D['cash_eq']),y,X(D['liq']),y+h,fill='#8A96A4')
    f.text((x0+X(D['cash_eq']))/2,y+h/2-16,'現金等 88億ドル',30,'#fff','mm',bold=True)
    f.text((X(D['cash_eq'])+X(D['liq']))/2,y+h/2-16,'定期預金',28,INK,'mm',bold=True)
    f.text((X(D['cash_eq'])+X(D['liq']))/2,y+h/2+22,'15億ドル',28,INK,'mm',bold=True)
    f.text(X(D['liq'])+16,y+h/2,'103',34,INK,'lm',bold=True)
    ay=680
    f.line(x0,ay,x1,ay,INK,2)
    for t in (0,15,47.5,70,88,103,117.5):
        x=X(t); f.line(x,ay,x,ay+8,INK,2)
        lab=('%g'%t)
        f.text(x,ay+12,lab,28,GREY,'mt' if t<117.5 else 'rt')
    f.text(x1,ay+44,'億ドル',28,GREY,'rt')
    notes(f,D['notes'],70,760,28,1860,INK,lh=1.26)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,40,36,INK,maxw=1860)
    f.text(70,175,'逆算の分母は購入価格117.5億ドルと仮定（筆者計算の概算・会社の開示値ではない）',28,NAV,'lt',bold=True)
    yb,yt=780,260
    def Y(v): return yb-(yb-yt)*v/7.0
    f.line(160,yt,160,yb,INK,2)
    for t in (0,2,4.5,6.5,7):
        y=Y(t); f.line(152,y,160,y,INK,2)
        f.text(144,y,('%g'%t),28,GREY,'rm')
    f.text(160,yt-8,'億ドル',28,GREY,'rb')
    w=260
    # left 4.5
    x=280
    f.rect(x,Y(D['lo']),x+w,yb,fill=NAV)
    f.text(x+w/2,Y(D['lo'])-14,'約4.5億ドル',32,INK,'mb',bold=True)
    f.para(x+w/2,yb+16,'シナジーなし\n（÷約26倍）',28,280,INK,lh=1.25,bold=True,anchor='c')
    # mid +2 as a floating bridge from 4.5 to 6.5
    x=720
    f.rect(x,Y(D['hi']),x+w,Y(D['lo']),fill='#E8DCC8',outline=BRZ,width=3)
    f.hatch(x+4,Y(D['hi'])+4,x+w-4,Y(D['lo'])-4,BRZ,step=16,width=3)
    f.dashrect(x,Y(D['hi']),x+w,Y(D['lo']),BRZ,3,12,8)
    f.dash(280+w,Y(D['lo']),x,Y(D['lo']),GREY,2,8,6)
    f.dash(x+w,Y(D['hi']),1160,Y(D['hi']),GREY,2,8,6)
    f.text(x+w/2,Y(D['hi'])-14,'＋約2億ドル',32,BRZ,'mb',bold=True)
    f.para(x+w/2,yb+16,'純シナジー\n（計画・年次は未確定）',28,300,BRZ,lh=1.25,bold=True,anchor='c')
    # right 6.5 hatched as reverse-engineered
    x=1160
    f.rect(x,Y(D['hi']),x+w,yb,fill='#D5DCE6',outline=NAV,width=3)
    f.hatch(x+4,Y(D['hi'])+4,x+w-4,yb-4,NAV,step=16,width=3)
    f.text(x+w/2,Y(D['hi'])-14,'約6.5億ドル',32,INK,'mb',bold=True)
    f.para(x+w/2,yb+16,'シナジー込み\n（÷約18倍）',28,280,INK,lh=1.25,bold=True,anchor='c')
    f.para(1480,300,'参考：CPPの2027年見込み売上高 約20億ドル',28,480,GREY,lh=1.25)
    notes(f,D['notes'],70,880,28,1860,INK,lh=1.24)
    return f
