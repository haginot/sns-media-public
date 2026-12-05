from sk import *
SL='S26-dollar-general-q1'
T=dict(bg='#E6D3A8',panel='#FFF8EC',ink='#2A2218',ttl='#2A2218',acc='#C45A1A',edge='#D2B88A',ew=2)
OR='#C45A1A'; BR='#6A4A28'; GY='#8A7A68'
def deco(f):
    # punch holes
    for x in range(80,1960,60): f.circle(x,20,8,fill='#C4B07E'); f.circle(x,1105,8,fill='#C4B07E')
    # price-tag silhouettes
    f.rect(1760,40,1940,110,fill='#F4E6C8',outline=BR,width=3,r=8)
    f.circle(1790,75,10,outline=BR,width=3)
    f.line(1804,75,1930,75,BR,3)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,860)
    cols=[OR,BR,GY]
    f.rect(80,165,110,191,fill=OR); f.text(120,178,D['names'][0],28,T['ink'],'lm')
    f.rect(340,165,370,191,fill=BR); f.text(380,178,D['names'][1],28,T['ink'],'lm')
    f.rect(500,165,530,191,fill=GY); f.text(540,178,D['names'][2],28,T['ink'],'lm')
    z=720; hi=4.5; s=(z-260)/hi
    Y=lambda v: z-v*s
    f.line(120,z,1880,z,T['ink'],3)
    f.text(1920,178,'前年比（％）',28,T['ink'],'rt')
    n=len(D['g']); step=1760/n
    for i,(name,a,b,c) in enumerate(D['g']):
        cx=120+step*(i+.5)
        for k,(v,col) in enumerate(((a,OR),(b,BR),(c,GY))):
            x=cx-150+k*120
            f.rect(x,Y(v),x+90,z,fill=col)
            f.text(x+45,Y(v)-8,sign(v),32,T['ink'],'mb',bold=True)
        f.text(cx,z+20,name,30,T['ink'],'mt',bold=True)
    f.text(1000,820,D['hint'],28,T['ink'],'mm')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1480,850); panel(f,T,1510,130,1960,850,'計画と注記')
    f.rect(80,155,110,181,fill=BR); f.text(120,168,'新設',28,T['ink'],'lm')
    f.rect(250,155,280,181,fill=OR); f.text(290,168,'閉鎖',28,T['ink'],'lm')
    f.text(470,168,'薄い色は前年同期',28,T['ink'],'lm')
    z=500; s=1.05
    f.line(80,z,1440,z,T['ink'],3)
    items=D['q']; n=len(items); step=1360/n
    for i,(name,op,cl,net,end,kind) in enumerate(items):
        cx=80+step*(i+.5)
        oc=GY if kind=='前年' else BR
        cc='#C4A888' if kind=='前年' else OR
        f.rect(cx-70,z-op*s,cx-5,z,fill=oc)
        f.rect(cx+5,z,cx+70,z+cl*s,fill=cc)
        f.text(cx-38,z-op*s-8,f'+{op}',30,T['ink'],'mb',bold=True)
        # put close label to the side if the bar is long
        if cl*s>120:
            f.text(cx+80,z+cl*s,f'−{cl}',30,T['ink'],'lm',bold=True)
        else:
            f.text(cx+38,z+cl*s+8,f'−{cl}',30,T['ink'],'mt',bold=True)
        yy=z+210
        for j,l in enumerate(name.split('\n')):
            f.text(cx,yy+j*34,l,28,T['ink'],'mt',bold=True)
        f.text(cx,yy+80,f'期末 {end:,}店',28,T['ink'],'mt')
        if net is not None:
            t='純増 '+sign(net,0)+'店'
            if kind=='前年': t+='（前年）'
            f.text(cx,yy+118,t,28,T['ink'],'mt')
    for j,l in enumerate(f.wrap(D['plan'],28,400)):
        f.text(1735,220+j*40,l,28,T['ink'],'mm',bold=True)
    q2=['第2四半期の新設126店のうち','メキシコ1店。','期末21,148店は','会社の10-Q記載。']
    for j,l in enumerate(q2):
        f.text(1735,480+j*38,l,28,T['ink'],'mm')
    foot(f,T,D['notes'],y=890)
    return f
