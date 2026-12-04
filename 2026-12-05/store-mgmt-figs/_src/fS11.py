from sk import *
SL='S11-grocery-outlet-closures'
T=dict(bg='#C9CDC4',panel='#FFFDF5',ink='#1F2A22',ttl='#1F2A22',acc='#2E6B3F')
G='#2E6B3F'; Y='#E8B730'; GRY='#7D857F'
def deco(f):
    for y in range(0,1125,18): f.line(0,y,2000,y,'#BEC2B9',3)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    waterfall(f,T,120,1880,700,260,D['steps'],600,{'total':G,'up':Y,'down':GRY})
    chip(f,80,160,D['calc'],28,G)
    foot(f,T,D['notes'],box=True)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    f.rect(80,170,110,196,fill=G); f.text(120,183,'取引件数',28,T['ink'],'lm'); f.rect(300,170,330,196,fill=Y); f.text(340,183,'平均取引額',28,T['ink'],'lm')
    f.text(1920,183,'前年同期比（％）',28,T['ink'],'rm')
    z=520; s=80
    f.line(100,z,1900,z,T['ink'],3)
    for i,(n,c,a,b) in enumerate(D['g']):
        cx=380+i*600
        for k,(v,col) in enumerate(((a,G),(b,Y))):
            x=cx-150+k*170
            f.rect(x,min(z,z-v*s),x+130,max(z,z-v*s),fill=col)
            t=('+' if v>0 else '−')+f'{abs(v)}'
            f.text(x+65,z-v*s-10 if v>0 else z-v*s+10,t,32,T['ink'],'mb' if v>0 else 'mt',bold=True)
        chip(f,cx,240,'既存店売上 '+c,32,T['ink'],anchor='m')
        f.text(cx,780,n,30,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],box=True)
    return f
