from hx import *
SL='16-shell-arc'
BG='#F3ECDA'; CONT='#E5DAC0'; INK='#16282B'; TEAL='#0E5A63'; AMB='#E09A2B'; BRN='#8B6B3D'
def frame(f,D):
    for r in range(120,1400,64): f.circle(1750,980,r,outline=CONT,width=2)
    f.rect(26,26,W-26,H-26,outline=INK,width=3); f.rect(38,38,W-38,H-38,outline=INK,width=1)
    for x in range(110,W-100,100):
        f.line(x,26,x,38,INK,2); f.line(x,H-38,x,H-26,INK,2)
    return title(f,D['title'],76,56,44,INK,maxw=1850)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    s=D['stock']; c=D['cash']
    x0=110; k=1400/32.80; y=300; h=120
    ws=s['v']*k; wc=c['v']*k
    f.text(x0,205,D['total'],32,INK,'lm',bold=True)
    f.text(W-76,255,D['unit'],28,'#444','rm')
    f.line(x0,236,x0+ws+wc,236,INK,3); f.line(x0,226,x0,246,INK,3); f.line(x0+ws+wc,226,x0+ws+wc,246,INK,3)
    f.rect(x0,y,x0+ws,y+h,fill=TEAL,outline=INK,width=4)
    f.rect(x0+ws,y,x0+ws+wc,y+h,fill=AMB,outline=INK,width=4)
    f.text(x0+ws/2,y+h/2-22,s['name'],36,'#fff','mm',bold=True); f.text(x0+ws/2,y+h/2+26,s['txt'],48,'#fff','mm',bold=True)
    f.text(x0+ws+wc/2,y+h/2-22,c['name'],36,INK,'mm',bold=True); f.text(x0+ws+wc/2,y+h/2+26,c['txt'],48,INK,'mm',bold=True)
    f.text(x0+ws/2,y+h+16,s['pct'],34,TEAL,'ma',bold=True); f.text(x0+ws/2,y+h+62,s['calc'],30,INK,'ma')
    f.text(x0+ws+wc/2,y+h+16,c['pct'],34,'#8A5A00','ma',bold=True)
    # refs
    lx=x0+32.80*k
    f.dash(lx,y+h,lx,810,INK,3,14,9)
    yy=590
    for r in D['refs']:
        w=r['v']*k
        f.text(x0,yy-26,r['label']+('　'+r['calc'] if r['calc'] else ''),30,INK,'lm',bold=True)
        f.rect(x0,yy,x0+w,yy+56,fill=BRN,outline=INK,width=3)
        f.text(x0+w+16,yy+28,r['txt'],40,INK,'lm',bold=True)
        f.text(lx+22,yy+28,r['prem'],30,INK,'lm',bold=True) if False else f.para(lx+22,yy+2,r['prem'],28,W-76-lx-22,INK,lh=1.2,bold=True)
        yy+=120
    f.text(lx,830,'32.80',30,INK,'ma',bold=True)
    notes(f,D['notes'],70,925,28,1860,INK)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    base=765; k=3.1; cw=340; xs=[300,940]
    f.text(1560,255,D['unit'],28,'#444','lm')
    f.line(150,base,1480,base,INK,3)
    for col,x in zip(D['cols'],xs):
        y=base
        parts=((col['cash'],AMB,INK,D['seg'][0]),(col['stock'],TEAL,'#fff',D['seg'][1]),(col['debt'],BG,INK,D['seg'][2]))
        ytops=[]
        for i,(v,fc,tc,nm) in enumerate(parts):
            h=v*k
            f.rect(x,y-h,x+cw,y,fill=fc,outline=INK,width=3)
            if i==2: f.hatch(x+3,y-h+3,x+cw-3,y-3,BRN,step=16,width=3)
            lab=f'{nm}　{v}'
            if i==2:
                f.rect(x+14,y-h/2-33,x+cw-14,y-h/2+33,fill=BG); f.text(x+cw/2,y-h/2-15,nm,28,INK,'mm',bold=True); f.text(x+cw/2,y-h/2+19,str(v),30,INK,'mm',bold=True)
            else: f.text(x+cw/2,y-h/2,lab,32,tc,'mm',bold=True)
            ytops.append((y-h,y)); y-=h
        # equity bracket (cash+stock)
        yt=ytops[1][0]; yb=ytops[0][1]; bx=x+cw+16
        f.line(bx,yt,bx,yb,INK,3); f.line(bx-12,yt,bx,yt,INK,3); f.line(bx-12,yb,bx,yb,INK,3)
        f.text(bx+16,(yt+yb)/2-18,'株式価値',30,INK,'lm',bold=True); f.text(bx+16,(yt+yb)/2+22,col['eq_txt'].replace('株式価値 ',''),30,INK,'lm',bold=True)
        # EV
        f.text(x+cw/2,y-16,col['ev_txt'],38,INK,'ms',bold=True)
        f.text(x+cw/2,base+18,col['head'],36,INK,'ma',bold=True)
        for m,l in enumerate(f.wrap(col['sub'],28,cw+220)): f.text(x+cw/2,base+64+m*34,l,28,'#444','ma')
    # legend
    lx=1560; ly=380
    f.text(lx,ly-50,'凡例',30,INK,'lm',bold=True)
    for i,(fc,nm) in enumerate(((AMB,D['seg'][0]),(TEAL,D['seg'][1]),(None,D['seg'][2]))):
        yy=ly+i*52
        f.rect(lx,yy-14,lx+30,yy+14,fill=fc or BG,outline=INK,width=2)
        if fc is None: f.hatch(lx+2,yy-12,lx+28,yy+12,BRN,step=9,width=2)
        f.text(lx+44,yy,nm,28,INK,'lm')
    notes(f,D['notes'],70,925,28,1860,INK,lh=1.25)
    return f
