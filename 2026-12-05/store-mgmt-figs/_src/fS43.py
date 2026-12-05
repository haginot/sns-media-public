from sk import *
SL='S43-dicks-q3'
T=dict(bg='#E4E8E2',panel='#F7FAF6',ink='#1E2C22',ttl='#1E2C22',acc='#2F5A3A',edge='#C8D2C8',ew=2)
G='#2F5A3A'; TN='#6A8A6A'; DN='#8A3A3A'; NV='#3A4A5A'
def deco(f):
    # gym locker vents in the bottom corners
    for x in (16,1910):
        for r in range(4):
            f.rect(x,1048+r*16,x+74,1048+r*16+8,fill=None,outline=G,width=2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1180,860,head='売上（千ドル、13週）')
    panel(f,T,1220,125,1960,860,head='既存店売上')
    z,top=740,260
    vmax=3800000
    Y=lambda v: z-v/vmax*(z-top)
    f.line(100,z,1140,z,T['ink'],3)
    f.rect(80,200,106,224,fill=TN); f.text(116,212,'前年',28,T['ink'],'lm')
    f.rect(240,200,266,224,fill=G); f.text(276,212,'今年',28,T['ink'],'lm')
    n=2; step=1040/n; bw=70
    for i,(lab,p,c) in enumerate(D['sales']):
        cx=100+step*(i+.5)
        f.rect(cx-80,Y(p),cx-8,Y(0),fill=TN)
        f.text(cx-88,Y(p),f'{p:,}',28,T['ink'],'rm',bold=True)
        f.rect(cx+8,Y(c),cx+80,Y(0),fill=G)
        f.text(cx+88,Y(c),f'{c:,}',28,T['ink'],'lm',bold=True)
        for j,l in enumerate(f.wrap(lab,28,240)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    # comps as cards, not a shared axis
    y=230
    for lab,now,prior,extra in D['comps']:
        f.rect(1260,y,1920,y+250,fill=T['panel'],outline=T['edge'],width=2)
        for j,l in enumerate(f.wrap(lab,28,620)):
            f.text(1290,y+30+j*32,l,28,T['ink'],'lm',bold=True)
        f.text(1290,y+110,now,40,G,'lm',bold=True)
        f.text(1290,y+160,prior,28,T['ink'],'lm')
        for j,l in enumerate(f.wrap(extra,28,620)):
            f.text(1290,y+200+j*32,l,28,T['ink'],'lm')
        y+=290
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,980,860,head="DICK'S事業")
    panel(f,T,1020,125,1960,860,head='Foot Locker事業（直営）')
    def wf(x0,x1,z,top,steps,ymin,ymax,col):
        n=len(steps); step=(x1-x0)/n; bw=step*0.5
        Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
        f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
        f.text(x0-8,Y(ymin),f'{ymin:,}',28,T['ink'],'rm')
        run=0
        for i,(lab,v,kind,txt) in enumerate(steps):
            cx=x0+step*(i+.5)
            if kind=='total':
                lo,hi=ymin,v; run=v; c=col
            else:
                lo,hi=sorted((run,run+v)); run+=v
                c=TN if v>0 else DN
            f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=c)
            f.text(cx,Y(hi)-8,txt,30,T['ink'],'mb',bold=True)
            for j,l in enumerate(lab.split('\n')):
                f.text(cx,z+14+j*32,l,28,T['ink'],'mt',bold=True)
            if i<n-1:
                f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    # DICK'S 888+10-3-1=894, ymin 860 ymax 920
    steps=[('期首',888,'total','888'),('新規',10,'delta','＋10'),('閉店',-3,'delta','−3'),('移転・転換',-1,'delta','△1'),('期末',894,'total','894')]
    f.text(70,200,'縦軸は860から表示',28,T['ink'],'lm')
    wf(80,940,700,240,steps,860,920,G)
    for j,l in enumerate(["DICK'S 644→622、Field House 42→55","House of Sport 35→47（移転・転換を含む）"]):
        f.text(70,780+j*32,l,28,T['ink'],'lm')
    steps2=[('期首',2307,'total','2,307'),('新規',21,'delta','＋21'),('閉店',-125,'delta','−125'),('期末',2203,'total','2,203')]
    f.text(1060,200,'縦軸は2,050から表示',28,T['ink'],'lm')
    wf(1100,1900,620,240,steps2,2050,2450,NV)
    for j,l in enumerate(f.wrap(D['lic'],28,860)):
        f.text(1060,700+j*32,l,28,T['ink'],'lm')
    for j,l in enumerate(f.wrap(D['tot']+'。'+D['close'],28,860)):
        f.text(1060,768+j*32,l,28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
