from sk import *
SL='S09-colowide-c-united'
T=dict(bg='#2F4A3A',panel='#F6EFE4',ink='#3B2618',ttl='#F6EFE4',acc='#6B4226')
BR='#6B4226'; LT='#B58A5E'; GR='#2F4A3A'; CR='#D9C2A0'
def deco(f):
    for cx,cy in ((1880,70),(1800,1080),(120,1085)):
        f.circle(cx,cy,34,outline='#58735F',width=5)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    z=800; s=0.15; xs=[400,1000,1600]; bw=300
    f.line(150,z,1850,z,T['ink'],3)
    a=D['a'][1]; f.rect(xs[0]-bw/2,z-a*s,xs[0]+bw/2,z,fill=BR)
    f.text(xs[0],z-a*s-10,f'{a:,}店',40,T['ink'],'mb',bold=True)
    d,fc=D['cu'][1],D['cu'][2]
    f.rect(xs[1]-bw/2,z-(a+d)*s,xs[1]+bw/2,z-a*s,fill=GR); f.rect(xs[1]-bw/2,z-(a+d+fc)*s,xs[1]+bw/2,z-(a+d)*s,fill=LT)
    f.dash(xs[1]-bw/2,z-a*s,xs[1]+bw/2,z-a*s,T['ink'],2,8,6)
    f.rect(xs[1]-bw/2,z-a*s,xs[1]+bw/2,z,outline=CR,width=3)
    f.text(xs[1]+bw/2+16,z-(a+d/2)*s,f'直営{d}',30,GR,'lm',bold=True); f.text(xs[1]+bw/2+16,z-(a+d+fc/2)*s,f'FC{fc}',30,BR,'lm',bold=True)
    f.text(xs[1],z-(a+d+fc)*s-10,'+565店',40,T['ink'],'mb',bold=True)
    b=D['b'][1]; f.rect(xs[2]-bw/2,z-b*s,xs[2]+bw/2,z,fill=BR)
    f.text(xs[2],z-b*s-10,f'{b:,}店',40,T['ink'],'mb',bold=True); f.text(xs[2],z-b*s/2,D['b'][2],30,'#fff','mm',bold=True)
    for x,l in zip(xs,[D['a'][0],D['cu'][0],D['b'][0]]): f.text(x,z+14,l,30,T['ink'],'mt',bold=True)
    chip(f,80,160,D['calc'],28,BR)
    foot(f,T,D['notes'])
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1380,880,'C-Unitedの業績（百万円）'); panel(f,T,1410,130,1960,880,'取得価格との比（筆者計算）')
    f.rect(80,190,110,214,fill=LT); f.text(120,202,'売上高（棒）',28,T['ink'],'lm'); f.line(360,202,410,202,GR,5); f.circle(385,202,8,fill=GR); f.text(420,202,'営業利益（折れ線、下段）',28,T['ink'],'lm')
    xs=vbars(f,T,100,1340,560,300,D['sales'],D['yrs'],[LT,LT,LT,CR],36000,[f'{v:,}' for v in D['sales']])
    bw=(1240/4)*0.55; f.hatch(xs[3]-bw/2,560-35863*260/36000,xs[3]+bw/2,560,'#fff',14,3)
    oz=820; os_=0.05
    f.line(100,oz,1340,oz,'#CDBFA8',2); f.text(1330,oz-8,'営業利益 0',28,T['ink'],'rb')
    pts=[(x,oz-v*os_) for x,v in zip(xs,D['op'])]
    for p,q in zip(pts,pts[1:]): f.line(p[0],p[1],q[0],q[1],GR,5)
    for (x,y),v in zip(pts,D['op']):
        f.circle(x,y,9,fill=GR); f.text(x+(40 if v<0 else 0),y+(0 if v<0 else -16),('△' if v<0 else '')+f'{abs(v):,}',30,GR,'lm' if v<0 else 'mb',bold=True)
    f.text(1685,200,D['price'],30,T['ink'],'mm',bold=True)
    for i,(k,v,s) in enumerate(D['mult']):
        y=260+i*200; f.rect(1450,y,1920,y+170,fill='#EFE3D0',r=12)
        f.text(1480,y+36,k,30,T['ink'],'lm',bold=True); f.text(1890,y+90,v,56,BR,'rm',bold=True); f.text(1480,y+145,s,28,T['ink'],'lm')
    foot(f,T,D['notes'])
    return f
