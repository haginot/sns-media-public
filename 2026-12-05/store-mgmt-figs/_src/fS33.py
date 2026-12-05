from sk import *
SL='S33-walmart-q3-fy27'
T=dict(bg='#E2E4E6',panel='#FFFEF8',ink='#1C2428',ttl='#1C2428',acc='#3D6A6E',edge='#C4C8CA',ew=2)
G='#3D6A6E'; EC='#C4A35A'; RS='#6A5A70'; DN='#8A3A3A'
def deco(f):
    # dashed shop-floor lane markings
    for y in (18,1108):
        f.dash(40,y,1960,y,'#C4A35A',6,28,18)
    for x in (30,1970):
        f.dash(x,40,x,1085,'#B8BEC2',4,16,12)
def cwf(f,T,x0,x1,z,top,steps,ymin,ymax,cols):
    n=len(steps); step=(x1-x0)/n; bw=step*0.52
    Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
    f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
    f.text(x0-8,Y(ymin),f'{ymin:,}',28,T['ink'],'rm')
    run=0
    for i,(lab,v,kind,txt) in enumerate(steps):
        cx=x0+step*(i+.5)
        if kind=='total':
            lo,hi=ymin,v; run=v
        else:
            lo,hi=sorted((run,run+v)); run+=v
        col=cols['total'] if kind=='total' else (cols['up'] if v>0 else cols['down'])
        f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
        f.text(cx,Y(hi)-8,txt,32,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.94)):
            f.text(cx,z+16+j*34,l,28,T['ink'],'mt',bold=True)
        if i<n-1:
            f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    x=70
    for name,c in zip(D['leg'],[G,EC,RS]):
        f.rect(x,148,x+28,172,fill=c); f.text(x+38,160,name,28,T['ink'],'lm'); x+=360
    f.text(1920,160,'単位：％（寄与はポイント）',28,T['ink'],'rt')
    lo,hi=-3.2,6.4
    z0,z1=200,700
    Y=lambda v: z1-(v-lo)/(hi-lo)*(z1-z0)
    f.line(80,Y(0),1900,Y(0),T['ink'],3)
    for v in (-2,0,2,4,6):
        if v: f.dash(80,Y(v),1900,Y(v),'#D8DADC',2,8,6)
        f.text(70,Y(v),str(v),28,T['ink'],'rm')
    n=len(D['labs']); step=1820/n
    bw=46
    for i,lab in enumerate(D['labs']):
        cx=80+step*(i+.5)
        # comps bar (left)
        c=D['comp'][i]; e=D['ecom'][i]; r=D['rest'][i]
        x1=cx-38
        f.rect(x1-bw/2,Y(max(c,0)),x1+bw/2,Y(min(c,0)),fill=G)
        f.text(x1,Y(c)-8,sign(c),28,T['ink'],'mb',bold=True)
        # ecom up, remainder from 0 (right)
        x2=cx+38
        f.rect(x2-bw/2,Y(e),x2+bw/2,Y(0),fill=EC)
        f.text(x2+bw/2+6,Y(max(e,0.8)*0.55),D['bps'][i],28,T['ink'],'lm',bold=True)
        if r>=0:
            # rem at base, ecom stacked on top (already drawn 0..e; redraw stack)
            f.rect(x2-bw/2,Y(e),x2+bw/2,Y(0),fill=EC)
            f.rect(x2-bw/2,Y(r),x2+bw/2,Y(0),fill=RS)
            f.rect(x2-bw/2,Y(e+r),x2+bw/2,Y(r),fill=EC)
            f.text(x2+bw/2+6,Y(r/2) if r>0.4 else Y(r),sign(r),28,RS,'lm',bold=True)
        else:
            f.rect(x2-bw/2,Y(0),x2+bw/2,Y(r),fill=RS)
            f.text(x2,Y(r)+8,sign(r),28,RS,'mt',bold=True)
        for j,l in enumerate(lab.split('\n')):
            f.text(cx,z1+16+j*32,l,28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,168,'増加額521百万ドルは筆者計算（235＋286）',28,G,fg=T['panel'],anchor='m')
    cwf(f,T,120,1880,700,250,D['steps'],5000,8200,{'total':G,'up':EC,'down':DN})
    f.text(80,220,'単位：百万ドル　縦軸は5,000から表示',28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
