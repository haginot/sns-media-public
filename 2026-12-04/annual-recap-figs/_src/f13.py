from hx import *
SL='13-seven-i-fy2026'
BG='#F3F2EE'; INK='#1D1D22'; MAG='#B4235A'; TEAL='#0F8B8D'; SLATE='#4D5964'; GR='#C9C7BF'
def frame(f,D):
    f.rect(0,0,W,40,fill='#E4E2DA'); f.rect(0,H-40,W,H,fill='#E4E2DA')
    for x in range(30,W,60):
        f.circle(x,20,9,fill=BG); f.circle(x,H-20,9,fill=BG)
    title(f,D['title'],70,56,44,INK,maxw=1860)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.rect(70,120,W-70,172,fill=INK); f.text(W/2,146,D['strip'],34,'#fff','mm',bold=True)
    zero=300; k=390/1572726; x0=110; slot=250; bw=150
    cols={'three':[MAG,'#CF5580','#E08CAA'],'overseas':[SLATE],'up':[TEAL]}
    cum=0; ci=0; xs=[]
    f.line(100,zero,1930,zero,INK,3)
    for i,s in enumerate(D['steps']):
        cx=x0+slot*i+slot/2; y0=zero-cum*k*-1*-1 if False else zero+(-cum)*k
        new=cum+s['d']; y1=zero+(-new)*k
        top,bot=min(y0,y1),max(y0,y1)
        if s['grp']=='three': col=cols['three'][ci]; ci+=1
        else: col=cols[s['grp']][0]
        f.rect(cx-bw/2,top,cx+bw/2,max(bot,top+4),fill=col,outline=INK,width=3)
        # connector
        f.dash(cx+bw/2,y1,cx+slot-bw/2,y1,'#777',2,8,6)
        lab=('＋' if s['d']>0 else '−')+fmt(abs(s['d']))
        f.text(cx,max(bot,top+4)+10,lab,32,'#9A1B49' if s['d']<0 else '#0B6E6F','ma',bold=True)
        for m,l in enumerate(s['name'].split('\n')): f.text(cx,770+m*32,l,28,INK,'ma')
        xs.append(cx); cum=new
    # total
    t=D['total']; cx=x0+slot*6+slot/2; yb=zero+(-t['d'])*k
    f.rect(cx-bw/2,zero,cx+bw/2,yb,fill=INK,outline=INK,width=3)
    f.text(cx,yb+10,'−'+fmt(abs(t['d'])),32,INK,'ma',bold=True)
    for m,l in enumerate(t['name'].split('\n')): f.text(cx,770+m*32,l,28,INK,'ma',bold=True)
    # bracket over first three
    bx0=xs[0]-bw/2; bx1=xs[2]+bw/2
    f.line(bx0,248,bx1,248,MAG,4); f.line(bx0,248,bx0,272,MAG,4); f.line(bx1,248,bx1,272,MAG,4)
    f.text(bx0,226,D['bracket'],30,MAG,'ls',bold=True)
    # overseas tag
    f.text(xs[3],300+0.5*(613950+742648+74930+141198)*k-0.5*613950*k+ (613950*k)/2-(613950*k)/2,D['over_tag'],30,'#fff','mm',bold=True) if False else None
    yy=zero+(742648+74930+141198)*k+613950*k/2
    f.text(xs[3],yy,D['over_tag'],32,'#fff','mm',bold=True)
    notes(f,D['notes'][:2],70,880,28,1860,INK)
    f.text(70,1052,D['notes'][2],28,'#555','lm')
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    # left
    px0,px1=190,1200; top,bot=250,690; lo,hi=12000,13500
    f.text(70,130,D['head_l'],34,INK,'lm',bold=True)
    yv=lambda v: bot-(v-lo)/(hi-lo)*(bot-top)
    for v in (12000,12500,13000,13500):
        f.line(px0-10,yv(v),px1,yv(v),GR,2); f.text(px0-18,yv(v),fmt(v),28,'#555','rm')
    n=len(D['pts']); sp=(px1-px0-70)/(n-1); xx=lambda i: px0+35+i*sp
    # axis
    f.line(px0,bot,px1,bot,INK,3)
    # break mark
    f.text(70,bot+14,'縦軸は12,000店から',28,'#555','la')
    pts=[(i,v) for i,(m,v) in enumerate(D['pts']) if v is not None]
    act=[p for p in pts if p[0]<D['fc_idx']]
    for a,b in zip(act,act[1:]):
        if b[0]-a[0]==1 or True: f.line(xx(a[0]),yv(a[1]),xx(b[0]),yv(b[1]),TEAL,5)
    last=act[-1]; fc=pts[-1]
    f.dash(xx(last[0]),yv(last[1]),xx(fc[0]),yv(fc[1]),MAG,5,14,9)
    for j,(i,v) in enumerate(pts):
        isf=(i==D['fc_idx'])
        if isf: f.circle(xx(i),yv(v),13,fill=BG,outline=MAG,width=5)
        else: f.circle(xx(i),yv(v),9,fill=TEAL,outline=INK,width=2)
        up=(j%2==0)
        col=MAG if isf else INK
        if isf: f.text(xx(i),yv(v)+26,fmt(v),28,col,'ma',bold=True)
        elif up: f.text(xx(i),yv(v)-18,fmt(v),28,col,'ms',bold=True)
        else: f.text(xx(i),yv(v)+20,fmt(v),28,col,'ma',bold=True)
    for i,(m,v) in enumerate(D['pts']): f.text(xx(i),bot+44,m,28,INK,'ma')
    for (y,a,b) in D['years']:
        f.line(xx(a)-30,bot+86,xx(b)+30,bot+86,INK,2); f.text((xx(a)+xx(b))/2,bot+96,y,28,INK,'ma',bold=True)
    # callout
    cx0=px0+60; f.rect(cx0,170,cx0+560,252,outline=MAG,width=3)
    f.text(cx0+20,194,D['fc_callout'],30,MAG,'lm',bold=True); f.text(cx0+20,230,D['fc_sub'],28,MAG,'lm')
    f.line(cx0+560,211,xx(D['fc_idx'])-6,yv(pts[-1][1])-24,MAG,2)
    # right
    rx=1300; f.line(rx-30,120,rx-30,860,GR,3)
    f.text(rx,130,D['head_r'],34,INK,'lm',bold=True)
    zero=500; k=0.33; gw=150; col=0
    f.line(rx-10,zero,W-60,zero,INK,3)
    gx=rx+20
    for g in D['groups']:
        cx_start=gx; 
        f.line(gx,176,gx+2*gw-20,176,INK,2)
        f.para(gx,184,g['reg'],28,2*gw-10,INK,lh=1.2,bold=True)
        for it in g['items']:
            cx=gx+gw/2-10; bw=96
            hu=it['up']*k; hd=it['dn']*k
            for (y0,y1,colr) in ((zero-hu,zero,TEAL),(zero,zero+hd,MAG)):
                f.rect(cx-bw/2,y0,cx+bw/2,y1,fill=BG if it['fc'] else colr,outline=INK,width=3)
                if it['fc']: f.hatch(cx-bw/2+2,y0+2,cx+bw/2-2,y1-2,colr,step=14,width=3)
            f.text(cx,zero-hu-6,str(it['up']),30,INK,'ms',bold=True)
            f.text(cx,zero+hd+6,str(it['dn']),30,INK,'ma',bold=True)
            f.text(cx,zero+hd+46,it['net'],28,INK,'ma',bold=True)
            for m,l in enumerate(it['lab'].split('\n')): f.text(cx,zero+hd+90+m*32,l,28,'#444','ma')
            gx+=gw
        gx+=20
    # legend for right
    f.rect(1700,118,1724,142,fill=TEAL,outline=INK,width=2); f.text(1734,130,'出店',28,INK,'lm')
    f.rect(1820,118,1844,142,fill=MAG,outline=INK,width=2); f.text(1854,130,'閉店',28,INK,'lm')
    notes(f,D['notes'],70,905,28,1860,INK,lh=1.3)
    return f
