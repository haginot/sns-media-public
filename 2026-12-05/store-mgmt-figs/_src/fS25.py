from sk import *
SL='S25-costco-q3-fy26'
T=dict(bg='#D8D4CB',panel='#F6F3EC',ink='#2A2824',ttl='#2A2824',acc='#8A6A32',edge='#C4BDAE',ew=2)
REP='#5C4A32'; ADJ='#6A7A62'; TR='#3E4A56'; AMBER='#C4A035'
def deco(f):
    for y in (0,1120): f.rect(0,y,2000,y+8,fill='#C8C3B8')
    for x in range(40,1960,80): f.rect(x,1100,x+50,1112,fill=AMBER)
    # pallet blocks
    for x,y in ((1860,40),(1908,40),(1860,76)):
        f.rect(x,y,x+44,y+28,fill='#C4B08A',outline='#8A6A32',width=3)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    f.rect(80,165,110,191,fill=REP); f.text(120,178,D['leg'][0],28,T['ink'],'lm')
    f.rect(340,165,370,191,fill=ADJ); f.text(380,178,D['leg'][1],28,T['ink'],'lm')
    f.rect(980,165,1010,191,fill=TR); f.text(1020,178,D['leg'][2],28,T['ink'],'lm')
    z=760; lo,hi=-1,13; Y=lambda v: z-v*(z-280)/(hi-lo)
    f.line(80,Y(0),1920,Y(0),T['ink'],3)
    for v in (0,4,8,12):
        if v: f.dash(80,Y(v),1920,Y(v),'#C4BDAE',2,8,6)
        f.text(70,Y(v),f'{v}',28,T['ink'],'rm')
    n=len(D['regs']); step=1840/n
    for i,(name,rs,adj_s,tk,adj_t,tr) in enumerate(D['regs']):
        cx=80+step*(i+.5)
        trios=[(rs,adj_s,'売上'),(tk,adj_t,'客単価'),(tr,None,'客数')]
        for k,(a,b,lab) in enumerate(trios):
            gx=cx-165+k*140
            if b is None:
                f.rect(gx-18,min(Y(a),Y(0)),gx+18,max(Y(a),Y(0)),fill=TR)
                f.text(gx,Y(a)-8,sign(a),28,T['ink'],'mb',bold=True)
            else:
                f.rect(gx-36,min(Y(a),Y(0)),gx-2,max(Y(a),Y(0)),fill=REP)
                f.rect(gx+2,min(Y(b),Y(0)),gx+36,max(Y(b),Y(0)),fill=ADJ)
                f.text(gx-19,Y(a)-8,sign(a),28,T['ink'],'mb',bold=True)
                f.text(gx+19,Y(b)-8,sign(b),28,T['ink'],'mb',bold=True)
            f.text(gx,z+14,lab,28,T['ink'],'mt',bold=True)
        f.text(cx,z+58,name,30,T['ink'],'mt',bold=True)
    f.text(1920,178,'前年比（％）',28,T['ink'],'rt')
    foot(f,T,D['notes'],y=910)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,860)
    chip(f,1000,175,D['call'],30,REP,fg='#F6F3EC',anchor='m')
    z=720; vmax=1100; s=(z-260)/vmax
    f.line(120,z,1880,z,T['ink'],3)
    n=len(D['bars']); step=1760/n
    labs=[
        ('実績',['2025年度','第4四半期末']),
        ('発表時点',['2026年5月28日']),
        ('実績',['2026年度末']),
        ('直近',['2026年12月2日']),
        ('見込み',['2027年度末']),
    ]
    for i,((lab,v,kind),(_,sub)) in enumerate(zip(D['bars'],labs)):
        cx=120+step*(i+.5); h=v*s
        col=ADJ if kind=='見込み' else (AMBER if kind in ('発表時点','直近') else REP)
        f.rect(cx-70,z-h,cx+70,z,fill=col)
        if kind=='見込み':
            f.hatch(cx-70,z-h,cx+70,z,'#F6F3EC',16,3)
        f.text(cx,z-h-10,f'{v:,}店',34,T['ink'],'mb',bold=True)
        f.text(cx,z+16,kind,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(sub): f.text(cx,z+52+j*34,l,28,T['ink'],'mt')
    foot(f,T,D['notes'],y=900)
    return f
