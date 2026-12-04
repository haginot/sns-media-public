from hx import *
SL='S02-marugame-price'
BG='#F7EBD3'; WOOD='#B9824A'; WOOD2='#9C6A36'; INK='#3B2412'; DASHI='#E2A33C'; RED='#C8462E'; NAVY='#24405E'; TRAY='#FFF8EA'; STEAM='#FFFFFF'
def counter(f):
    f.rect(0,1050,2000,1125,fill=WOOD)
    for x in range(0,2000,250): f.line(x,1050,x,1125,WOOD2,3)
    f.line(0,1050,2000,1050,WOOD2,5)
    for cx in (1830,1900):
        for k in range(3):
            y=40+k*22; f.line(cx-10,y,cx+10,y+11,'#E9D3AE',4); f.line(cx+10,y+11,cx-10,y+22,'#E9D3AE',4)
def tray(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=WOOD2,r=22); f.rect(x0+10,y0+10,x1-10,y1-10,fill=TRAY,r=14)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); counter(f)
    title(f,D['title'],60,40,42,INK,maxw=1740)
    tray(f,40,120,1960,870)
    f.rect(90,150,126,180,fill=DASHI); f.text(136,165,'客数（棒）',28,INK,'lm',bold=True)
    f.line(330,165,380,165,NAVY,5); f.circle(355,165,8,fill=NAVY); f.text(390,165,'客単価（折れ線）',28,INK,'lm',bold=True)
    f.text(1910,165,'前年同月比（％）、軸は90〜110',28,INK,'rm')
    x0=250; x1=1900; n=len(D['months']); step=(x1-x0)/n
    yt,yb=230,650
    def Y(v): return yb-(v-90)/20*(yb-yt)
    for v in (90,95,100,105,110):
        f.line(x0,Y(v),x1,Y(v),'#EAD9B8' if v!=100 else INK,2 if v!=100 else 3)
        f.text(x0-12,Y(v),str(v),28,INK,'rm')
    for i,(c,p) in enumerate(zip(D['cust'],D['price'])):
        cx=x0+step*(i+0.5)
        f.rect(cx-34,min(Y(c),Y(100)),cx+34,max(Y(c),Y(100)),fill=DASHI)
    pts=[(x0+step*(i+0.5),Y(p)) for i,p in enumerate(D['price'])]
    for a,b in zip(pts,pts[1:]): f.line(a[0],a[1],b[0],b[1],NAVY,5)
    for x,y in pts: f.circle(x,y,8,fill=NAVY)
    for e in D['ev']:
        x=x0+step*(e['i']+e['frac'])
        f.dash(x,yt-10,x,yb,RED,4,12,8)
    e0,e1=D['ev']
    f.text(x0+step*(e0['i']+e0['frac'])+10,yt+6,e0['t'],28,RED,'lt',bold=True)
    f.text(x0+step*(e1['i']+e1['frac'])-10,yt+6,e1['t'],28,RED,'rt',bold=True)
    # month + value rows
    for i,m in enumerate(D['months']):
        cx=x0+step*(i+0.5)
        f.text(cx,yb+12,m,28,INK,'mt',bold=True)
        f.text(cx,yb+96,f"{D['cust'][i]:.1f}",28,'#8A5A10','mt',bold=True)
        f.text(cx,yb+136,f"{D['price'][i]:.1f}",28,NAVY,'mt',bold=True)
    for i,yv in D['years']: f.text(x0+step*i+4,yb+50,yv,28,INK,'lt')
    f.text(x0-12,yb+110,'客数',28,'#8A5A10','rm',bold=True); f.text(x0-12,yb+150,'客単価',28,NAVY,'rm',bold=True)
    notes(f,D['notes'],60,885,28,1880,INK,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); counter(f)
    title(f,D['title'],60,40,44,INK,maxw=1740)
    tray(f,40,120,1960,920)
    xs=[720,1080,1440]
    for x,c in zip(xs,D['cols']): f.text(x,170,c,30,INK,'mm',bold=True)
    f.text(1770,170,D['chg_head'],28,INK,'mm',bold=True)
    y=220
    for it in D['items']:
        f.rect(80,y,1920,y+120,fill='#F3E2C2',r=60)
        f.circle(150,y+60,40,fill=WOOD2); f.circle(150,y+60,30,fill='#F6E0A8')
        f.text(215,y+60,it['n'],34,INK,'lm',bold=True)
        p=it['p']
        for j,(x,v) in enumerate(zip(xs,p)):
            col=RED if j==1 else (NAVY if j==2 else INK)
            f.rect(x-110,y+22,x+110,y+98,fill='#fff',outline=col,width=4,r=12)
            f.text(x,y+60,f'{v}円',38,col,'mm',bold=True)
        for a,b in ((xs[0],xs[1]),(xs[1],xs[2])):
            f.arrow(a+116,y+60,b-118,y+60,INK,4,16)
        d1=p[1]-p[0]; d2=p[2]-p[1]
        f.text((xs[0]+xs[1])/2,y+38,f'+{d1}',28,RED,'mb',bold=True)
        f.text((xs[1]+xs[2])/2,y+38,f'−{-d2}',28,NAVY,'mb',bold=True)
        f.text(1770,y+60,it['chg'],38,NAVY if it['chg'].startswith('−') else INK,'mm',bold=True)
        y+=138
    notes(f,D['notes'],60,940,28,1880,INK,lh=1.28)
    return f
