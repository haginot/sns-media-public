from sk import *
SL='S42-burgerking-401'
T=dict(bg='#EFE6D8',panel='#FFF8F0',ink='#2C2418',ttl='#2C2418',acc='#6A4A32',edge='#D8CCBC',ew=2)
BR='#6A4A32'; TN='#A08060'; DN='#8A3A3A'; NV='#3A4A5A'
def deco(f):
    # folded takeout-bag creases along the bottom edge
    for x in range(40,1960,80):
        f.line(x,1108,x+28,1088,BR,2)
        f.line(x+28,1088,x+56,1108,BR,2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    for i,row in enumerate(D['g']):
        x0=80+i*940
        panel(f,T,x0,160,x0+900,620)
        title,a,b,c=row
        f.text(x0+450,200,title,30,T['ink'],'mm',bold=True)
        # flow: applications -> openings
        f.rect(x0+80,280,x0+820,380,fill=TN)
        f.text(x0+450,330,a,30,T['ink'],'mm',bold=True)
        f.line(x0+450,380,x0+450,430,BR,4)
        f.text(x0+450,410,'→',32,BR,'mm',bold=True)
        f.rect(x0+80,430,x0+820,530,fill=BR)
        f.text(x0+450,470,b,30,T['panel'],'mm',bold=True)
        if c:
            f.text(x0+450,510,c,28,T['panel'],'mm')
    for j,l in enumerate(f.wrap(D['rate'],28,1840)):
        f.text(80,660+j*36,l,28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    f.circle(80,167,8,fill=BR); f.text(100,167,'実績',28,T['ink'],'lm')
    f.circle(260,167,8,outline=BR,width=3); f.text(280,167,'予定（発表時点）',28,T['ink'],'lm')
    f.dashrect(560,151,584,183,NV,3,4,3); f.text(600,167,'目標（会社）',28,T['ink'],'lm')
    lo,hi=0,700
    z0,z1=230,700
    Y=lambda v: z1-v/hi*(z1-z0)
    f.line(140,z1,1880,z1,T['ink'],3)
    for t in (0,200,400,600):
        if t: f.dash(140,Y(t),1880,Y(t),'#E8DCC8',2,8,6)
        f.text(130,Y(t),str(t),28,T['ink'],'rm')
    xs=[140+1740*(i+.5)/8 for i in range(8)]
    # connect actual/planned in time order, dashed into the target
    for i in range(6):
        kind=D['pts'][i][2]; nxt=D['pts'][i+1][2]
        y1,y2=Y(D['pts'][i][1]),Y(D['pts'][i+1][1])
        if kind=='予定' or nxt=='予定':
            f.dash(xs[i],y1,xs[i+1],y2,BR,3,10,8)
        else:
            f.line(xs[i],y1,xs[i+1],y2,BR,4)
    f.dash(xs[6],Y(D['pts'][6][1]),xs[7],Y(D['pts'][7][1]),NV,3,10,8)
    for i,(lab,v,kind) in enumerate(D['pts']):
        x,y=xs[i],Y(v)
        if kind=='目標':
            f.dashrect(x-14,y-14,x+14,y+14,NV,3,4,3)
            f.text(x,y-18,str(v),32,NV,'mb',bold=True)
        elif kind=='予定':
            f.circle(x,y,9,fill=T['panel'],outline=BR,width=3)
            f.text(x,y-18,str(v),32,BR,'mb',bold=True)
        else:
            f.circle(x,y,9,fill=BR)
            f.text(x,y-18,str(v),32,T['ink'],'mb',bold=True)
        shorts={
            '2019年5月末':'2019年\n5月末',
            '2024年12月末':'2024年\n12月末',
            '2025年10月20日':'2025年\n10月20日',
            '2025年12月30日':'2025年\n12月30日',
            '2026年3月13日':'2026年\n3月13日',
            '2026年4月22日':'2026年\n4月22日',
            '2026年12月15日':'2026年\n12月15日',
            '2028年末':'2028年末',
        }
        lines=shorts.get(lab,lab).split('\n')
        for j,l in enumerate(lines):
            f.text(x,z1+16+j*32,l,28,T['ink'],'mt',bold=True)
        f.text(x,z1+16+len(lines)*32,kind,28,NV if kind=='目標' else T['ink'],'mt')
    foot(f,T,D['notes'],y=900)
    return f
