from sk import *
SL='S20-walmart-q1-fy27'
T=dict(bg='#1D4F91',panel='#FFFFFF',ink='#13294B',ttl='#FFFFFF',acc='#F2B705')
B='#1D4F91'; LB='#A8C0E0'; Y='#F2B705'
def deco(f):
    f.rect(0,1060,2000,1125,fill='#163E73')
    for x in range(40,2000,220): f.rect(x,1072,x+150,1112,fill=Y,r=4); f.rect(x+12,1084,x+90,1092,fill='#13294B')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1200,880,'既存店 +4.1％の内訳（前年同期 +4.5％）'); panel(f,T,1230,130,1960,880,'eコマースの寄与')
    f.rect(80,200,110,226,fill=B); f.text(120,213,'2027年度第1四半期',28,T['ink'],'lm'); f.rect(420,200,450,226,fill=LB); f.text(460,213,'前年同期',28,T['ink'],'lm')
    z=700; s=110
    f.line(80,z,1160,z,T['ink'],3)
    for i,(n,a,b) in enumerate(D['b']):
        cx=340+i*480
        for k,(v,c) in enumerate(((a,B),(b,LB))):
            x=cx-130+k*140; f.rect(x,z-v*s,x+120,z,fill=c); f.text(x+60,z-v*s-10,f'+{v}',32,T['ink'],'mb',bold=True)
        f.text(cx,z+16,n,30,T['ink'],'mt',bold=True)
    chip(f,80,800,D['calc'],28,B)
    z2=700; s2=0.8
    for i,(n,v) in enumerate(D['ec']):
        cx=1450+i*280; f.rect(cx-90,z2-v*s2,cx+90,z2,fill=Y if i==0 else '#F7DD8A')
        f.text(cx,z2-v*s2-10,f'約{v}bps',32,T['ink'],'mb',bold=True); f.text(cx,z2+16,n,30,T['ink'],'mt',bold=True)
    f.line(1270,z2,1920,z2,T['ink'],3)
    f.rect(40,895,1960,950,fill='#E8EEF7',r=8); f.text(70,922,D['sams'],28,T['ink'],'lm',bold=True)
    notes(f,D['notes'],60,970,28,1880,T['ttl'],lh=1.3)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    lg=[('既存店',B),('前年同期の既存店',LB),('取引件数',Y),('平均客単価','#7FA36B')]; x=80
    for n,c in lg: f.rect(x,170,x+30,196,fill=c); f.text(x+40,183,n,28,T['ink'],'lm'); x+=f.tw(n,28)+100
    z=720; s=95
    f.line(80,z,1920,z,T['ink'],3)
    for i,(n,c,t,a,ec,py) in enumerate(D['q']):
        cx=360+i*620
        for k,(v,col) in enumerate(((c,B),(py,LB),(t,Y),(a,'#7FA36B'))):
            x=cx-220+k*112; f.rect(x,z-v*s,x+96,z,fill=col); f.text(x+48,z-v*s-8,f'{v}',30,T['ink'],'mb',bold=True)
        f.text(cx,z+16,n,32,T['ink'],'mt',bold=True); f.text(cx,z+60,'eコマース寄与 '+ec,28,T['ink'],'mt')
    foot(f,T,D['notes'],y=905)
    return f
