from sk import *
SL='S10-skylark-shinpachi'
T=dict(bg='#2A2522',panel='#F4ECE0',ink='#2A2522',ttl='#F4ECE0',acc='#C8442A')
VER='#C8442A'; ASH='#8A7F76'; EMB='#E8913A'
def deco(f):
    for x in range(1700,1960,36): f.line(x,1060,x,1110,'#4A413B',8)
    for x in (1730,1820,1910): f.circle(x,1050,10,fill=EMB)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    for i,(n,t) in enumerate(D['co']):
        c=VER if i==0 else ASH; y=170+i*52
        f.rect(80,y-14,108,y+14,fill=c); f.text(120,y,f'{n}：{t}',28,T['ink'],'lm',bold=(i==0))
    for g,(name,vals,txt) in enumerate(D['grp']):
        x0=100+g*620; f.text(x0+250,320,name,32,T['ink'],'mm',bold=True)
        z=780; top=400; m=max(vals)
        for k,v in enumerate(vals):
            cx=x0+130+k*240; h=(z-top)*v/m
            f.rect(cx-80,z-h,cx+80,z,fill=VER if k==0 else ASH)
            f.text(cx,z-h-10,txt[k],32,T['ink'],'mb',bold=True); f.text(cx,z+12,['しんぱち','資さん'][k],28,T['ink'],'mt',bold=True)
        f.line(x0+20,z,x0+480,z,T['ink'],3)
    foot(f,T,D['notes'])
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1300,880,'しんぱち・しんぱち食堂の店舗数'); panel(f,T,1330,130,1960,880,'国内の新規出店（すかいらーく）')
    pts=D['pts']; xs=[200,500,800,1100]; z=700
    def Y(v): return z-(v-100)*13
    for v in (100,110,120,130): f.line(120,Y(v),1260,Y(v),'#E2D6C4',2); f.text(110,Y(v),str(v),28,T['ink'],'rm')
    for i in range(3):
        fn=f.dash if i==2 else f.line
        if i==2: f.dash(xs[i],Y(pts[i][3]),xs[i+1],Y(pts[i+1][3]),VER,5,14,10)
        else: f.line(xs[i],Y(pts[i][3]),xs[i+1],Y(pts[i+1][3]),VER,5)
    for i,(x,(d,v,b,n)) in enumerate(zip(xs,pts)):
        if i==3: f.circle(x,Y(n),14,fill=T['panel'],outline=VER,width=4)
        else: f.circle(x,Y(n),14,fill=VER)
        f.text(x,Y(n)-24,v,36,T['ink'],'mb',bold=True)
        f.text(x,z+16,d,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(b,28,280)): f.text(x,z+54+j*36,l,28,T['ink'],'mt')
    bx=1500; z2=780; s=1.6
    a,b=D['stack'][0][1],D['stack'][1][1]
    f.rect(bx,z2-a*s,bx+200,z2,fill=ASH); f.rect(bx,z2-(a+b)*s,bx+200,z2-a*s,fill=VER)
    f.text(bx+100,z2-a*s/2,f'既存{a}',30,'#fff','mm',bold=True); f.text(bx+100,z2-(a+b/2)*s,f'M&A{b}',30,'#fff','mm',bold=True)
    f.dash(bx-30,z2-D['target']*s,bx+260,z2-D['target']*s,T['ink'],3,10,8); f.text(bx+270,z2-D['target']*s,'目標 約300店',28,T['ink'],'lm',bold=True)
    f.text(bx+220,z2-(a+b)*s+20,'271店',36,VER,'lt',bold=True)
    f.line(1370,z2,1920,z2,T['ink'],3)
    for j,l in enumerate(f.wrap(D['tot'],28,560)): f.text(1370,z2+20+j*36,l,28,T['ink'],'lt')
    foot(f,T,D['notes'])
    return f
