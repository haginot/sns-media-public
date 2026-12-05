from sk import *
SL='S27-fastretailing-q3'
T=dict(bg='#D2D0CC',panel='#FFFFFF',ink='#2A2A28',ttl='#2A2A28',acc='#6A5A52',edge='#B8B6B2',ew=2)
R='#8C4A42'; GY='#5A6068'; BE='#B8A894'
def deco(f):
    # hanger rail
    f.rect(0,18,2000,28,fill='#6A6E72')
    for x in range(80,1960,90):
        f.line(x,28,x,48,'#6A6E72',4)
        f.line(x-22,48,x+22,48,'#6A6E72',4)
    f.rect(0,1098,2000,1125,fill='#6A6E72')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,145,1960,860)
    cols=[R,GY,BE]
    x=80
    for n,c in zip(D['names'],cols):
        f.rect(x,165,x+30,191,fill=c); f.text(x+40,178,n,28,T['ink'],'lm'); x+=150
    f.text(560,178,D['q3'],28,T['ink'],'lm',bold=True)
    f.text(1000,178,D['scope'],28,T['ink'],'lm')
    f.text(1920,178,'棒は100％からの上下',28,T['ink'],'rt')
    lo,hi=80,128
    z0,z1=250,690
    Y=lambda v: z1-(v-lo)/(hi-lo)*(z1-z0)
    f.line(90,Y(100),1880,Y(100),T['ink'],3)
    for v in (85,90,100,110,120):
        if v!=100: f.dash(90,Y(v),1880,Y(v),'#D8D6D2',2,8,6)
        f.text(80,Y(v),str(v),28,T['ink'],'rm')
    g=D['g']; n=len(g); step=1760/n
    f.rect(90,z0-20,90+step*3-10,z1+6,fill='#F3EEE8')
    f.text(90+step*1.5,z0-24,'第3四半期',28,T['ink'],'mb',bold=True)
    f.dash(90+step*6,z0-10,90+step*6,z1+40,'#8A8680',3,8,6)
    for i,row in enumerate(g):
        cx=90+step*(i+.5)
        vals=row[1:]
        for k,v in enumerate(vals):
            x=cx-78+k*56
            f.rect(x,min(Y(v),Y(100)),x+50,max(Y(v),Y(100)),fill=cols[k])
            above=v>=100
            # stagger labels when values are close
            dy=0
            if above:
                earlier=[u for j,u in enumerate(vals) if j<k and u>=100 and abs(u-v)<3]
                dy=-36*len(earlier)
            else:
                earlier=[u for j,u in enumerate(vals) if j<k and u<100 and abs(u-v)<3]
                dy=32*len(earlier)
            f.text(x+25, (Y(v)-6 if above else Y(v)+6)+dy, f'{v}', 28, T['ink'], 'mb' if above else 'mt', bold=True)
        f.text(cx,Y(lo)+16,row[0],28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f

def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1540,860); panel(f,T,1570,130,1960,860,'年間合計（筆者計算）')
    f.rect(80,165,110,191,fill=GY); f.text(120,178,'出店',28,T['ink'],'lm')
    f.rect(250,165,280,191,fill=R); f.text(290,178,'退店',28,T['ink'],'lm')
    z=500; s=24
    f.line(80,z,1500,z,T['ink'],3)
    m=D['m']; n=len(m); step=1420/n
    for i,(lab,o,c) in enumerate(m):
        cx=80+step*(i+.5)
        if o:
            f.rect(cx-22,z-o*s,cx+22,z,fill=GY); f.text(cx,z-o*s-8,str(o),28,T['ink'],'mb',bold=True)
        else:
            f.text(cx,z-12,'0',28,T['ink'],'mb')
        if c:
            f.rect(cx-22,z,cx+22,z+c*s,fill=R)
            ly=z+c*s+8
            if ly>z+200: ly=z+c*s-8; f.text(cx+30,z+c*s,str(c),28,T['ink'],'lm',bold=True)
            else: f.text(cx,ly,str(c),28,T['ink'],'mt',bold=True)
        else:
            f.text(cx,z+12,'0',28,T['ink'],'mt')
        f.text(cx,z+250,lab,28,T['ink'],'mt',bold=True)
    f.text(1765,340,'出店',28,T['ink'],'mm')
    f.text(1765,400,str(D['tot'][0])+'店',44,GY,'mm',bold=True)
    f.text(1765,490,'退店',28,T['ink'],'mm')
    f.text(1765,550,str(D['tot'][1])+'店',44,R,'mm',bold=True)
    f.text(1765,660,'差し引き',28,T['ink'],'mm')
    f.text(1765,720,'12店の減',34,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
