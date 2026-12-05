from sk import *
SL='S35-dollar-tree-q3'
T=dict(bg='#DDE6E2',panel='#F7FBF9',ink='#1E2C2A',ttl='#1E2C2A',acc='#2F6A62',edge='#C5D2CC',ew=2)
G='#2F6A62'; TR='#3A5A7A'; TK='#B07840'; DN='#8A3A3A'
def deco(f):
    # plastic basket weave along the margins
    for y in (12,1100):
        for x in range(20,1980,28):
            f.rect(x,y,x+18,y+16,fill=None,outline='#8AA89E',width=2)
            f.line(x,y,x+18,y+16,'#8AA89E',1)
    for x in (16,1970):
        for y in range(40,1080,28):
            f.rect(x,y,x+14,y+18,fill=None,outline='#8AA89E',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,980,860,head=D['heads'][0])
    panel(f,T,1020,125,1960,860,head=D['heads'][1])
    x=70
    for name,c in zip(D['names'],[G,TR,TK]):
        f.rect(x,200,x+26,224,fill=c); f.text(x+36,212,name,28,T['ink'],'lm'); x+=250
    def block(x0,x1,rows):
        lo,hi=-1.5,6.5
        z,top=760,270
        Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
        f.line(x0+40,Y(0),x1-40,Y(0),T['ink'],3)
        for t in (0,2,4,6):
            if t: f.dash(x0+40,Y(t),x1-40,Y(t),'#D5E0DA',2,8,6)
            f.text(x0+32,Y(t),str(t),28,T['ink'],'rm')
        n=len(rows); gstep=(x1-x0-80)/n
        bw=36
        cols=[G,TR,TK]
        for i,(lab,a,b,c) in enumerate(rows):
            gx=x0+40+gstep*(i+.5)
            for k,v in enumerate((a,b,c)):
                cx=gx+(k-1)*44
                col=cols[k] if v>=0 else DN
                f.rect(cx-bw/2,Y(v) if v>=0 else Y(0),cx+bw/2,Y(0) if v>=0 else Y(v),fill=col)
                if v>=0: f.text(cx,Y(v)-8,sign(v),28,T['ink'],'mb',bold=True)
                else: f.text(cx,Y(v)+8,sign(v),28,T['ink'],'mt',bold=True)
            f.text(gx,z+16,lab,28,T['ink'],'mt',bold=True)
    block(40,980,D['q3']); block(1020,1960,D['w39'])
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,1960,470)
    panel(f,T,40,490,1960,860)
    f.text(70,155,'今年の39週',30,T['ink'],'lm',bold=True)
    chip(f,400,155,D['area'],28,TK,fg=T['panel'],anchor='l')
    f.text(70,520,'前年の39週',30,T['ink'],'lm',bold=True)
    chip(f,400,520,D['plan'],28,G,fg=T['panel'],anchor='l')
    def wf(x0,x1,z,top,steps,ymin,ymax):
        n=len(steps); step=(x1-x0)/n; bw=step*0.5
        Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
        f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
        f.text(x0-8,Y(ymin),f'{ymin:,}',28,T['ink'],'rm')
        run=0
        for i,(lab,v,kind,txt) in enumerate(steps):
            cx=x0+step*(i+.5)
            if kind=='total':
                lo,hi=ymin,v; run=v
                col=G
            else:
                lo,hi=sorted((run,run+v)); run+=v
                col=TR if v>0 else DN
            f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
            f.text(cx,Y(hi)-8,txt,32,T['ink'],'mb',bold=True)
            for j,l in enumerate(lab.split('\n')):
                f.text(cx,z+14+j*32,l,28,T['ink'],'mt',bold=True)
            if i<n-1:
                f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    f.text(80,200,'単位：店　縦軸は9,200から表示',28,T['ink'],'lm')
    wf(120,1880,410,210,D['y'],9200,9700)
    f.text(80,565,'単位：店　縦軸は8,700から表示',28,T['ink'],'lm')
    wf(120,1880,790,575,D['p'],8700,9450)
    foot(f,T,D['notes'],y=900)
    return f
