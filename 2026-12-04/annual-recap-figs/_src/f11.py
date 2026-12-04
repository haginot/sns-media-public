from hx import *
import datetime
SL='11-paraform-series-b'
BG='#F5F8F4'; GRID='#DCE7DD'; CH='#22272B'; MINT='#1B9A73'; DMINT='#126B50'; GREYG='#8B9A94'
def frame(f):
    for x in range(0,W,40): f.line(x,0,x,H,GRID,2 if x%200 else 3)
    for y in range(0,H,40): f.line(0,y,W,y,GRID,2 if y%200 else 3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    f.rect(50,36,W-50,176,fill=BG)
    f.rect(70,50,82,150,fill=MINT)
    title(f,D['title'],104,50,44,CH,maxw=1830)
    base=830; k=546/65; bx=420; bw=270
    y=base; mids=[]
    cols=[GREYG,DMINT,MINT]
    for p,c in zip(D['parts'],cols):
        h=p['v']*k
        f.rect(bx,y-h,bx+bw,y,fill=BG if p['kind']=='est' else c,outline=CH,width=3)
        if p['kind']=='est':
            f.rect(bx+3,y-h+3,bx+bw-3,y-3,fill='#D6EFE6'); f.hatch(bx+3,y-h+3,bx+bw-3,y-3,MINT,step=18,width=3)
            f.dashrect(bx,y-h,bx+bw,y,CH,3,14,8)
        mids.append((y-h/2,y-h,y)); y-=h
    ytop=y
    f.text(bx+bw/2,ytop-14,D['total'].split('（')[0],40,CH,'ms',bold=True)
    f.text(bx+bw/2,ytop-60,'（'+D['total'].split('（')[1],28,'#444','ms')
    # right labels
    for p,(ym,y0,y1) in zip(D['parts'],mids):
        lx=bx+bw+60; ly=ym
        f.line(bx+bw,ym,lx-8,ly,CH,2)
        f.text(lx,ly-24,p['name']+'　'+p['amt'],38,CH,'lm',bold=True)
        f.text(lx,ly+16,p['calc'],30,'#444','lm')
    # cumulative bracket A後
    ya=mids[1][1]; yb=mids[0][2]
    f.line(bx-24,ya,bx-24,yb,CH,3); f.line(bx-24,ya,bx-8,ya,CH,3); f.line(bx-24,yb,bx-8,yb,CH,3)
    ym=(ya+yb)/2
    for i,l in enumerate(D['cum_a'].split('\n')): f.text(bx-40,ym-20+i*40,l,32,CH,'rm',bold=(i==1))
    # callout
    cx0=1250; f.rect(cx0,230,W-70,400,fill=BG,outline=MINT,width=4)
    f.para(cx0+24,252,D['callout'],36,W-70-cx0-48,CH,lh=1.4,bold=True)
    notes(f,D['notes'],70,880,28,1860,CH)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    f.rect(50,36,W-50,176,fill=BG)
    f.rect(70,50,82,150,fill=MINT)
    title(f,D['title'],104,50,44,CH,maxw=1830)
    base=790; k=480/80; X0=300; X1=1200
    d0=datetime.date.fromisoformat(D['bars'][0]['date']); d1=datetime.date.fromisoformat(D['bars'][-1]['date'])
    pp=(X1-X0)/(d1-d0).days; bw=170
    f.line(120,base,X1+200,base,CH,3)
    for b in D['bars']:
        cx=X0+(datetime.date.fromisoformat(b['date'])-d0).days*pp; h=b['v']*k
        f.rect(cx-bw/2,base-h,cx+bw/2,base,fill=MINT,outline=CH,width=3)
        top=base-h
        if b['over']:
            f.rect(cx-bw/2,top-44,cx+bw/2,top,fill=BG); f.dashrect(cx-bw/2,top-44,cx+bw/2,top,CH,3,12,8)
            f.hatch(cx-bw/2+2,top-42,cx+bw/2-2,top-2,'#BFE3D6',step=14,width=2)
            top-=44
        f.text(cx,top-14,b['txt'],36,CH,'ms',bold=True)
        f.line(cx,base,cx,base+14,CH,3)
        f.text(cx,base+22,b['dlabel'],30,CH,'ma',bold=True)
        f.text(cx,base+60,b['ev'],28,'#444','ma')
    # quotes
    qx=1480; f.rect(qx-30,230,W-60,780,fill=BG,outline=CH,width=3)
    f.text(qx,262,D['quote_head'],34,CH,'lm',bold=True)
    y=310
    for b in D['bars']:
        f.rect(qx,y+6,qx+22,y+28,fill=MINT)
        f.text(qx+36,y+18,b['dlabel'],30,CH,'lm',bold=True)
        y=f.para(qx,y+44,'“'+b['quote']+'”',28,W-60-qx-30,'#333',lh=1.35)+36
    notes(f,D['notes'],70,925,28,1860,CH)
    return f
