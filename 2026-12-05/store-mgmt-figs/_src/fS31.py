from sk import *
SL='S31-mcdonalds-next'
T=dict(bg='#E8E0D0',panel='#FFFCF4',ink='#2A261E',ttl='#2A261E',acc='#3D6B62',edge='#D4CBB8',ew=2)
TE='#3D6B62'; LT='#8AA8A0'; BR='#8A6A48'
def deco(f):
    # diner hex tiles along the bottom
    import math
    r=16
    for row,y in enumerate((1088,1116)):
        off=r if row%2 else 0
        for x in range(off,2000,r*2):
            pts=[]
            for k in range(6):
                a=math.radians(60*k-30)
                pts.append((x+r*math.cos(a), y+r*math.sin(a)))
            f.poly(pts, fill='#D8D0C0')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,700,860); panel(f,T,730,125,1960,860)
    chip(f,370,165,D['banner'],28,TE,fg='#FFFCF4',anchor='m')
    z=760; s=5.6
    a,b=50,35
    top=z-(a+b)*s
    f.rect(230,top,510,z-b*s,fill=TE)
    f.rect(230,z-b*s,510,z,fill=LT)
    f.hatch(230,z-b*s,510,z,'#FFFCF4',16,2)
    f.line(180,z,560,z,T['ink'],3)
    f.text(370,top-12,'約85億ドル',36,T['ink'],'mb',bold=True)
    f.text(370,top+(z-b*s-top)/2,'2030年まで',28,'#FFFCF4','mm',bold=True)
    f.text(370,top+(z-b*s-top)/2+36,'約50億ドル',28,'#FFFCF4','mm',bold=True)
    f.text(370,z-b*s/2-16,'2031年以降',28,T['ink'],'mm',bold=True)
    f.text(370,z-b*s/2+16,'35億ドル（筆者計算）',28,T['ink'],'mm',bold=True)
    for j,l in enumerate(f.wrap('賃料の軽減と資本支援。残り35億ドルは85−50の筆者計算。',28,600)):
        f.text(70,800+j*32,l,28,T['ink'],'lt')
    cards=D['cards']; cols=2
    for i,(h,v,sub) in enumerate(cards):
        c,r=i%cols,i//cols
        x=760+c*575; y=150+r*165
        f.rect(x,y,x+555,y+150,fill='#F4EEE0',r=10)
        f.text(x+18,y+14,h,28,T['ink'],'lt')
        f.text(x+18,y+52,v,34,TE,'lt',bold=True)
        if sub:
            for j,l in enumerate(f.wrap(sub,28,515)):
                f.text(x+18,y+96+j*28,l,28,T['ink'],'lt')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,860)
    f.rect(80,165,110,191,fill=TE); f.text(120,178,D['names'][0],28,T['ink'],'lm')
    f.rect(380,165,410,191,fill=LT); f.text(420,178,D['names'][1],28,T['ink'],'lm')
    z=680; s=90
    f.line(120,z,1880,z,T['ink'],3)
    f.text(1920,178,'前年比（％）',28,T['ink'],'rt')
    n=len(D['g']); step=1760/n
    for i,(name,a,b) in enumerate(D['g']):
        cx=120+step*(i+.5)
        f.rect(cx-80,min(z,z-a*s),cx-8,max(z,z-a*s),fill=TE)
        f.rect(cx+8,min(z,z-b*s),cx+80,max(z,z-b*s),fill=LT)
        if a>=0:
            f.text(cx-44,z-a*s-8,sign(a),32,T['ink'],'mb',bold=True)
        else:
            f.text(cx-44,z+24,sign(a),32,T['ink'],'mt',bold=True)
        if b>=0:
            f.text(cx+44,z-b*s-8,sign(b),32,T['ink'],'mb',bold=True)
        else:
            f.text(cx+44,z+24,sign(b),32,T['ink'],'mt',bold=True)
        f.text(cx,z+70,name,28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
