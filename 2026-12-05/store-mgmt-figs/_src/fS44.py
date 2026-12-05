from sk import *
SL='S44-burlington-q3'
T=dict(bg='#EDE6DC',panel='#FFFBF6',ink='#2A201C',ttl='#2A201C',acc='#6A3A42',edge='#D8D0C6',ew=2)
RD='#6A3A42'; TN='#A08060'; NV='#3A4A5A'
def deco(f):
    # clearance shelf price rails along the bottom
    for x in range(40,1960,90):
        f.rect(x,1096,x+70,1112,fill=None,outline=RD,width=2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    f.rect(80,155,106,179,fill=RD); f.text(116,167,'新店・非既存店（純増119店と非既存店）',28,T['ink'],'lm')
    f.rect(820,155,846,179,fill=TN); f.text(856,167,'既存店',28,T['ink'],'lm')
    chip(f,1550,167,'割合は筆者計算',28,NV,fg=T['panel'],anchor='l')
    for j,l in enumerate(f.wrap(D['sales'],28,1840)):
        f.text(80,230+j*32,l,28,T['ink'],'lm')
    z,top=740,280
    vmax=950
    Y=lambda v: z-v/vmax*(z-top)
    f.line(200,z,1800,z,T['ink'],3)
    n=2; step=1600/n; bw=140
    for i,(lab,tot,nw,ex,ps,pe) in enumerate(D['g']):
        cx=200+step*(i+.5)
        f.rect(cx-bw/2,Y(nw),cx+bw/2,Y(0),fill=RD)
        f.rect(cx-bw/2,Y(nw+ex),cx+bw/2,Y(nw),fill=TN)
        f.text(cx-bw/2-10,Y(nw/2),f'{nw}（{ps}）',28,T['ink'],'rm',bold=True)
        f.text(cx+bw/2+12,(Y(nw)+Y(nw+ex))/2,f'{ex}（{pe}）',28,T['ink'],'lm',bold=True)
        f.text(cx,Y(nw+ex)-12,f'{tot}',36,T['ink'],'mb',bold=True)
        f.text(cx,z+16,lab,30,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    for j,l in enumerate(f.wrap(D['plan'],28,1840)):
        f.text(80,165+j*32,l,28,T['ink'],'lm')
    z,top=720,260
    vmax=2200
    Y=lambda v: z-v/vmax*(z-top)
    f.line(200,z,1800,z,T['ink'],3)
    n=3; step=1600/n; bw=140
    cols=[TN,RD,NV]
    for i,(lab,v,txt,sub) in enumerate(D['bars']):
        cx=200+step*(i+.5)
        if i==2:
            f.dashrect(cx-bw/2,Y(v),cx+bw/2,Y(0),NV,3,10,8)
            f.hatch(cx-bw/2,Y(v),cx+bw/2,Y(0),'#E8D8D0',16,2)
        else:
            f.rect(cx-bw/2,Y(v),cx+bw/2,Y(0),fill=cols[i])
        f.text(cx,Y(v)-8,txt,36,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.9)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(sub,28,step*0.9)):
            f.text(cx,z+16+64+j*32,l,28,T['ink'],'mt')
    foot(f,T,D['notes'],y=900)
    return f
