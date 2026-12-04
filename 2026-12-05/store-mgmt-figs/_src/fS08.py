from hx import *
SL='S08-kohnan-arenza-tob'
BG='#D9D6CF'; RACK='#E06A1B'; STEEL='#5A6168'; INK='#22262A'; LEAF='#4C8B4A'; PANEL='#FFFFFF'
def rack(f):
    for x in (20,1980): f.rect(x-12,0,x+12,1125,fill=STEEL)
    for y in (0,1095): f.rect(0,y,2000,y+30,fill=RACK)
def fig1(D):
    f=Fig(BG,*paths(SL)); rack(f); f.need(*D['check'])
    title(f,D['title'],60,50,42,INK,maxw=1860)
    f.rect(50,120,1950,880,fill=PANEL,r=10,outline=STEEL,width=3)
    x0,x1=240,1500; yt,yb=210,700
    def Y(v): return yb-(v-1100)/420*(yb-yt)
    for v in (1100,1200,1300,1400,1500):
        f.line(x0,Y(v),x1+40,Y(v),'#E7E5E0',2); f.text(x0-14,Y(v),f'{v:,}円',28,INK,'rm')
    f.dash(x0,Y(1500),x1+40,Y(1500),LEAF,4,14,10); f.text(x0+10,Y(1500)-24,D['ask'],28,LEAF,'lm',bold=True)
    pts=D['pts']; n=len(pts); xs=[x0+50+i*(x1-x0-50)/(n-1) for i in range(n)]
    for i in range(n-1):
        f.line(xs[i],Y(pts[i][1]),xs[i+1],Y(pts[i][1]),RACK,6); f.line(xs[i+1],Y(pts[i][1]),xs[i+1],Y(pts[i+1][1]),RACK,6)
    for i,(x,(d,v)) in enumerate(zip(xs,pts)):
        f.circle(x,Y(v),12,fill=RACK if i<n-1 else INK)
        f.text(x-10,Y(v)-16,f'{v:,}円',30,INK,'rb',bold=True) if i<n-1 else f.text(x+20,Y(v),f'{v:,}円（第7回）',32,INK,'lm',bold=True)
        f.text(x,yb+16,d,30,INK,'mt',bold=True)
    for j,l in enumerate(D['calc']): f.text(x0-170,yb+70+j*38,l,28,INK,'lt')
    chip(f,1900,yb+70,D['acc'],28,INK,anchor='r')
    notes(f,D['notes'],60,900,28,1880,INK,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); rack(f); f.need(*D['check'])
    title(f,D['title'],60,50,42,INK,maxw=1860)
    f.rect(50,120,1950,450,fill=PANEL,r=10,outline=STEEL,width=3)
    tl=D['tl']; xs=[220+i*312 for i in range(len(tl))]
    f.line(xs[0],230,xs[-1],230,RACK,8)
    for x,(d,t) in zip(xs,tl):
        f.rect(x-14,216,x+14,244,fill=STEEL); f.text(x,195,d,32,INK,'mb',bold=True)
        for j,l in enumerate(f.wrap(t,28,290)): f.text(x,265+j*38,l,28,INK,'mt')
    f.rect(50,470,1950,850,fill=PANEL,r=10,outline=STEEL,width=3)
    f.text(90,505,'議決権の割合',30,INK,'lm',bold=True)
    cols={'コーナン':RACK,'バロー':STEEL,'その他':'#BDB8AE'}
    bx=560; W=1340
    for i,(lab,segs) in enumerate(D['bars']):
        y=550+i*140; x=bx
        f.text(bx-20,y+45,lab,30,INK,'rm',bold=True)
        for n,v,s in segs:
            w=W*v/100; f.rect(x,y,x+w,y+90,fill=cols[n],outline=PANEL,width=3)
            if w>220: f.text(x+w/2,y+45,f'{n} {s}',30,'#fff' if n!='その他' else INK,'mm',bold=True)
            else: f.text(x+w/2,y+45,s,28,INK,'mm',bold=True); f.text(x+w/2,y-8,n,28,INK,'mb',bold=True)
            x+=w
    notes(f,D['notes'],60,870,28,1880,INK,lh=1.3)
    return f
