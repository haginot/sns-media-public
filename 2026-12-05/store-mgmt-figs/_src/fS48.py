from sk import *
SL='S48-trial-skipcart'
T=dict(bg='#E8E6E0',panel='#F8F7F3',ink='#1C2422',ttl='#1C2422',acc='#3A5A58',edge='#D0CCC4',ew=2)
GR='#3A5A58'; TN='#8A8A80'; NV='#3A4A5A'
def deco(f):
    # wire basket mesh in the bottom corners
    for x0 in (16,1880):
        for i in range(5):
            for j in range(3):
                f.rect(x0+i*20,1048+j*20,x0+i*20+16,1048+j*20+16,fill=None,outline=GR,width=1)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    f.rect(80,155,106,179,fill=GR); f.text(116,167,D['names'][0],28,T['ink'],'lm')
    f.rect(340,155,366,179,fill=TN); f.text(376,167,D['names'][1],28,T['ink'],'lm')
    chip(f,700,167,D['area'],28,NV,fg=T['panel'],anchor='l')
    # chip may be too long — will check
    y0=230; h=44; gap=16
    # each row: name, pair of bars (new, old) sharing a scale
    scales={0:650,1:1300,2:850,3:220,4:20}
    for i,(lab,a,b,pct) in enumerate(D['rows']):
        y=y0+i*(h*2+gap+28)
        f.text(80,y+h,lab,28,T['ink'],'lm',bold=True)
        vmax=scales[i]
        # new
        f.rect(520,y,520+1100*a/vmax,y+h,fill=GR)
        at=f'{a:g}' if a<100 else (f'{a:,.0f}' if a>=100 else str(a))
        bt=f'{b:g}' if b<100 else (f'{b:,.0f}' if b>=100 else str(b))
        f.text(520+1100*a/vmax+10,y+h/2,at,28,T['ink'],'lm',bold=True)
        f.rect(520,y+h+4,520+1100*b/vmax,y+2*h+4,fill=TN)
        f.text(520+1100*b/vmax+10,y+h+4+h/2,bt,28,T['ink'],'lm',bold=True)
        if pct:
            f.text(1760,y+h,pct,28,GR,'lm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    for j,l in enumerate(f.wrap(D['ref'],28,1840)):
        f.text(80,165+j*32,l,28,T['ink'],'lm')
    z,top=720,280
    vmax=36
    Y=lambda v: z-v/vmax*(z-top)
    f.line(200,z,1800,z,T['ink'],3)
    n=3; step=1600/n; bw=140
    xs=[]
    for i,(lab,v,txt,sub) in enumerate(D['steps']):
        cx=200+step*(i+.5); xs.append((cx,Y(v)))
        if i==2:
            f.dashrect(cx-bw/2,Y(v),cx+bw/2,Y(0),NV,3,10,8)
            f.hatch(cx-bw/2,Y(v),cx+bw/2,Y(0),'#D8D8D0',16,2)
        else:
            f.rect(cx-bw/2,Y(v),cx+bw/2,Y(0),fill=GR)
        f.text(cx,Y(v)-8,txt,36,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.9)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(sub,28,step*0.9)):
            f.text(cx,z+16+64+j*32,l,28,T['ink'],'mt')
    # stair connectors
    f.dash(xs[0][0]+70,xs[0][1],xs[1][0]-70,xs[1][1],GR,3,10,8)
    f.dash(xs[1][0]+70,xs[1][1],xs[2][0]-70,xs[2][1],NV,3,10,8)
    foot(f,T,D['notes'],y=900)
    return f
