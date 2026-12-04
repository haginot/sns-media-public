from sk import *
SL='S14-starbucks-fy26-q2'
T=dict(bg='#FBFAF5',panel='#FFFFFF',ink='#1E3B2F',ttl='#1E3B2F',acc='#1E6B4A',edge='#BFD5C8',ew=3)
G='#1E6B4A'; LG='#8DBFA3'; BEIGE='#E8DCC4'
def deco(f):
    for x in range(0,2000,24): f.circle(x+12,12,6,fill=BEIGE); f.circle(x+12,1113,6,fill=BEIGE)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,890)
    f.rect(80,170,110,196,fill=G); f.text(120,183,'客数',28,T['ink'],'lm'); f.rect(250,170,280,196,fill=LG); f.text(290,183,'客単価',28,T['ink'],'lm')
    f.text(1920,183,'前年同期比（％）',28,T['ink'],'rm')
    z=560; s=48; groups=D['g']+[D['cmp']]
    f.line(80,z,1920,z,T['ink'],3)
    for i,(n,c,a,b) in enumerate(groups):
        cx=220+i*310; cmp=i==5
        if cmp: f.dash(cx-155,230,cx-155,820,'#BFD5C8',3,10,8)
        for k,(v,col) in enumerate(((a,G),(b,LG))):
            x=cx-100+k*105
            f.rect(x,min(z,z-v*s),x+90,max(z,z-v*s),fill=col if not cmp else (BEIGE if k else '#B9A882'))
            f.text(x+45,z-v*s-8 if v>=0 else z-v*s+8,('+' if v>0 else ('△' if v<0 else ''))+f'{abs(v)}',28,T['ink'],'mb' if v>=0 else 'mt',bold=True)
        chip(f,cx,240,f'既存店 +{c}',30,G if not cmp else '#8A7A55',anchor='m')
        f.text(cx,720,n,30,T['ink'],'mm',bold=True)
    chip(f,80,800,D['calc'],28,G)
    foot(f,T,D['notes'],y=910)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,890)
    f.rect(80,170,110,196,fill=G); f.text(120,183,'直営',28,T['ink'],'lm'); f.rect(230,170,260,196,fill=LG); f.text(270,183,'ライセンス',28,T['ink'],'lm')
    z=760; H=440
    for i,(n,tot,a,b,us) in enumerate(D['bars']):
        cx=400+i*520
        f.rect(cx-130,z-H,cx+130,z-H*b/100,fill=G); f.rect(cx-130,z-H*b/100,cx+130,z,fill=LG)
        f.text(cx,z-H+(H*a/100)/2,f'直営{a}％',30,'#fff','mm',bold=True); f.text(cx,z-H*b/200,f'ライセンス{b}％',30,T['ink'],'mm',bold=True)
        f.text(cx,z-H-12,f'{tot:,}店',38,T['ink'],'mb',bold=True)
        f.text(cx,z+14,n,30,T['ink'],'mt',bold=True)
        if us: f.text(cx+145,z-H+30,us,28,T['ink'],'lt') if len(us)<10 else [f.text(cx+145,z-H+30+j*36,l,28,T['ink'],'lt') for j,l in enumerate(us.split('・'))]
    chip(f,1900,820,D['calc'],28,G,anchor='r')
    foot(f,T,D['notes'],y=910)
    return f
