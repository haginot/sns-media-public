from hx import *
SL='S04-aeon-sunday-tob'
BG='#E4EBDD'; GREEN='#2F6B47'; LG='#A9C7A0'; WOOD='#C99A5B'; INK='#1F3326'; PEG='#D3DCCB'; ORG='#D9822B'
def peg(f):
    for y in range(130,1000,40):
        for x in range(20,2000,40): f.circle(x,y,3,fill=PEG)
    f.rect(0,1070,2000,1125,fill=WOOD)
    for x in range(0,2000,160): f.line(x,1070,x,1125,'#A97B40',3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); peg(f)
    title(f,D['title'],60,36,42,INK,maxw=1860)
    f.rect(40,110,1960,890,fill='#fff',r=16,outline=GREEN,width=4)
    x0,x1=260,1700; yt,yb=200,760
    def Y(v): return yb-(v-1000)/350*(yb-yt)
    for v in (1000,1100,1200,1300):
        f.line(x0,Y(v),x1+60,Y(v),'#E3E9DF',2); f.text(x0-14,Y(v),f'{v:,}円',28,INK,'rm')
    f.dash(x0,Y(1300),x1-40,Y(1300),ORG,4,14,10)
    f.text(x0+10,Y(1300)-30,D['ask'],28,ORG,'lm',bold=True)
    pts=D['pts']; n=len(pts); xs=[x0+60+i*(x1-x0-60)/(n-1) for i in range(n)]
    for i in range(n-1):
        f.line(xs[i],Y(pts[i][1]),xs[i+1],Y(pts[i][1]),GREEN,5); f.line(xs[i+1],Y(pts[i][1]),xs[i+1],Y(pts[i+1][1]),GREEN,5)
    for x,(d,v,pr) in zip(xs,pts):
        last=v==1280
        f.circle(x,Y(v),14 if last else 11,fill=GREEN if not last else ORG)
        if last:
            f.text(x+24,Y(v)-4,f'{v:,}円',32,INK,'lb',bold=True); f.text(x+24,Y(v)+4,pr,28,GREEN,'lt',bold=True)
        else: f.text(x,Y(v)-22,f'{v:,}円（{pr}）',30,INK,'mb',bold=True)
        f.text(x,yb+30,d,30,INK,'mt',bold=True)
    f.text(xs[0]-30,yb+70,'提案日',28,INK,'lt')
    chip(f,1900,yb+64,D['agree'],28,GREEN,anchor='r')
    chip(f,x0,820,D['calc'],28,INK)
    notes(f,D['notes'],60,910,28,1880,INK,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); peg(f)
    title(f,D['title'],60,36,42,INK,maxw=1860)
    f.rect(40,110,1960,520,fill='#fff',r=16,outline=GREEN,width=4)
    f.text(80,150,'イオンの所有割合（サンデー株）',30,INK,'lm',bold=True)
    bx=260; w=1300
    for i,(l,v,s) in enumerate(D['bars']):
        y=200+i*120
        f.text(bx-20,y+35,l,32,INK,'rm',bold=True)
        f.rect(bx,y,bx+w,y+70,fill='#F1F4EE',outline=LG,width=2)
        f.rect(bx,y,bx+w*v/100,y+70,fill=GREEN if i else LG)
        f.text(bx+w*v/100+16,y+35,s,30,INK,'lm',bold=True)
    f.text(bx+w,195,'100％',28,INK,'rb')
    for j,l in enumerate(f.wrap(D['tender'],28,1800)): f.text(80,450+j*38,l,28,INK,'lt')
    f.rect(40,545,1960,900,fill='#fff',r=16,outline=GREEN,width=4)
    f.text(80,585,'TOBの発表から完全子会社化まで（2026年）',30,INK,'lm',bold=True)
    tl=D['tl']; xs=[200+i*316 for i in range(len(tl))]
    f.line(xs[0],700,xs[-1],700,WOOD,8)
    for x,(d,t) in zip(xs,tl):
        f.circle(x,700,16,fill=GREEN)
        f.text(x,665,d,32,INK,'mb',bold=True)
        for j,l in enumerate(f.wrap(t,28,290)): f.text(x,735+j*38,l,28,INK,'mt')
    notes(f,D['notes'],60,915,28,1880,INK,lh=1.3)
    return f
