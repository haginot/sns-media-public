from sk import *
SL='S13-seven-i-fy2026'
T=dict(bg='#7A2E2A',panel='#FFF7EC',ink='#2B1A14',ttl='#FFF7EC',acc='#D2652B')
OR='#E07A2E'; GN='#2F7A4F'; RD='#B3302A'; GY='#9A948C'
def deco(f):
    f.rect(0,1040,2000,1125,fill='#4A1D1A')
    for x in range(0,2000,140): f.rect(x,1040,x+70,1052,fill=OR)
    f.rect(1700,0,1990,16,fill=OR); f.rect(1700,16,1990,26,fill=GN); f.rect(1700,26,1990,36,fill=RD)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,1020)
    pts=D['pts']; n=len(pts); x0,x1=230,1800; xs=[x0+i*(x1-x0)/(n-1) for i in range(n)]
    def Y(v): return 650-(v-12200)*0.62
    for v in (12300,12500,12700,12900): f.line(x0-30,Y(v),x1+60,Y(v),'#EEE3D2',2); f.text(x0-40,Y(v),f'{v:,}',28,T['ink'],'rm')
    for i in range(n-1):
        a=(xs[i],Y(pts[i][1])); b=(xs[i+1],Y(pts[i+1][1]))
        (f.dash(a[0],a[1],b[0],b[1],OR,5,14,10) if i==n-2 else f.line(a[0],a[1],b[0],b[1],GN,6))
    for i,(x,(d,v)) in enumerate(zip(xs,pts)):
        fc=i==n-1
        f.circle(x,Y(v),12,fill=T['panel'] if fc else GN,outline=OR if fc else None,width=4)
        f.text(x,Y(v)-22,f'{v:,}店',32,T['ink'],'mb',bold=True)
        f.text(x,700,d,28,T['ink'],'mt',bold=True)
    f.text(xs[-1]+40,Y(pts[-1][1])+28,D['fc'],28,OR,'rt',bold=True)
    f.text(80,770,D['h1t'],30,T['ink'],'lt',bold=True)
    for k,(l,v) in enumerate(D['h1']):
        y=820+k*60; f.text(200,y+22,l,28,T['ink'],'rm',bold=True)
        f.rect(220,y,220+v*2.4,y+44,fill=GN if k==0 else RD); f.text(230+v*2.4,y+22,f'{v}店',30,T['ink'],'lm',bold=True)
    notes(f,D['notes'],1240,800,28,690,T['ink'],lh=1.3)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,1020)
    cols={'不採算店閉店':RD,'ガソリン卸売転換':OR,'資料に内訳なし':GY}
    x=80
    for k,c in cols.items(): f.rect(x,170,x+30,196,fill=c); x=f.tw(k,28)+x+60; f.text(x-f.tw(k,28)-20,183,k,28,T['ink'],'lm')
    bx=420; W=1450; sc=W/645
    for i,(lab,segs) in enumerate(D['bars']):
        y=270+i*230; x=bx
        f.text(bx-20,y+60,lab,32,T['ink'],'rm',bold=True)
        for n,v in segs:
            w=v*sc; f.rect(x,y,x+w,y+120,fill=cols[n],outline=T['panel'],width=3)
            f.text(x+w/2,y+60,f'{v}店',34 if w>100 else 28,'#fff','mm',bold=True); x+=w
        f.text(x+10,y+60,'',28,T['ink'],'lm')
    f.text(bx,760,'計画の内訳は 200＋350＋95＝645、上期は 162＋79＋49＝290',30,T['ink'],'lt',bold=True)
    notes(f,D['notes'],80,830,28,1840,T['ink'],lh=1.3)
    return f
