from sk import *
SL='S15-fastretailing-h1-2026'
T=dict(bg='#ECECEA',panel='#FFFFFF',ink='#222222',ttl='#222222',acc='#B0262B',r=4)
R='#B0262B'; GY='#8C8C8C'; LG='#D8D8D6'
def deco(f):
    for x in range(0,2000,100): f.line(x,0,x,1125,'#E2E2DF',2)
    for y in range(0,1125,100): f.line(0,y,2000,y,'#E2E2DF',2)
def line(f,xs,ns,lo,hi,yt,yb,col,labs=True,step=False):
    Y=lambda v: yb-(v-lo)/(hi-lo)*(yb-yt)
    for i in range(len(xs)-1):
        if step: f.line(xs[i],Y(ns[i]),xs[i+1],Y(ns[i]),col,5); f.line(xs[i+1],Y(ns[i]),xs[i+1],Y(ns[i+1]),col,5)
        else: f.line(xs[i],Y(ns[i]),xs[i+1],Y(ns[i+1]),col,5)
    for x,v in zip(xs,ns): f.circle(x,Y(v),9,fill=col); labs and f.text(x,Y(v)-16,str(v),28,T['ink'],'mb',bold=True)
    return Y
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1080,800,'月末の直営店数（国内ユニクロ、上期）'); panel(f,T,1110,130,1960,800,'1店あたり売上高（Eコマース除く）')
    xs=[140+i*172 for i in range(6)]
    Y=line(f,xs,D['n'],765,790,260,620,R)
    for x,m in zip(xs,D['m']): f.text(x,650,m,28,T['ink'],'mt',bold=True)
    f.text(80,720,D['oc'],30,T['ink'],'lt',bold=True)
    z=640; H=360
    for i,(n,v,t,s) in enumerate(D['per']):
        cx=1330+i*400; h=H*v/621959
        f.rect(cx-110,z-h,cx+110,z,fill=GY if i==0 else R)
        f.text(cx,z-h-10,t,32,T['ink'],'mb',bold=True); f.text(cx,z+12,n,28,T['ink'],'mt',bold=True); f.text(cx,z+50,s,28,T['ink'],'mt')
    chip(f,1530,420,'+8.4％（筆者計算）',30,R,anchor='m')
    f.rect(40,820,1960,920,fill='#FFFFFF',r=4,outline=R,width=3)
    f.text(70,850,'範囲A：'+D['scopeA'],28,T['ink'],'lm',bold=True); f.text(70,893,'範囲B：'+D['scopeB'],28,T['ink'],'lm')
    foot(f,T,D['notes'],y=945)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,720,'月末の直営店数（2025年8月末〜2026年8月末）')
    xs=[130+i*145 for i in range(13)]
    Y=line(f,xs,D['n'],765,790,250,560,R,step=True)
    for x,m in zip(xs,D['m']): f.text(x,590,m,28,T['ink'],'mt',bold=True)
    f.text(xs[0],630,'2025年',28,T['ink'],'lt'); f.text(xs[5],630,'2026年',28,T['ink'],'lt')
    f.dash(xs[6]+72,220,xs[6]+72,580,GY,3,10,8)
    f.text(xs[3],680,D['half'][0],28,T['ink'],'mm',bold=True); f.text(xs[9]+72,680,D['half'][1],28,T['ink'],'mm',bold=True)
    panel(f,T,40,740,1960,950)
    f.text(80,775,D['half'][2],30,T['ink'],'lm',bold=True)
    f.text(80,835,D['compT']+'（店舗数とは別の範囲）',28,R,'lm',bold=True)
    for i,(n,v) in enumerate(D['comp']):
        x=80+i*620; f.text(x,895,n,28,T['ink'],'lm'); f.text(x+430,895,f'+{v}％',36,R,'rm',bold=True)
    foot(f,T,D['notes'],y=968)
    return f
