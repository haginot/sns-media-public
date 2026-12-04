from hx import *
SL='S06-trial-cix-ai-order'
BG='#121A2E'; KRAFT='#D8B88A'; KD='#A9835A'; INK='#1D1A16'; ORG='#F08A24'; BLUE='#3D6FB6'; WHITE='#F7F1E6'
def boxes(f):
    for x,y,w,h in ((1720,990,120,80),(1850,990,110,80),(1780,920,120,70)):
        f.rect(x,y,x+w,y+h,fill=KRAFT,outline=KD,width=3); f.line(x+w/2-12,y,x+w/2-12,y+h,KD,3)
    f.rect(0,1070,2000,1125,fill='#0B1120')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); boxes(f)
    title(f,D['title'],60,36,42,WHITE,maxw=1860)
    f.rect(60,108,90,132,fill=BLUE); f.text(100,120,'実証・実証のコメント',28,WHITE,'lm')
    f.rect(420,108,450,132,fill=ORG); f.text(460,120,'見込み',28,WHITE,'lm')
    xs=[(50,700),(730,1320),(1350,1950)]
    for (x0,x1),(h,sub,rows,k) in zip(xs,D['boxes']):
        c=BLUE if k=='real' else ORG
        f.rect(x0,150,x1,760,fill=WHITE,r=12); f.rect(x0,150,x1,250,fill=c,r=12); f.rect(x0,220,x1,250,fill=c)
        f.text((x0+x1)/2,185,h,36,'#fff','mm',bold=True); f.text((x0+x1)/2,228,sub,28,'#fff','mm')
        y=280
        for a,b in rows:
            if not b: f.text(x0+30,y+20,a,28,INK,'lm',bold=True); y+=60; continue
            big=len(rows)<=2
            f.text(x0+30,y+20,a,30 if big else 28,INK,'lm',bold=not big)
            if big: f.text(x1-30,y+90,b,52 if len(b)<8 else 40,c,'rm',bold=True); y+=190
            else: f.text(x1-30,y+20,b,34,c,'rm',bold=True); f.line(x0+30,y+48,x1-30,y+48,'#E2D8C6',2); y+=72
    f.rect(50,785,1950,900,fill=KRAFT,r=12)
    f.text(80,815,'「180人時/月」の2通りの読み（筆者計算）',28,INK,'lm',bold=True)
    f.text(80,862,D['reads'][0],28,INK,'lm'); f.text(1000,862,D['reads'][1],28,INK,'lm')
    notes(f,D['notes'],60,920,28,1640,WHITE,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); boxes(f)
    title(f,D['title'],60,36,42,WHITE,maxw=1860)
    f.rect(50,120,1950,880,fill=WHITE,r=12)
    st=D['steps']; xs=[260,700,1100,1560]; base=640; sc=1.55
    f.line(120,base,1880,base,INK,3)
    prev=None
    for x,(d,t,n) in zip(xs,st):
        if n:
            h=max(n*sc,14)
            f.rect(x-110,base-h,x+110,base,fill=KRAFT,outline=KD,width=3)
            f.text(x,base-h-12,f'{n}店',44,BLUE,'mb',bold=True)
        else:
            f.dash(x,base-260,x,base,ORG,4,12,8); f.text(x,base-275,t,30,ORG,'mb',bold=True)
        f.text(x,base+16,d,32,INK,'mt',bold=True)
        if n:
            for j,l in enumerate(f.wrap(t,28,500)): f.text(x,base+60+j*38,l,28,INK,'mt')
    chip(f,100,160,D['calc'],30,BLUE)
    notes(f,D['notes'],60,900,28,1640,WHITE,lh=1.3)
    return f
