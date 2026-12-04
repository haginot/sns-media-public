from hx import *
SL='29-walmart-q2'
BG='#DCE6F2'; NAVY='#0B2A5B'; YEL='#FFD23F'; WHT='#FFFFFF'; TEAL='#1D8F8A'; GREY='#8FA3BF'; RED='#D6402F'
def rail(f):
    f.rect(0,0,2000,22,fill='#B7C6DB'); f.rect(0,1103,2000,1125,fill='#B7C6DB')
    for x in range(20,2000,100): f.rect(x,6,x+50,10,fill='#9AAECB'); f.rect(x,1112,x+50,1116,fill='#9AAECB')
def card(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=WHT,r=12); f.rect(x0,y0,x1,y0+22,fill=YEL,r=12); f.rect(x0,y0+12,x1,y0+22,fill=YEL)
    f.circle(x0+24,y0+60,8,fill=BG)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); rail(f)
    title(f,D['title'],60,40,44,NAVY,maxw=1880)
    card(f,50,150,880,810); card(f,920,150,1950,810)
    f.text(100,206,D['left_head'],32,NAVY,'lm',bold=True); f.text(970,206,D['right_head'],32,NAVY,'lm',bold=True)
    base=672; k=95; bw=160
    f.line(80,base,850,base,NAVY,3)
    xs=[190,400,650]
    # waterfall
    a=D['wf']
    f.rect(xs[0]-bw/2,base-a[0]['v']*k,xs[0]+bw/2,base,fill=NAVY); f.text(xs[0],base-a[0]['v']*k-10,a[0]['t'],36,NAVY,'mb',bold=True)
    y0=base-a[0]['v']*k; y1=base-(a[0]['v']+a[1]['v'])*k
    f.rect(xs[1]-bw/2,y1,xs[1]+bw/2,y0,fill=TEAL); f.text(xs[1],y1-10,a[1]['t'],36,TEAL,'mb',bold=True)
    f.dash(xs[0]+bw/2,y0,xs[1]-bw/2,y0,NAVY,2,8,6); f.dash(xs[1]+bw/2,y1,xs[2]-bw/2,y1,NAVY,2,8,6)
    f.rect(xs[2]-bw/2,base-a[2]['v']*k,xs[2]+bw/2,base,fill=YEL,outline=NAVY,width=3); f.text(xs[2],base-a[2]['v']*k-10,a[2]['t'],40,NAVY,'mb',bold=True)
    for x,s in zip(xs,a):
        for i,l in enumerate(s['n'].split('\n')): f.text(x,base+14+i*34,l,28,NAVY,'mt',bold=True)
    # right
    x0=1000; bw=170; xs=[1110,1440,1770]
    f.line(970,base,1920,base,NAVY,3)
    for x,r,c in zip(xs,D['ref'],(YEL,GREY,TEAL)):
        h=r['v']*k
        f.rect(x-bw/2,base-h,x+bw/2,base,fill=c,outline=NAVY,width=3)
        top=base-h
        if r['add']:
            ha=r['add']*k
            f.rect(x-bw/2,top-ha,x+bw/2,top,fill=BG,outline=RED,width=3); f.dashrect(x-bw/2,top-ha,x+bw/2,top,RED,3,10,7)
            f.text(x+bw/2+10,top-ha/2,D['add_lab'],28,RED,'lm',bold=True)
            top-=ha
        f.text(x,top-10,r['t'],38,NAVY,'mb',bold=True)
        yy=base+14
        for l in r['n'].split('\n'): f.text(x,yy,l,28,NAVY,'mt',bold=True); yy+=34
        for l in r['sub'].split('\n'): f.text(x,yy,l,28,'#44546F','mt'); yy+=34
    notes(f,D['notes'],60,835,28,1880,NAVY,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); rail(f)
    title(f,D['title'],60,40,44,NAVY,maxw=1880)
    card(f,50,170,1950,820)
    base=770; k=29; bx=400; bw=320
    f.line(150,base,1000,base,NAVY,3)
    lo=D['low']*k; up=D['up']*k
    # guidance band
    b0=base-D['band'][1]*k; b1=base-D['band'][0]*k
    f.rect(150,b0,1000,b1,fill='#CFE9E6'); f.dashrect(150,b0,1000,b1,TEAL,3,12,8)
    f.rect(bx,base-lo,bx+bw,base,fill=NAVY); 
    f.rect(bx,base-lo-up,bx+bw,base-lo,fill=YEL,outline=NAVY,width=3)
    f.text(bx+bw/2,base-lo/2-26,'還付を除く',30,'#fff','mm',bold=True); f.text(bx+bw/2,base-lo/2+8,'約9.9%',36,'#fff','mm',bold=True); f.text(bx+bw/2,base-lo/2+46,'（筆者計算）',28,'#fff','mm')
    f.text(bx+bw/2,base-lo-up/2-14,'関税還付の',28,NAVY,'mm',bold=True); f.text(bx+bw/2,base-lo-up/2+18,'純増益 7.5ポイント',28,NAVY,'mm',bold=True)
    f.text(bx+bw/2,base-lo-up-12,D['tot_t'],44,NAVY,'mb',bold=True)
    f.text(bx+bw+24,base-lo-up/2,'750bp',34,NAVY,'lm',bold=True)
    f.text(bx-20,(b0+b1)/2,'',28,TEAL,'rm')
    f.text(1000-8,b1+10,D['band_t'],28,TEAL,'rt',bold=True) if False else f.text(990,b0-12,D['band_t'],28,TEAL,'rb',bold=True)
    f.text(bx+bw/2,base+14,'調整後営業利益の伸び（為替一定）',28,NAVY,'mt',bold=True)
    # right text
    y=230
    for i,c in enumerate(D['cap']):
        y=f.para(1090,y,c,32,820,NAVY,lh=1.35,bold=(i==0))+30
    notes(f,D['notes'],60,850,28,1880,NAVY,lh=1.28)
    return f
