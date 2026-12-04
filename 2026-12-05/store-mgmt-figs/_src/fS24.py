from sk import *
import fS23
SL='S24-matsuya-fy2026'
T=dict(bg='#FBEBD9',panel='#FFFFFF',ink='#1E1A16',ttl='#1E1A16',acc='#E07A1F',edge='#E8C9A6',ew=2)
OR='#E07A1F'; SM='#2E2A26'; GRY='#B5A898'
def deco(f):
    for r in range(2):
        for c in range(4):
            x=1720+c*64; y=18+r*44; f.rect(x,y,x+54,y+36,fill=OR if (r+c)%3==0 else '#FFFFFF',outline=SM,width=2,r=4)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    fS23.T=T
    yb=fS23.ratio(f,D,[OR,SM,GRY],['既存店売上高','客数','客単価'],lo=90,hi=120)
    f.text(1920,155,'前年比（％）、棒は100％からの上下',28,T['ink'],'rt')
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1380,900,'売上高に対する比率（％）'); panel(f,T,1410,130,1960,900,'牛めし業態の出店・退店')
    f.rect(80,200,110,226,fill=GRY); f.text(120,213,'原価率',28,T['ink'],'lm'); f.rect(240,200,270,226,fill=SM); f.text(280,213,'販管費率',28,T['ink'],'lm'); f.rect(420,200,450,226,fill=OR); f.text(460,213,'営業利益率',28,T['ink'],'lm')
    z=760; H=480
    for i,(n,a,b,m) in enumerate(D['p']):
        cx=230+i*300; ha=H*a/100; hb=H*b/100
        f.rect(cx-90,z-ha,cx+90,z,fill=GRY); f.rect(cx-90,z-ha-hb,cx+90,z-ha,fill=SM); f.rect(cx-90,z-H,cx+90,z-ha-hb,fill=OR)
        f.text(cx,z-ha/2,f'{a}％',28,T['ink'],'mm',bold=True); f.text(cx,z-ha-hb/2,f'{b}％',28,'#fff','mm',bold=True)
        f.text(cx,z-H-10,m,30,OR,'mb',bold=True)
        for j,l in enumerate(f.wrap(n,28,280)): f.text(cx,z+14+j*36,l,28,T['ink'],'mt',bold=True)
    zz=520; s2=2.4
    f.line(1440,zz,1930,zz,T['ink'],3)
    for i,(n,o,c,lo,lc,t) in enumerate(D['st']):
        cx=1560+i*250
        f.rect(cx-70,zz-o*s2,cx-5,zz,fill=OR); f.rect(cx+5,zz,cx+70,zz+c*s2,fill=SM)
        f.text(cx-38,zz-o*s2-6,f'{lo}{o}',28,OR,'mb',bold=True); f.text(cx+38,zz+c*s2+6,f'{lc}{c}',28,SM,'mt',bold=True)
        for j,l in enumerate(f.wrap(n,28,230)): f.text(cx,zz+120+j*36,l,28,T['ink'],'mt',bold=True)
        f.text(cx,zz+200,t,30,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
