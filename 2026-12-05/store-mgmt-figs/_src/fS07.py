from hx import *
SL='S07-yum-pizzahut-review'
BG='#8E4A32'; BR='#7C3E29'; CREAM='#FBF1DE'; INK='#3A2014'; TOM='#B5402A'; BASIL='#4E7A3A'; CHEESE='#E9B949'
def brick(f):
    for r,y in enumerate(range(0,1125,56)):
        off=0 if r%2 else 60
        for x in range(-off,2000,120): f.rect(x+3,y+3,x+117,y+53,fill=BR)
def fig1(D):
    f=Fig(BG,*paths(SL)); brick(f); f.need(*D['check'])
    f.rect(30,20,1970,110,fill=CREAM,r=12); title(f,D['title'],60,40,42,INK,maxw=1860)
    f.rect(30,140,1970,820,fill=CREAM,r=16)
    bx=360; sc=5.6; cols=[TOM,CHEESE,BASIL]
    for i,(n,v,lab,src) in enumerate(D['rows']):
        y=200+i*190
        f.text(bx-24,y+60,n,40,INK,'rm',bold=True)
        f.rect(bx,y+10,bx+v*sc,y+110,fill=cols[i],r=8)
        f.text(bx+v*sc+20,y+45,lab,44,INK,'lm',bold=True)
        f.text(bx+v*sc+20,y+95,src,28,INK,'lm')
    chip(f,bx,760,D['ratio'],30,TOM)
    f.rect(30,840,1970,1000,fill=CREAM,r=16)
    notes(f,D['notes'],60,860,28,1880,INK,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); brick(f); f.need(*D['check'])
    f.rect(30,20,1970,110,fill=CREAM,r=12); title(f,D['title'],60,40,42,INK,maxw=1860)
    f.rect(30,140,1970,520,fill=CREAM,r=16)
    xs=[250,750,1250,1720]
    f.line(xs[0],260,xs[-1],260,INK,6)
    for i,(x,(d,t)) in enumerate(zip(xs,D['tl'])):
        done=i>=2
        f.circle(x,260,22,fill=TOM if done else CREAM,outline=TOM,width=5)
        f.text(x,220,d,32,INK,'mb',bold=True); f.text(x,300,t,30,TOM if done else INK,'mt',bold=True)
    for j,l in enumerate(f.wrap(D['deal'],28,1840)): f.text(70,400+j*40,l,28,INK,'lt')
    f.rect(30,545,960,905,fill=CREAM,r=16); f.rect(1000,545,1970,905,fill=CREAM,r=16)
    f.text(70,585,'10-Qの金額',30,INK,'lm',bold=True)
    for i,(a,b,c) in enumerate(D['q']):
        y=640+i*90; f.text(70,y,a,30,INK,'lm',bold=True); f.text(400,y,b,30,TOM,'lm',bold=True); f.text(400,y+40,c,28,INK,'lm')
    chip(f,70,830,D['total'],28,TOM)
    f.text(1040,585,'中国本土を除くピザハット',30,INK,'lm',bold=True)
    for i,(a,b,v) in enumerate(D['cmp']):
        y=640+i*110; f.text(1040,y,a,28,INK,'lm',bold=True)
        f.rect(1040,y+24,1040+v*40,y+74,fill=TOM if i==0 else CHEESE,r=6); f.text(1040+v*40+16,y+49,b,32,INK,'lm',bold=True)
    f.rect(30,930,1970,1050,fill=CREAM,r=12); notes(f,D['notes'],60,945,28,1880,INK,lh=1.3)
    return f
