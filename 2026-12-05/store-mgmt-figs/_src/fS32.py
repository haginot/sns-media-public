from sk import *
SL='S32-nitori-h1-fy2027'
T=dict(bg='#DDD8C8',panel='#FFFEF8',ink='#1E2A24',ttl='#1E2A24',acc='#4A6B58',edge='#C8C2B0',ew=2)
G='#4A6B58'; GY='#5A6068'; OR='#8A6A42'; PL='#A09070'
def deco(f):
    # shelf-pin holes and veneer chips
    for y in (24,1100):
        for x in range(40,1960,28): f.circle(x,y,5,outline='#8A8474',width=2)
    for i,x in enumerate((1680,1760,1840,1920)):
        f.rect(x,40,x+56,100,fill=['#D2C4A0','#C4B08A','#B8A070','#A89068'][i],outline='#6A5A3A',width=2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,860)
    cols=[G,GY,OR]
    x=80
    for n,c in zip(D['names'],cols):
        f.rect(x,155,x+30,181,fill=c); f.text(x+40,168,n,28,T['ink'],'lm'); x+=180
    f.text(1920,168,'前年比（％）、線は100％基準',28,T['ink'],'rt')
    lo,hi=80,115
    z0,z1=210,560
    Y=lambda v: z1-(v-lo)/(hi-lo)*(z1-z0)
    f.line(90,Y(100),1880,Y(100),T['ink'],3)
    for v in (85,90,100,105,110):
        if v!=100: f.dash(90,Y(v),1880,Y(v),'#D8D2C4',2,8,6)
        f.text(80,Y(v),str(v),28,T['ink'],'rm')
    xs=[90+1760*(i+.5)/8 for i in range(8)]
    series=[D['sales'],D['cust'],D['ticket']]
    for k,ser in enumerate(series):
        for i in range(7):
            f.line(xs[i],Y(ser[i]),xs[i+1],Y(ser[i+1]),cols[k],5)
        for i,v in enumerate(ser):
            f.circle(xs[i],Y(v),8,fill=cols[k])
    for x,m in zip(xs,D['m']): f.text(x,Y(lo)+8,m,28,T['ink'],'mt',bold=True)
    # number table
    ty=630
    f.text(80,ty,'月',28,T['ink'],'lm',bold=True)
    for i,m in enumerate(D['m']):
        f.text(xs[i],ty,m.replace('月',''),28,T['ink'],'mm',bold=True)
    rows=[('売上高',D['sales'],G),('客数',D['cust'],GY),('客単価',D['ticket'],OR)]
    for r,(name,ser,c) in enumerate(rows):
        yy=ty+36+r*36
        f.text(80,yy,name,28,c,'lm',bold=True)
        for i,v in enumerate(ser):
            f.text(xs[i],yy,f'{v}',28,T['ink'],'mm',bold=True)
    chip(f,620,820,D['h1'],30,G,fg='#FFFEF8',anchor='m')
    chip(f,1380,820,D['cum'],30,OR,fg='#FFFEF8',anchor='m')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,860)
    segs=['#4A6B58','#8A6A42','#5A6068','#A09070']
    x=80
    for (name,_,_,_),c in zip(D['seg'],segs):
        f.rect(x,150,x+30,176,fill=c); f.text(x+40,163,name,28,T['ink'],'lm'); x+=260
    # chips in a dedicated row, not over the bars
    chip(f,620,200,D['h1'],28,G,fg='#FFFEF8',anchor='m')
    chip(f,1380,200,D['plan'],28,OR,fg='#FFFEF8',anchor='m')
    z=770; s=0.46
    f.line(160,z,1840,z,T['ink'],3)
    n=3; step=1680/n
    for i,lab in enumerate(D['labs']):
        cx=160+step*(i+.5); run=0
        vals=[row[i+1] for row in D['seg']]
        for k,v in enumerate(vals):
            f.rect(cx-110,z-(run+v)*s,cx+110,z-run*s,fill=segs[k])
            mid=z-(run+v/2)*s
            if v>=80:
                f.text(cx,mid,f'{D["seg"][k][0]} {v}',28,'#FFFEF8','mm',bold=True)
            run+=v
        if D['kind'][i]=='計画':
            f.hatch(cx-110,z-run*s,cx+110,z,'#FFFEF8',18,3)
            f.dashrect(cx-110,z-run*s,cx+110,z,T['ink'],3,10,8)
        f.text(cx,z-run*s-14,f"{D['tot'][i]:,}店",36,T['ink'],'mb',bold=True)
        yN=z-(vals[0]+vals[1]+vals[2]/2)*s
        yS=z-vals[3]/2*s
        f.text(cx+122,yN,f"Nプラス {vals[2]}",28,T['ink'],'lm',bold=True)
        f.text(cx+122,yS,f"島忠 {vals[3]}",28,T['ink'],'lm',bold=True)
        f.text(cx,z+16,lab,30,T['ink'],'mt',bold=True)
        f.text(cx,z+54,D['kind'][i],28,T['ink'],'mt')
    foot(f,T,D['notes'],y=900)
    return f
