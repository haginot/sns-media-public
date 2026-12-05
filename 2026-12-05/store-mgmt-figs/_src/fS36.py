from sk import *
SL='S36-five-below-q3'
T=dict(bg='#F4EDE4',panel='#FFFCF8',ink='#3A2824',ttl='#3A2824',acc='#C45A4A',edge='#E4D8CC',ew=2)
RD='#C45A4A'; NV='#3A5A6A'; GD='#C4A35A'; DN='#8A3A3A'
def deco(f):
    # polka-dot wrapping along the margins
    for i,x in enumerate(range(30,1970,36)):
        f.circle(x,22,7,fill=RD if i%3==0 else '#E8C8B8')
        f.circle(x,1104,7,fill=RD if i%3==1 else '#E8C8B8')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    x=80
    for name,c in zip(D['names'],[RD,NV,GD]):
        f.rect(x,155,x+26,179,fill=c); f.text(x+36,167,name,28,T['ink'],'lm'); x+=420
    f.text(1920,167,'単位：％　「約」は会社の表記',28,T['ink'],'rt')
    lo,hi=-1,20
    z,top=760,280
    Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
    f.line(80,Y(0),1920,Y(0),T['ink'],3)
    for t in (0,5,10,15):
        if t: f.dash(80,Y(t),1920,Y(t),'#EDE4DA',2,8,6)
        f.text(70,Y(t),str(t),28,T['ink'],'rm')
    for gi,row in enumerate(D['g']):
        lab,comp,tr,tk,prior=row
        x0=120+gi*900; x1=x0+800
        f.text(x0+20,210,lab,32,T['ink'],'lm',bold=True)
        chip(f,x0+200,210,prior,28,NV,fg=T['panel'],anchor='l')
        vals=[comp,tr,tk]; labs=D['names']
        cols=[RD,NV,GD]
        txts=[sign(comp), '約'+sign(tr), '約'+sign(tk)]
        n=3; step=800/n; bw=80
        for i,(v,c,t,nm) in enumerate(zip(vals,cols,txts,labs)):
            cx=x0+step*(i+.5)
            f.rect(cx-bw/2,Y(v),cx+bw/2,Y(0),fill=c)
            f.text(cx,Y(v)-8,t,32,T['ink'],'mb',bold=True)
            f.text(cx,z+16,nm,28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,168,'増加額の内訳は筆者計算',28,RD,fg=T['panel'],anchor='m')
    # cropped waterfall, ymin 900
    steps=D['q3']; ymin,ymax=900,1450
    n=len(steps); x0,x1,z,top=100,1500,700,250
    step=(x1-x0)/n; bw=step*0.52
    Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
    f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
    f.text(x0-8,Y(ymin),'900',28,T['ink'],'rm')
    f.text(80,220,'単位：百万ドル　縦軸は900から表示',28,T['ink'],'lm')
    run=0; cols={'total':NV,'up':RD}
    # first up is existing (RD), second up is non-existing (GD)
    upi=0; upcols=[RD,GD]
    for i,(lab,v,kind,txt) in enumerate(steps):
        cx=x0+step*(i+.5)
        if kind=='total':
            lo,hi=ymin,v; run=v
            col=cols['total']
        else:
            lo,hi=sorted((run,run+v)); run+=v
            col=upcols[upi]; upi+=1
        f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
        f.text(cx,Y(hi)-8,txt,32,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.94)):
            f.text(cx,z+16+j*34,l,28,T['ink'],'mt',bold=True)
        if i<n-1:
            f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    # side panel shares
    f.text(1560,240,'第3四半期の内訳',30,T['ink'],'lm',bold=True)
    for j,l in enumerate(['既存店 160.4（60.9％）','非既存店 102.9（39.1％）']):
        f.text(1560,290+j*36,l,28,T['ink'],'lm')
    f.text(1560,400,'39週累計（参考）',30,T['ink'],'lm',bold=True)
    for j,l in enumerate(['増加額 ＋813.0','既存店 514.5（63.3％）','非既存店 298.5']):
        f.text(1560,450+j*36,l,28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
