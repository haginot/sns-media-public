from hx import *
SL='15-sona-series-b'
BG='#EAF1F8'; GRID='#D3E1EE'; NAVY='#14355E'; ORG='#F28C28'; GB='#9AA7B5'
def frame(f,D):
    for x in range(0,W,50): f.line(x,0,x,H,GRID,1 if x%250 else 2)
    for y in range(0,H,50): f.line(0,y,W,y,GRID,1 if y%250 else 2)
    f.rect(26,26,W-26,H-26,outline=NAVY,width=4)
    for (x,y) in ((26,26),(W-26,26),(26,H-26),(W-26,H-26)):
        f.line(x-22,y,x+22,y,NAVY,3); f.line(x,y-22,x,y+22,NAVY,3)
    f.rect(60,44,W-60,170 if False else 160,fill=BG)
    return title(f,D['title'],76,52,44,NAVY,maxw=1850)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    x0=520; k=1000/45; y=215; rh=90
    f.line(x0,190,x0,y+rh*7,NAVY,3)
    for i,r in enumerate(D['rows']):
        yy=y+i*rh; hi=r.get('hi')
        f.text(x0-24,yy+30,r['name'],34,NAVY,'rm',bold=True)
        f.text(x0-24,yy+62,r['stage'],28,'#4A5E78','rm')
        w=r['v']*k
        f.rect(x0,yy+8,x0+w,yy+72,fill=ORG if hi else GB,outline=NAVY,width=3)
        f.text(x0+w+16,yy+42,r['txt'],36 if hi else 34,NAVY,'lm',bold=True)
    # callout
    cx0=1180; cy0=350
    f.rect(cx0,cy0,W-80,cy0+330,fill=BG,outline=ORG,width=5)
    f.text(cx0+30,cy0+55,D['total'],30,NAVY,'lm',bold=True)
    f.text(cx0+30,cy0+140,D['callout'][0],68,'#B25E0B','lm',bold=True)
    f.text(cx0+30,cy0+215,D['callout'][1]+'（筆者計算）',32,NAVY,'lm')
    f.text(cx0+30,cy0+275,D['callout2'],32,NAVY,'lm',bold=True)
    notes(f,D['notes'],70,880,28,1860,NAVY,lh=1.35)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    base=760; k=4.5; bw=160
    f.line(120,base,1330,base,NAVY,3)
    # legend
    f.rect(120,182,146,208,fill=NAVY); f.text(158,195,D['leg'][0],28,NAVY,'lm')
    lx=120+f.tw(D['leg'][0],28)+110
    f.dashrect(lx,182,lx+26,208,NAVY,3,6,4); f.text(lx+38,195,D['leg'][1],28,NAVY,'lm')
    xs=[(300,500),(1000,1200)]
    for p,(xr,xc) in zip(D['pts'],xs):
        hr=p['rv']*k; hc=p['cum']*k
        f.rect(xr-bw/2,base-hr,xr+bw/2,base,fill=NAVY if p is D['pts'][0] else ORG,outline=NAVY,width=3)
        f.text(xr,base-hr-12,p['rtxt'],34,NAVY,'ms',bold=True)
        # cum open box
        top=base-hc
        f.dash(xc-bw/2,top,xc-bw/2,base,NAVY,4,12,8); f.dash(xc+bw/2,top,xc+bw/2,base,NAVY,4,12,8)
        f.hatch(xc-bw/2+3,top+3,xc+bw/2-3,base-3,'#C5D5E6',step=18,width=2) if False else None
        f.dash(xc-bw/2,top,xc+bw/2,top,NAVY,4,12,8)
        f.arrow(xc,top-4,xc,top-58,NAVY,5,18)
        a,b=p['ctxt'].split(' ')
        f.text(xc,top-70,b,34,NAVY,'ms',bold=True); f.text(xc,top-112,a,30,NAVY,'ms',bold=False)
        f.text((xr+xc)/2,base+20,p['when'],34,NAVY,'ma',bold=True)
        f.text((xr+xc)/2,base+64,p['round']+'　'+p['src'],28,'#4A5E78','ma')
        f.text(xr,base-hr/2,p['round'],30,'#fff' if p is D['pts'][0] else NAVY,'mm',bold=True) if hr>80 else None
    # gap note
    f.rect(646,330,880,560,fill=BG,outline=GB,width=3)
    f.para(664,350,D['between'],28,200,NAVY,lh=1.4)
    # right panel
    rx=1400
    f.rect(rx,230,W-70,560,fill=BG,outline=ORG,width=5)
    yy=f.para(rx+28,252,D['ratio'],32,W-70-rx-56,'#B25E0B',lh=1.3,bold=True)
    f.para(rx+28,yy+14,D['gap'],28,W-70-rx-56,NAVY,lh=1.4)
    notes(f,D['notes'],70,900,28,1860,NAVY,lh=1.35)
    return f
