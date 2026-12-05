from hx import *
SL='40-doordash-instacart'
BG='#E9EDE8'; INK='#24302C'; TEAL='#2C6A62'; FOG='#D5DDD6'; AMB='#C48A3A'; PALE='#F4F7F3'; GREY='#5E6A66'; CASH='#2C6A62'; STK='#C48A3A'; DD='#2C6A62'; IC='#C48A3A'
def deco(f):
    # insulated-bag stitch quilting diamonds (new world; not delivery-red)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(30,1970,40):
        f.line(x,4,x+10,14,TEAL,2)
        f.line(x,1111,x+10,1121,TEAL,2)
    # corner diamonds
    for cx,cy in ((50,70),(1950,70),(50,1055),(1950,1055)):
        f.poly([(cx,cy-16),(cx+16,cy),(cx,cy+16),(cx-16,cy)], FOG)
        f.line(cx,cy-16,cx,cy+16,TEAL,2); f.line(cx-16,cy,cx+16,cy,TEAL,2)
def stamp(f,x,y,s):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,TEAL,3,8,6)
    f.text(x+14,y+22,s,28,TEAL,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,32,36,INK,maxw=1860)
    stamp(f,70,155,'12/4時点で未完了')
    # left: 3 option bars
    f.text(70,215,'1株あたりの選択肢（各棒の長さは65.00ドル）',30,INK,'lt',bold=True)
    opts=[
        ('(1) すべて現金','現金 65.00ドル','',65,0),
        ('(2) すべて株式','DoorDash株 0.3372株','株式部分は株価で変動',0,65),
        ('(3) 混合','現金 48.75ドル','＋ 0.0843株',48.75,16.25),
    ]
    x0,x1=90,980
    def X(v): return x0+(x1-x0)*v/65
    y=300
    for name,a,b,cash,stk in opts:
        f.text(x0,y-8,name,28,INK,'lb',bold=True)
        if cash:
            f.rect(x0,y,X(cash),y+70,fill=CASH)
        if stk:
            f.rect(X(cash),y,X(65),y+70,fill=STK)
            f.hatch(X(cash)+3,y+3,X(65)-3,y+67,'#E6D0A8',step=14,width=3)
        if cash>=65:
            f.text((x0+X(65))/2,y+35,a,28,'#fff','mm',bold=True)
        elif cash==0:
            f.text((x0+X(65))/2,y+22,a,28,INK,'mm',bold=True)
            f.text((x0+X(65))/2,y+50,b,28,INK,'mm')
        else:
            f.text((x0+X(cash))/2,y+35,a,28,'#fff','mm',bold=True)
            f.text((X(cash)+X(65))/2,y+22,'株式',28,INK,'mm',bold=True)
            f.text((X(cash)+X(65))/2,y+50,b,28,INK,'mm')
        f.text(X(65)+12,y+35,'65.00',28,INK,'lm',bold=True)
        y+=120
    f.text(x0,y-20,'混合の現金比率 48.75 ÷ 65.00 ＝ 75%（筆者計算）',28,TEAL,'lt',bold=True)
    f.text(x0,y+14,'基準価格の逆算 65.00 ÷ 0.3372 ≒ 192.8ドル（筆者計算）',28,TEAL,'lt',bold=True)
    # right: 170B cap
    rx,rw=1160,320
    f.text(rx,220,'対価全体（株式価値 約170億ドル）',30,INK,'lt',bold=True)
    # 75 / 25 stack vertical
    y0,h=280,480
    f.rect(rx,y0,rx+rw,y0+h*0.75,fill=CASH)
    f.rect(rx,y0+h*0.75,rx+rw,y0+h,fill=STK)
    f.hatch(rx+4,y0+h*0.75+4,rx+rw-4,y0+h-4,'#E6D0A8',step=14,width=3)
    f.text(rx+rw/2,y0+h*0.75/2-20,'現金 少なくとも75%',28,'#fff','mm',bold=True)
    f.text(rx+rw/2,y0+h*0.75/2+16,'≒127.5億ドル以上',28,'#F4F7F3','mm')
    f.text(rx+rw/2,y0+h*0.75+(h*0.25)/2-16,'株式 25%以下',28,INK,'mm',bold=True)
    f.text(rx+rw/2,y0+h*0.75+(h*0.25)/2+16,'≒42.5億ドル以下',28,INK,'mm')
    f.text(rx+rw+16,y0+h/2-18,'超過時は按分',28,GREY,'lm')
    f.text(rx+rw+16,y0+h/2+18,'プレミアム26%',28,GREY,'lm')
    notes(f,D['notes'],70,800,28,1860,INK,lh=1.24)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,32,36,INK,maxw=1860)
    stamp(f,70,150,'単純合算・12/4時点で別会社（未完了）')
    chip(f,860,150,'DoorDash',28,DD,'#fff',padx=12,pady=5)
    chip(f,1040,150,'Instacart',28,IC,'#fff',padx=12,pady=5)
    x0,x1=400,1480
    def X(p): return x0+(x1-x0)*p/100
    def amt(v):
        return f'{v:,}' if isinstance(v,int) else (f'{v:,.1f}' if isinstance(v,float) and v!=int(v) else f'{int(v):,}' if isinstance(v,float) else str(v))
    y=230
    for row in D['rows']:
        p=float(row['p'].replace('%',''))
        inst=p; dd=100-p
        f.text(70,y+40,row['n'],30,INK,'lm',bold=True)
        f.text(70,y+74,row['u'],28,GREY,'lm')
        f.rect(x0,y,X(dd),y+88,fill=DD)
        f.rect(X(dd),y,x1,y+88,fill=IC)
        f.text((x0+X(dd))/2,y+44,amt(row['d']),28,'#fff','mm',bold=True)
        # Instacart value + % always to the right of the bar (8.4% sliver is too thin)
        f.text(x1+16,y+28,amt(row['i'])+'（Instacart）',28,IC,'lm',bold=True)
        f.text(x1+16,y+62,row['p']+'（筆者計算）',28,INK,'lm')
        y+=130
    notes(f,D['notes'],70,800,28,1860,INK,lh=1.26)
    return f
