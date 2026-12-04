from hx import *
SL='24-spacex-cursor'
BG='#E4E8F7'; IND='#2B2F77'; COR='#FF6B4A'; ORB='#C3CAEB'; MUT='#7F86C9'; INK='#1A1D4A'; PAPER='#F4F6FD'
def spark(f,cx,cy,r,col):
    f.poly([(cx,cy-r),(cx+r*0.22,cy-r*0.22),(cx+r,cy),(cx+r*0.22,cy+r*0.22),(cx,cy+r),(cx-r*0.22,cy+r*0.22),(cx-r,cy),(cx-r*0.22,cy-r*0.22)],col)
def frame(f,D):
    for r in (260,420,600): f.circle(1830,1000,r,outline=ORB,width=2)
    for (x,y,r,c) in ((1700,160,26,COR),(1880,260,14,IND),(120,980,20,MUT),(1500,1040,12,COR),(36,1040,12,IND)): spark(f,x,y,r,c)
    f.circle(1360,761,9,fill=MUT); f.circle(1830,740,7,fill=COR)
    title(f,D['title'],70,44,44,INK,maxw=1700)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    x0=700; k=960/600.0; y=190
    for i,r in enumerate(D['rows']):
        yy=y+i*118
        lines=f.wrap(r['name'],28,500)
        n=len(lines)
        for m,l in enumerate(lines): f.text(70,yy+44+(m-(n-1)/2)*34,l,28,INK,'lm',bold=r.get('hi',False))
        # chip
        chip=COR if r['stage']=='提案' else IND
        f.rect(590,yy+18,670,yy+70,fill=chip,r=14); f.text(630,yy+44,r['stage'],30,'#fff','mm',bold=True)
        w=r['v']*k
        f.rect(x0,yy+8,x0+w,yy+80,fill=COR if r.get('hi') else MUT,outline=INK,width=3)
        f.text(x0+w+16,yy+44,r['txt'],40 if r.get('hi') else 34,INK,'lm',bold=True)
    f.rect(1060,330,1930,470,fill=PAPER,outline=COR,width=4,r=14)
    f.para(1084,350,D['callout'],34,820,INK,lh=1.4,bold=True)
    notes(f,D['notes'],70,790,28,1840,INK,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    base=800; k=440/424.74; cw=340
    f.text(70,182,D['unit'],28,'#444','lm')
    ax=250
    f.line(ax,base,ax,base-440*k,INK,3)
    for v in (0,100,200,300,400):
        yy=base-v*k; f.line(ax-10,yy,ax,yy,INK,3); f.text(ax-18,yy,str(v),28,INK,'rm')
    x0=330
    s=D['stock']; r=D['repl']
    hs=s['v']*k; hr=r['v']*k
    f.rect(x0,base-hs,x0+cw,base,fill=IND,outline=INK,width=3)
    f.rect(x0,base-hs-hr,x0+cw,base-hs,fill=COR,outline=INK,width=3)
    f.text(x0+cw/2,base-hs/2-30,s['name'],34,'#fff','mm',bold=True); f.text(x0+cw/2,base-hs/2+14,s['txt'],34,'#fff','mm',bold=True)
    f.para(x0+cw/2,base-hs/2+50,s['sub'],28,cw-20,'#fff',lh=1.3,anchor='c')
    # replaced label right
    ry=base-hs-hr/2
    f.line(x0+cw,ry,x0+cw+50,ry,INK,3)
    f.text(x0+cw+60,ry-18,r['name']+'　'+r['txt'],30,INK,'lm',bold=True); f.text(x0+cw+60,ry+20,r['sub'],28,'#444','lm')
    # total
    ytop=base-hs-hr
    f.text(x0+cw/2,ytop-62,D['total'],34,INK,'mb',bold=True); f.text(x0+cw/2,ytop-14,D['total_sub'],28,'#444','mb')
    # side
    sx=1250; sd=D['side']; hh=sd['v']*k
    f.rect(sx,base-hh,sx+cw,base,fill=PAPER,outline=COR,width=4); f.hatch(sx+3,base-hh+3,sx+cw-3,base-3,'#F7C9BE',step=18,width=4)
    f.dashrect(sx,base-hh,sx+cw,base,COR,4,14,9)
    f.text(sx+cw/2,base-hh-76,sd['name'],34,INK,'mb',bold=True)
    f.text(sx+cw/2,base-hh-34,sd['txt'],40,COR,'mb',bold=True)
    f.text(sx+cw/2,base-hh/2-20,sd['sub'],28,INK,'mm',bold=True) if False else f.para(sx+cw/2,base-hh/2-30,sd['sub'],30,cw-20,INK,lh=1.35,bold=True,anchor='c')
    # tag between
    f.rect(1250-20,200,1930,262,fill=COR,r=14); f.text(1270,231,sd['tag'],32,'#fff','lm',bold=True)
    # gap marker
    f.text(70,224,D['date'],28,INK,'lm',bold=True)
    f.line(ax,base,1600,base,INK,3)
    notes(f,D['notes'],70,860,28,1840,INK,lh=1.3)
    return f
