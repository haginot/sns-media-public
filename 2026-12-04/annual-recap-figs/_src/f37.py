from hx import *
SL='37-world-tsi-infinity'
BG='#F4EEE8'; INK='#2A1F24'; WINE='#7A3048'; SAND='#D9CBBE'; PALE='#FBF7F3'; GREY='#6E625C'; TSI='#3D4A5C'; SUM='#A89080'
def deco(f):
    # pinked (zigzag) fabric-swatch edges (new world; not hangers)
    def pinked(y, up=1):
        pts=[(0,y)]
        x=0
        while x<=2000:
            pts += [(x+10,y-12*up),(x+20,y)]
            x+=20
        pts += [(2000,y),(2000,y+16*up*(-1 if False else 0)+ (0 if up==1 else 0))]
        # just draw zigzag line
        for i in range(0,2000,20):
            f.line(i,y,i+10,y-10*up,WINE,2)
            f.line(i+10,y-10*up,i+20,y,WINE,2)
    pinked(18,1); pinked(1108,-1)
    f.rect(0,0,2000,8,fill=SAND); f.rect(0,1117,2000,1125,fill=SAND)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    # two panels
    # sales
    f.text(70,175,'売上（億円）',32,INK,'lt',bold=True)
    x0,yb,yt=120,720,250
    def YS(v): return yb-(yb-yt)*v/4600
    w=130
    xs=[(200,D['ws'],WINE,'ワールド\n2,840.14','約5.6％'),
        (380,D['ts'],TSI,'TSIHD\n1,670.85','約2.6％')]
    f.line(x0,yb,560,yb,INK,2)
    for t in (0,1670,2840,4511):
        y=YS(t); f.line(x0,y,x0+8,y,INK,2); f.text(x0-8,y,f'{t:,}',28,GREY,'rm')
    for x,v,c,lab,m in xs:
        f.rect(x,YS(v),x+w,yb,fill=c)
        f.text(x+w/2,YS(v)-10,f'{v:,.2f}',28,INK,'mb',bold=True)
        f.para(x+w/2,yb+12,lab,28,160,INK,lh=1.2,bold=True,anchor='c')
    # simple sum hatched, not a forecast
    x=560
    f.rect(x,YS(D['sum_s']),x+w,yb,fill=PALE,outline=SUM,width=3)
    f.hatch(x+3,YS(D['sum_s'])+3,x+w-3,yb-3,SUM,step=14,width=3)
    f.dashrect(x,YS(D['sum_s']),x+w,yb,SUM,3,12,8)
    f.text(x+w/2,YS(D['sum_s'])-10,'約4,511',28,INK,'mb',bold=True)
    f.para(x+w/2,yb+12,'単純合算\n（筆者計算）',28,170,SUM,lh=1.2,bold=True,anchor='c')
    # OP
    f.text(900,175,'営業利益（億円）',32,INK,'lt',bold=True)
    def YO(v): return yb-(yb-yt)*v/200
    f.line(900,yb,1550,yb,INK,2)
    for t in (0,43.25,160.28,200):
        y=YO(t); f.line(900,y,908,y,INK,2); f.text(892,y,('%g'%t),28,GREY,'rm')
    xo=[(980,D['wo'],WINE,'ワールド\n160.28','約5.6％'),
        (1220,D['to'],TSI,'TSIHD\n43.25','約2.6％')]
    for x,v,c,lab,m in xo:
        f.rect(x,YO(v),x+w,yb,fill=c)
        f.text(x+w/2,YO(v)-10,f'{v}',28,INK,'mb',bold=True)
        f.para(x+w/2,yb+12,lab,28,180,INK,lh=1.2,bold=True,anchor='c')
    f.text(1220,yb+84,'営業利益率（筆者計算）：ワールド 約5.6％ ／ TSIHD 約2.6％',28,INK,'mt',bold=True)
    notes(f,D['notes'],70,900,28,1860,INK,lh=1.24)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    chip(f,70,165,'株式移転比率 ワールド1：TSIHD0.8　／　12/4時点で未完了',28,WINE,'#fff',padx=14,pady=6)
    # left company bars
    def block(x,y,title,iss,tre,net,col,ratio):
        f.rect(x,y,x+620,y+250,fill=PALE,outline=SAND,width=2,r=8)
        f.text(x+20,y+24,title,30,INK,'lt',bold=True)
        f.text(x+20,y+70,'発行済 '+iss+'株',28,INK,'lt')
        f.text(x+20,y+108,'自己株式 '+tre+'株',28,GREY,'lt')
        f.text(x+20,y+150,'自己株式を除く '+net+'株',30,col,'lt',bold=True)
        f.text(x+20,y+200,'× '+ratio+'  →  '+ (net if ratio=='1' else D['t_new']) +'株',30,INK,'lt',bold=True)
    block(70,230,'ワールド',D['w_iss'],D['w_tre'],D['w_net'],WINE,'1')
    block(70,510,'TSIHD',D['t_iss'],D['t_tre'],D['t_net'],TSI,'0.8')
    f.arrow(720,490,860,490,INK,4,18)
    # right stack 100%
    x0,y0,w,h=920,250,280,520
    hw=h*0.626
    f.rect(x0,y0,x0+w,y0+hw,fill=WINE)
    f.rect(x0,y0+hw,x0+w,y0+h,fill=TSI)
    f.text(x0+w/2,y0+hw/2,D['pw'],40,'#fff','mm',bold=True)
    f.text(x0+w/2,y0+hw/2+40,'旧ワールド株主',28,'#F4EEE8','mm')
    f.text(x0+w/2,y0+hw+(h-hw)/2,D['pt'],40,'#fff','mm',bold=True)
    f.text(x0+w/2,y0+hw+(h-hw)/2+40,'旧TSIHD株主',28,'#E8EEF4','mm')
    f.text(x0+w+24,y0+20,'新会社が交付する新株式',28,INK,'lt',bold=True)
    f.text(x0+w+24,y0+60,D['new']+'株（予定）',32,INK,'lt',bold=True)
    f.para(x0+w+24,y0+120,'76,282,197 ÷ 121,858,487\n＝ 約62.6％（筆者計算）',28,680,INK,lh=1.3)
    notes(f,D['notes'],70,800,28,1860,INK,lh=1.24)
    return f
