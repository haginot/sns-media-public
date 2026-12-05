from sk import *
SL='S39-toridoll-h1'
T=dict(bg='#EFE6D4',panel='#FFF8EE',ink='#2C2418',ttl='#2C2418',acc='#7A4A32',edge='#D8CCB8',ew=2)
BR='#7A4A32'; UP='#6A7A4A'; DN='#8A3A3A'; NV='#3A4A5A'
def deco(f):
    # bamboo steamer rings in the corners
    for cx,cy in ((50,1060),(1950,1060)):
        for r in (18,28,38):
            f.circle(cx,cy,r,outline=BR,width=2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,80,165,D['ref'],28,NV,fg=T['panel'],anchor='l')
    f.text(80,220,'単位：％　縦軸は12％から表示',28,T['ink'],'lm')
    steps=D['steps']; ymin,ymax=12,20
    n=len(steps); x0,x1,z,top=100,1900,700,250
    step=(x1-x0)/n; bw=step*0.5
    Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
    f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
    f.text(x0-8,Y(ymin),'12',28,T['ink'],'rm')
    run=0
    for i,(lab,v,kind,txt) in enumerate(steps):
        cx=x0+step*(i+.5)
        if kind=='total':
            lo,hi=ymin,v; run=v; col=BR
        else:
            lo,hi=sorted((run,run+v)); run+=v
            col=UP if v>0 else DN
        f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
        f.text(cx,Y(hi)-8,txt,32,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.95)):
            f.text(cx,z+16+j*34,l,28,T['ink'],'mt',bold=True)
        if i<n-1:
            f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    f.rect(80,155,106,179,fill=NV); f.text(116,167,'客数',28,T['ink'],'lm')
    f.rect(260,155,286,179,fill=BR); f.text(296,167,'客単価',28,T['ink'],'lm')
    chip(f,500,167,f"上期計　客数 {D['h1'][1]}　客単価 {D['h1'][2]}",28,BR,fg=T['panel'],anchor='l')
    f.text(1920,167,'指数（1.000＝前年同月）',28,T['ink'],'rt')
    lo,hi=0.86,1.10
    z0,z1=210,560
    Y=lambda v: z1-(v-lo)/(hi-lo)*(z1-z0)
    f.line(100,Y(1.0),1880,Y(1.0),T['ink'],3)
    for v in (0.90,0.95,1.00,1.05,1.10):
        if v!=1.0: f.dash(100,Y(v),1880,Y(v),'#E8DCC8',2,8,6)
        f.text(90,Y(v),f'{v:.2f}',28,T['ink'],'rm')
    xs=[100+1780*(i+.5)/8 for i in range(8)]
    # vertical line at end of H1 (after September = index 5)
    xcut=(xs[5]+xs[6])/2
    f.dash(xcut,z0,xcut,z1,BR,3,8,6)
    f.text(xcut,z0-8,'上期の終わり（9月）',28,BR,'mb',bold=True)
    for ser,c in ((D['guest'],NV),(D['ticket'],BR)):
        for i in range(7):
            f.line(xs[i],Y(ser[i]),xs[i+1],Y(ser[i+1]),c,5)
        for i,v in enumerate(ser):
            f.circle(xs[i],Y(v),7,fill=c)
    # number table (months live here, not under the plot)
    ty=620
    f.text(80,ty,'月',28,T['ink'],'lm',bold=True)
    for i,m in enumerate(D['months']):
        f.text(xs[i],ty,m,28,T['ink'],'mm',bold=True)
    for r,(name,ser,c) in enumerate((('客数',D['guest'],NV),('客単価',D['ticket'],BR))):
        yy=ty+40+r*40
        f.text(80,yy,name,28,c,'lm',bold=True)
        for i,v in enumerate(ser):
            f.text(xs[i],yy,f'{v:.3f}',28,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
