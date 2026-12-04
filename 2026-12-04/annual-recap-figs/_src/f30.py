from hx import *
SL='30-spirit-hottopic'
BG='#1E1033'; GR='#2C1A4D'; ORG='#FF8A1F'; LIM='#A6E22E'; BONE='#F6F0E4'; PLUM='#5A3590'; INK='#1E1033'; LAV='#CDBDF0'
def bat(f,cx,cy,s,col):
    half=[(0,-0.5),(0.18,-0.95),(0.4,-0.5),(1.1,-0.85),(1.9,-0.35),(1.55,-0.25),(1.7,0.15),(1.25,0.0),(1.1,0.4),(0.7,0.05),(0.35,0.5),(0,0.35)]
    pts=[(cx+x*s,cy+y*s) for x,y in half]+[(cx-x*s,cy+y*s) for x,y in reversed(half)]
    f.poly(pts,col)
def deco(f):
    f.circle(1850,92,50,fill='#FFE9A8'); f.circle(1872,80,44,fill=BG)
    bat(f,1700,70,26,PLUM); bat(f,1560,115,18,PLUM)
    # jagged ground
    pts=[(0,1125)]
    x=0
    while x<=2000:
        pts.append((x,1085 if (x//50)%2==0 else 1060)); x+=50
    pts.append((2000,1125)); f.poly(pts,GR)
def panel(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=BONE,r=10)
    for i in range(int((x1-x0)/40)):
        xx=x0+20+i*40
        f.poly([(xx,y0),(xx+20,y0),(xx+10,y0-14)],BONE) if False else None
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],60,40,44,BONE,maxw=1560)
    panel(f,50,140,1950,820)
    f.text(100,185,D['unit'],28,INK,'lm')
    k=1400/1594.0; x0=130
    cols={'Spirit Halloween':ORG,'Spirit Christmas':LIM,"Spencer's":PLUM,'Hot Topic':INK,'BoxLunch':'#8B5CD0'}
    ys=[300,520]
    for r,y in zip(D['rows'],ys):
        f.text(x0,y-64,r['name'],36,INK,'lm',bold=True)
        xx=x0
        for s in r['segs']:
            w=s['v']*k
            c=cols[s['n']]
            f.rect(xx,y,xx+w,y+100,fill=c,outline=INK,width=3)
            tc='#fff' if c in (PLUM,INK,'#8B5CD0') else INK
            if w>200:
                f.text(xx+w/2,y+32,s['n'],28,tc,'mm',bold=True); f.text(xx+w/2,y+68,s['t'],30,tc,'mm',bold=True)
            else:
                f.line(xx+w/2,y,xx+w/2,y-44,INK,3)
                f.text(xx+w/2+10,y-62,s['n']+' '+s['t'],28,INK,'lm',bold=True) if False else f.text(xx+w/2-10,y-52,s['n']+' '+s['t'],28,INK,'rm',bold=True)
            xx+=w
        f.text(xx+16,y+30,f"{r['total']:,}",44,INK,'lm',bold=True); f.text(xx+16,y+74,'割合 '+r['pct']+'（筆者計算）',28,INK,'lm')
    # brackets under 通年
    y=520+100+16; xa=x0+650*k; xb=x0+1545*k
    f.line(x0,y,xa-6,y,PLUM,5); f.line(x0,y-10,x0,y,PLUM,5); f.line(xa-6,y-10,xa-6,y,PLUM,5)
    f.line(xa+6,y,xb,y,INK,5); f.line(xa+6,y-10,xa+6,y,INK,5); f.line(xb,y-10,xb,y,INK,5)
    a=D['br_a'].split('\n'); b=D['br_b'].split('\n')
    f.text(x0,y+14,a[0],28,PLUM,'lt',bold=True); f.text(x0,y+48,a[1],28,PLUM,'lt')
    f.text(xa+12,y+14,b[0],28,INK,'lt',bold=True); f.text(xa+12,y+48,b[1],28,INK,'lt')
    f.text(100,775,D['total_txt'],30,INK,'lm',bold=True)
    notes(f,D['notes'],60,850,28,1880,BONE,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],60,40,44,BONE,maxw=1620)
    panel(f,50,170,1950,830)
    ax0,ax1=200,1800; ay=330
    f.line(ax0,ay,ax1,ay,INK,5)
    n=D['y1']-D['y0']; stp=(ax1-ax0)/(n+1)
    for i in range(n+2):
        x=ax0+i*stp; f.line(x,ay-10,x,ay+10,INK,3)
    xs=ax0; xe=ax0+n*stp
    f.rect(xs,ay-10,xe,ay+10,fill=PLUM)
    f.rect(xe,ay-12,xe+stp,ay+12,fill=ORG)
    for yy in (2013,2018,2023,2026):
        x=ax0+(yy-2013)*stp; f.text(x,ay+22,str(yy)+'年',28,INK,'mt',bold=True)
    f.circle(xs,ay,14,fill=PLUM)
    f.line(xs,ay-42,xe,ay-42,PLUM,5); f.line(xs,ay-52,xs,ay-42,PLUM,5); f.line(xe,ay-52,xe,ay-42,PLUM,5)
    f.text((xs+xe)/2,ay-60,D['own'],32,PLUM,'mb',bold=True)
    a=D['start'].split('\n')
    f.text(xs,ay+72,a[1],28,INK,'lt')
    zy=650
    f.dash(xe,ay+14,300,zy-70,ORG,4,14,9); f.dash(xe+stp,ay+14,1700,zy-70,ORG,4,14,9)
    f.text(330,zy-150,D['zoom_head'],32,INK,'lm',bold=True)
    f.line(300,zy,1700,zy,INK,5)
    xa,xb=480,1520
    f.line(xa,zy,xb,zy,ORG,10)
    for x,e in ((xa,D['ev'][0]),(xb,D['ev'][1])):
        f.circle(x,zy,16,fill=ORG,outline=INK,width=3)
        f.text(x,zy-30,e['d'],32,INK,'mb',bold=True)
        yy=zy+30
        for l in e['t'].split('\n'): f.text(x,yy,l,28,INK,'mt'); yy+=34
    chip(f,(xa+xb)/2,zy-90,D['gap'],28,INK,BONE,padx=14,pady=6,anchor='c')
    notes(f,D['notes'],60,860,28,1880,BONE,lh=1.3)
    return f
