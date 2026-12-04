from sk import *
SL='S18-aeon-midplan'
T=dict(bg='#DCE6EC',panel='#FFFFFF',ink='#1B2E3C',ttl='#1B2E3C',acc='#2C6E9B')
B='#2C6E9B'; G='#4E8C6A'; LB='#A9C6DA'; RD='#B5473A'
def deco(f):
    for x in range(0,2000,50): f.circle(x+25,1095,18,fill='#B7C7D2'); f.circle(x+25,1095,6,fill='#8FA3B2')
    f.rect(0,1070,2000,1074,fill='#8FA3B2')
def fig1(D):
    f=new(SL,D,T,deco)
    for i,(h,big,subs) in enumerate(D['cards']):
        x0=40+i*645; x1=x0+615
        panel(f,T,x0,130,x1,900); f.rect(x0,130,x1,210,fill=B if i<2 else G,r=14); f.rect(x0,180,x1,210,fill=B if i<2 else G)
        f.text(x0+30,170,h,34,'#fff','lm',bold=True)
        ls=f.wrap(big,44,560)
        for j,l in enumerate(ls): f.text(x0+30,280+j*58,l,44,B if i<2 else G,'lt',bold=True)
        y=300+len(ls)*58+30
        for s in subs:
            for j,l in enumerate(f.wrap(s,30,555)): f.text(x0+30,y,('・' if j==0 else '　')+l,30,T['ink'],'lt'); y+=44
            y+=16
        f.text(x0+30,860,'2030年度の目標',28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1010,900,'2025年度実績→2030年度目標'); panel(f,T,1040,130,1960,900,'中間期のセグメント別営業利益')
    f.rect(80,200,110,226,fill=LB); f.text(120,213,'2025年度実績',28,T['ink'],'lm'); f.rect(330,200,360,226,fill=B); f.text(370,213,'2030年度目標',28,T['ink'],'lm')
    for i,(n,a,b,va,vb) in enumerate(D['tg']):
        cx=290+i*450; z=720; H=380
        for k,(v,t,c) in enumerate(((va,a,LB),(vb,b,B))):
            x=cx-150+k*160; h=H*v/max(va,vb)
            f.rect(x,z-h,x+140,z,fill=c); f.text(x+70,z-h-10,t,28,T['ink'],'mb',bold=True)
        f.text(cx,z+16,n,30,T['ink'],'mt',bold=True)
    f.line(80,720,970,720,T['ink'],3)
    f.text(525,820,D['margin'],28,T['ink'],'mm',bold=True)
    zx=1420; sc=0.62
    f.line(zx,220,zx,720,T['ink'],3)
    for i,(n,v,t) in enumerate(D['seg']):
        y=250+i*115
        f.text(1080,y+40,n,28,T['ink'],'lm',bold=True)
        w=max(abs(v)*sc,6)
        if v<0: f.rect(zx-w,y+15,zx,y+65,fill=RD); f.text(zx+12,y+40,t,30,RD,'lm',bold=True)
        else: f.rect(zx,y+15,zx+w,y+65,fill=G); f.text(zx+w+12,y+40,t,30,T['ink'],'lm',bold=True)
    for j,l in enumerate(f.wrap(D['mid'],28,860)): f.text(1080,780+j*38,l,28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
