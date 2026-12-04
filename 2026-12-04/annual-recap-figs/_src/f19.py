from hx import *
SL='19-nextera-dominion'
BG='#FFFFFF'; BLU='#0B5CAD'; GRN='#2A9D55'; INK='#1B1F27'; GRY='#8A93A0'; ORA='#E8742A'; LG='#EEF1F5'
def frame(f,D):
    f.rect(0,0,W,16,fill=BLU); f.rect(0,H-16,W,H,fill=GRN)
    title(f,D['title'],70,44,46,INK,maxw=1860)
def station(f,x,y,r,col,filled=True):
    f.circle(x,y,r+6,fill=INK)
    f.circle(x,y,r,fill=col if filled else '#fff')
    if not filled: f.circle(x,y,r-6,fill='#fff',outline=col,width=6)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    # section A: line
    y=230; xa,xb=300,1000
    f.rect(xa,y-12,(xa+xb)/2,y+12,fill=GRN); f.rect((xa+xb)/2,y-12,xb,y+12,fill=BLU)
    station(f,xa,y,24,'#fff',False); f.circle(xa,y,24,fill='#fff',outline=GRN,width=8)
    station(f,xb,y,24,'#fff',False); f.circle(xb,y,24,fill='#fff',outline=BLU,width=8)
    f.text(xa,y+52,D['a_from'],34,GRN,'ma',bold=True); f.text(xb,y+52,D['a_to'],34,BLU,'ma',bold=True)
    mx=(xa+xb)/2; f.rect(mx-150,y-62,mx+150,y-24,fill=INK,r=19); f.text(mx,y-43,D['a_mid'],30,'#fff','mm',bold=True)
    f.rect(1100,y-26,1930,y+26,fill=LG,r=6); f.text(1120,y,D['a_tag'],30,INK,'lm',bold=True)
    # section B: inputs
    bx0=120; bw=1760; ne=D['ne']; dm=D['dm']
    wn=bw*D['ne_pct']/100; wd=bw*D['dm_pct']/100
    yb=590; hb=120; yt=350; ht=150
    f.rect(bx0,yt,bx0+wn-20,yt+ht,fill=LG,outline=BLU,width=4,r=10)
    f.text(bx0+20,yt+30,ne['head'],28,BLU,'lm',bold=True); f.text(bx0+20,yt+78,ne['num'],44,INK,'lm',bold=True); f.text(bx0+20+f.tw(ne['num'],44,True)+20,yt+82,ne['sub'],28,'#444','lm')
    f.text(bx0+20,yt+122,'＝ '+ne['short'],30,INK,'lm',bold=True)
    f.rect(bx0+wn+10,yt,bx0+bw,yt+ht,fill=LG,outline=GRN,width=4,r=10)
    f.text(bx0+wn+30,yt+30,dm['head'],28,GRN,'lm',bold=True)
    f.text(bx0+wn+30,yt+72,dm['num']+'　'+dm['x'],32,INK,'lm',bold=True)
    f.text(bx0+wn+30,yt+112,'＝ '+dm['res'],34,INK,'lm',bold=True)
    f.text(bx0+wn+30,yt+142,dm['sub']+'・筆者計算',28,'#444','lm') if False else None
    f.arrow(bx0+wn/2,yt+ht,bx0+wn/2,yb-6,BLU,5,22)
    f.arrow(bx0+wn+wd/2,yt+ht,bx0+wn+wd/2,yb-6,GRN,5,22)
    f.text(bx0+wn+wd/2+20,(yt+ht+yb)/2,dm['res_sub'],28,INK,'lm')  if False else None
    f.text(bx0+wn+wd/2-30,yt+ht+22,dm['sub']+'の株数に交換比率を掛けた数（筆者計算）',28,'#444','rm')
    f.rect(bx0,yb,bx0+wn,yb+hb,fill=BLU,outline=INK,width=4); f.rect(bx0+wn,yb,bx0+bw,yb+hb,fill=GRN,outline=INK,width=4)
    f.text(bx0+wn/2,yb+hb/2,D['ne_lab'],46,'#fff','mm',bold=True); f.text(bx0+wn+wd/2,yb+hb/2,D['dm_lab'],30,'#fff','mm',bold=True)
    f.text(bx0,yb+hb+36,D['bar_head'],30,INK,'lm',bold=True)
    f.text(bx0,yb+hb+90,D['calc'],30,INK,'lm')
    f.text(bx0,yb+hb+144,D['cash'],30,INK,'lm')
    notes(f,D['notes'],70,935,28,1860,INK,lh=1.38)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    S=D['stations']; n=len(S); x0=130; x1=1800; ly=470
    xs=[x0+(x1-x0)*i/(n-1) for i in range(n)]
    # line segments
    for i in range(n-1):
        done=S[i+1]['k']=='done'
        if done: f.rect(xs[i],ly-11,xs[i+1],ly+11,fill=BLU)
        else: f.dash(xs[i],ly,xs[i+1],ly,BLU,10,18,12)
    # now marker
    nx=(xs[7]+xs[8])/2
    f.line(nx,ly-52,nx,ly+52,ORA,7)
    for i,s in enumerate(S):
        up=(i%2==0); k=s['k']
        if k=='done': f.circle(xs[i],ly,22,fill=INK); f.circle(xs[i],ly,13,fill=BLU)
        else:
            f.circle(xs[i],ly,22,fill=INK); f.circle(xs[i],ly,15,fill='#fff'); 
            if k=='end': f.circle(xs[i],ly,7,fill=ORA)
        lw=330
        tx=xs[i]
        lines=f.wrap(s['t'],28,lw)
        h=34*(len(lines))+40
        if up:
            f.line(tx,ly-24,tx,ly-70,GRY,3)
            yy=ly-74-h
        else:
            f.line(tx,ly+24,tx,ly+70,GRY,3)
            yy=ly+78
        anc='ma'
        xx=tx
        if i==0: xx=tx+60
        if i==n-1: xx=tx-40
        col=BLU if k=='done' else ORA
        f.text(xx,yy,s['d'],30,col,anc,bold=True)
        for m,l in enumerate(lines): f.text(xx,yy+40+m*34,l,28,INK,anc)
    # pending box
    f.rect(1130,650,1930,750,fill='#FFF3E8',outline=ORA,width=4)
    f.para(1150,666,D['pending'],28,760,INK,lh=1.35,bold=True)
    # legend
    f.line(110,656,110,692,ORA,7); f.text(136,674,D['now'],28,INK,'lm')
    f.circle(110,716,13,fill=INK); f.circle(110,716,7,fill=BLU); f.text(136,716,D['legend'][0],28,INK,'lm')
    f.circle(110,758,13,fill=INK); f.circle(110,758,8,fill='#fff'); f.text(136,758,D['legend'][1],28,INK,'lm')
    notes(f,D['notes'],70,850,28,1860,INK,lh=1.35)
    return f
