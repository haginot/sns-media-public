from sk import *
SL='S30-tjx-q2-fy27'
T=dict(bg='#EFE8E2',panel='#FFFFFF',ink='#2C1E22',ttl='#2C1E22',acc='#7A3A4A',edge='#D8CEC8',ew=2)
PL='#7A3A4A'; GY='#8A7A78'; LP='#C4A0A8'
def deco(f):
    # hangtags
    for x,lab in ((1680,''),(1840,'')):
        f.line(x+50,8,x+50,28,GY,3)
        f.rect(x,28,x+100,88,fill='#FFFFFF',outline=PL,width=3,r=6)
        f.circle(x+50,44,6,outline=PL,width=3)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,500,D['heads'][0]); panel(f,T,40,520,1960,870,D['heads'][1])
    f.rect(700,145,730,171,fill=PL); f.text(740,158,D['leg'][0],28,T['ink'],'lm')
    f.rect(980,145,1010,171,fill=GY); f.text(1020,158,D['leg'][1],28,T['ink'],'lm')
    def row(f,data,y0,y1):
        z=y1-70; s=22; hi=10
        f.line(80,z,1920,z,T['ink'],3)
        n=len(data); step=1840/n
        for i,(name,a,b) in enumerate(data):
            cx=80+step*(i+.5)
            f.rect(cx-70,z-a*s,cx-8,z,fill=PL)
            f.rect(cx+8,z-b*s,cx+70,z,fill=GY)
            f.text(cx-39,z-a*s-8,sign(a,0)+'％',28,T['ink'],'mb',bold=True)
            f.text(cx+39,z-b*s-8,sign(b,0)+'％',28,T['ink'],'mb',bold=True)
            f.text(cx,z+14,name,28,T['ink'],'mt',bold=True)
    row(f,D['q2'],125,500); row(f,D['q3'],520,870)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1500,860); panel(f,T,1530,125,1960,860)
    f.rect(80,150,110,176,fill=PL); f.text(120,163,'第2四半期',28,T['ink'],'lm')
    f.rect(340,150,370,176,fill=LP); f.text(380,163,'第3四半期',28,T['ink'],'lm')
    ymax=16; x0,w=500,400
    n=len(D['banners']); gap=54; y=195
    for i,name in enumerate(D['banners']):
        yy=y+i*gap
        f.text(x0-16,yy+20,name,28,T['ink'],'rm',bold=True)
        a,b=D['q2'][i],D['q3'][i]
        if a: f.rect(x0,yy,x0+w*a/ymax,yy+18,fill=PL)
        xa=x0+(w*a/ymax if a else 0)+8
        if b: f.rect(x0,yy+24,x0+w*b/ymax,yy+42,fill=LP)
        xb=x0+(w*b/ymax if b else 0)+8
        # if labels would overlap horizontally, push the right one further
        if abs(xa-xb)<70 and a and b:
            if b>=a: xb=xa+70
            else: xa=xb+70
        f.text(xa,yy+9,sign(a,0),28,T['ink'],'lm',bold=True)
        f.text(xb,yy+33,sign(b,0),28,T['ink'],'lm',bold=True)
    f.text(1745,200,'合計（筆者計算）',28,T['ink'],'mm')
    yy=280
    for name,t,rng in D['tot']:
        f.text(1745,yy,name,28,T['ink'],'mm')
        f.text(1745,yy+44,t+'店',40,PL,'mm',bold=True)
        f.text(1745,yy+90,rng,28,T['ink'],'mm')
        yy+=180
    for j,l in enumerate(f.wrap(D['goal'],28,390)):
        f.text(1745,yy+j*36,l,28,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
