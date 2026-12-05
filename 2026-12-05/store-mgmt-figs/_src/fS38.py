from sk import *
SL='S38-monogatari-q1'
T=dict(bg='#F3EEE6',panel='#FFFCF7',ink='#2A2430',ttl='#2A2430',acc='#3A3A5C',edge='#E0D8CC',ew=2)
NV='#3A3A5C'; UP='#5A6A4A'; GD='#B08A48'; TN='#6A5A70'; DN='#8A3A3A'; BR='#6A4038'
def deco(f):
    # noren vertical bands at the far edges
    for x,cs in ((0,('#3A3A5C','#E8D8C8','#3A3A5C')),(1976,('#3A3A5C','#E8D8C8','#3A3A5C'))):
        for i,c in enumerate(cs):
            f.rect(x+i*8,0,x+i*8+8,1125,fill=c)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,165,'内訳は筆者計算。国内店舗数増加は会社の項目名',28,NV,fg=T['panel'],anchor='m')
    steps=D['steps']; ymin,ymax=34800,43000
    n=len(steps); x0,x1,z,top=80,1900,680,230
    step=(x1-x0)/n; bw=step*0.5
    Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
    f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
    f.text(x0-8,Y(ymin),'34,800',28,T['ink'],'rm')
    f.text(80,210,'単位：百万円　縦軸は34,800から表示',28,T['ink'],'lm')
    run=0
    cols=[NV,UP,GD,TN,BR,NV]
    # totals NV, deltas in sequence
    di=0; dcols=[UP,GD,TN,BR]
    for i,(lab,v,kind,txt) in enumerate(steps):
        cx=x0+step*(i+.5)
        if kind=='total':
            lo,hi=ymin,v; run=v; col=NV
        else:
            lo,hi=sorted((run,run+v)); run+=v
            col=dcols[di]; di+=1
        f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
        f.text(cx,Y(hi)-8,txt,30,T['ink'],'mb',bold=True)
        share=None
        for name,pct in D['share']:
            if name==lab: share=pct
        lines=f.wrap(lab,28,step*0.95)
        for j,l in enumerate(lines):
            f.text(cx,z+14+j*32,l,28,T['ink'],'mt',bold=True)
        if share:
            f.text(cx,z+14+len(lines)*32,share,28,col,'mt',bold=True)
        if i<n-1:
            f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    x=80
    for name,c in zip(D['names'],[NV,UP,GD]):
        f.rect(x,155,x+26,179,fill=c); f.text(x+36,167,name,28,T['ink'],'lm'); x+=280
    chip(f,1100,167,'客単価の目安は筆者計算（会社の公表値ではない）',28,GD,fg=T['ink'],anchor='l')
    lo,hi=-3,12
    z,top=620,230
    Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
    f.line(80,Y(0),1920,Y(0),T['ink'],3)
    for t in (0,4,8,12):
        if t: f.dash(80,Y(t),1920,Y(t),'#E8E0D6',2,8,6)
        f.text(70,Y(t),str(t),28,T['ink'],'rm')
    n=len(D['rows']); gstep=1840/n; bw=36
    cols=[NV,UP,GD]
    xs=[]
    for i,row in enumerate(D['rows']):
        lab,a,b,c=row
        gx=80+gstep*(i+.5); xs.append(gx)
        for k,v in enumerate((a,b,c)):
            cx=gx+(k-1)*50
            col=cols[k] if v>=0 else DN
            f.rect(cx-bw/2,Y(v) if v>=0 else Y(0),cx+bw/2,Y(0) if v>=0 else Y(v),fill=col)
        for j,l in enumerate(f.wrap(lab,28,gstep*0.95)):
            f.text(gx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    # number table so same-height labels do not collide
    ty=720
    for r,(name,c) in enumerate(zip(D['names'],cols)):
        yy=ty+r*36
        f.text(80,yy,name,28,c,'lm',bold=True)
        for i,row in enumerate(D['rows']):
            f.text(xs[i],yy,sign(row[r+1]),28,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
