from hx import *
SL='25-seven-q1'
BG='#101A33'; PNK='#FF4FA3'; CYN='#35E0F0'; YEL='#FFE45C'; TXT='#F2F6FF'; DIM='#8C9BC7'; PAN='#17254A'
def sign_(f,x0,y0,x1,y1,col):
    f.rect(x0,y0,x1,y1,fill=PAN,outline=col,width=4,r=22)
    f.rect(x0+10,y0+10,x1-10,y1-10,outline=col,width=1,r=14)
def frame(f,D):
    title(f,D['title'],70,40,46,TXT,maxw=1860)
    for (x,y) in ((1880,70),(1930,70)): f.circle(x,y,9,fill=PNK if x==1880 else CYN)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    sign_(f,50,130,1340,925,CYN)
    f.para(80,148,D['unit'],28,1230,DIM,lh=1.25)
    xs=[250+i*165 for i in range(6)]; xf=xs[-1]+165
    ytop,ybot=270,490; lo,hi=12000,13000
    def Y(v): return ybot-(v-lo)/(hi-lo)*(ybot-ytop)
    f.line(190,ybot,1320,ybot,DIM,2)
    for v in (12000,12500,13000):
        f.line(190,Y(v),1320,Y(v),'#2C3C6E',2); f.text(180,Y(v),f'{v:,}',28,DIM,'rm') if v!=12000 else None
    # axis break mark
    f.text(180,ybot,'12,000',28,DIM,'rm')
    f.line(190,ybot-24,215,ybot-34,YEL,3); f.line(190,ybot-36,215,ybot-46,YEL,3)
    pts=[(x,Y(v)) for x,v in zip(xs,D['stores'])]
    for a,b in zip(pts,pts[1:]): f.line(a[0],a[1],b[0],b[1],CYN,5)
    f.dash(pts[-1][0],pts[-1][1],xf,Y(D['forecast_end']),YEL,4,12,9)
    for (x,y),v in zip(pts,D['stores']):
        f.circle(x,y,11,fill=YEL,outline=BG,width=3); f.text(x,y-22,f'{v:,}',32,TXT,'mb',bold=True)
    f.circle(xf,Y(D['forecast_end']),11,fill=BG,outline=YEL,width=4)
    f.text(xf,Y(D['forecast_end'])-22,f"{D['forecast_end']:,}",32,YEL,'mb',bold=True)
    f.text(xf,Y(D['forecast_end'])+22,'2026年12月末\n通期予想'.split('\n')[0],28,YEL,'mt'); f.text(xf,Y(D['forecast_end'])+54,'通期予想',28,YEL,'mt')
    # bars
    z=650; k=1.0; bw=100
    f.text(80,z-100,'出店（上）・閉店（下）　単位：店',28,DIM,'lm')
    f.line(190,z,1320,z,DIM,2)
    for x,q,o,c in zip(xs,D['q'],D['opens'],D['closes']):
        f.rect(x-bw/2,z-o*k,x+bw/2,z,fill=CYN); f.rect(x-bw/2,z,x+bw/2,z+c*k,fill=PNK)
        f.text(x,z-o*k-6,str(o),30,CYN,'mb',bold=True); f.text(x,z+c*k+6,str(c),30,PNK,'mt',bold=True)
        a,b=q.split('\n'); f.text(x,848,a,28,TXT,'mt'); f.text(x,880,b,28,TXT,'mt')
    # progress panel
    sign_(f,1370,130,1950,925,PNK)
    f.para(1400,152,D['prog_title'],32,520,TXT,lh=1.3,bold=True)
    y=300
    for g in D['prog']:
        f.text(1400,y,g['head'],30,YEL,'lm',bold=True); y+=44
        for lab,a,b,pct in g['rows']:
            f.text(1400,y+18,lab,28,TXT,'lm')
            f.rect(1560,y,1900,y+36,outline=DIM,width=2)
            f.rect(1560,y,1560+340*a/b,y+36,fill=PNK if '閉店' in g['head'] else CYN)
            f.text(1560,y+68,f'{a}÷{b}＝{pct}',28,TXT,'lm',bold=True)
            y+=110
        y+=22
    notes(f,D['notes'],70,950,28,1860,TXT,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    z=560; k=33; bw=150
    for i,p in enumerate(D['panels']):
        x0=60+i*950; x1=x0+890
        sign_(f,x0,130,x1,880,CYN if i==0 else PNK)
        f.text(x0+30,168,p['name'],36,TXT,'lm',bold=True); f.text(x0+30,212,p['sub'],28,DIM,'lm')
        f.line(x0+40,z,x1-40,z,DIM,2)
        cx1=x0+190; cx2=x0+430; cm=(cx1+cx2)/2
        c,pr,t=p['cust'],p['price'],p['total']
        f.rect(cx1-bw/2,z,cx1+bw/2,z-c*k,fill=PNK)   # c negative -> goes down
        f.rect(cx2-bw/2,z-pr*k,cx2+bw/2,z,fill=CYN)
        f.text(cx1,z-c*k+10,'客数',30,TXT,'mt',bold=True) ; f.text(cx1,z-c*k+50,sign(c)+'%',34,PNK,'mt',bold=True)
        f.text(cx2,z-pr*k-52,'客単価',30,TXT,'mb',bold=True); f.text(cx2,z-pr*k-8,sign(pr)+'%',34,CYN,'mb',bold=True)
        ty=z-t*k
        f.dash(x0+60,ty,x1-60,ty,YEL,3,12,8)
        f.circle(cm,ty,16,fill=YEL,outline=BG,width=3)
        f.rect(x1-310,ty-76,x1-20,ty-6,fill=YEL,r=10)
        f.text(x1-165,ty-54,'既存店売上',28,BG,'mm',bold=True); f.text(x1-165,ty-26,sign(t)+'%（資料値）',28,BG,'mm',bold=True)
        f.para(x0+30,800,p['after'],28,830,DIM,lh=1.3)
    notes(f,D['notes'],70,910,28,1860,TXT,lh=1.3)
    return f
