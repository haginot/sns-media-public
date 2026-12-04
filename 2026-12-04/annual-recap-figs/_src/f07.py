from figlib import *
SL='07-humand-series-a'
BG='#F8F4EC'; INK='#16151A'; CORAL='#F2553F'; SLATE='#6C7A93'; TEAL='#1B7F86'
def head(f,D):
    f.rect(0,0,W,18,fill=CORAL)
    f.text(70,50,D['title'],52,INK,bold=True)
    f.rect(70,128,330,138,fill=CORAL)
    f.text(70,156,D['subtitle'],32,'#444')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    x0=560; unit=800/D['axis_max']
    y=225; bh=76
    def group(title,bars,y):
        f.text(70,y,title,40,INK,bold=True); y+=70
        for b in bars:
            f.text(x0-24,y+bh/2-20,b['name'],38,INK,'rm',bold=True); f.text(x0-24,y+bh/2+22,b['when'],28,'#555','rm')
            w=b['v']*unit; f.rect(x0,y,x0+w,y+bh,fill=CORAL if b.get('hi') else SLATE)
            if b.get('mult'):
                f.text(x0+w+24,y+bh/2-22,b['label'],42,INK,'lm',bold=True)
                f.text(x0+w+24,y+bh/2+24,b['mult'],30,'#C23B27','lm',bold=True)
            else: f.text(x0+w+24,y+bh/2,b['label'],42,INK,'lm',bold=True)
            y+=bh+22
        return y
    y=group(D['group1'],D['bars1'],y); y+=34
    y=group(D['group2'],D['bars2'],y)
    f.line(x0,215,x0,y-10,INK,3)
    yy=y+10
    for t in D['notes']: f.text(70,yy,t,28,'#333'); yy+=38
    f.source(D['source'])
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    ax=200; top=300; bot=830; k=(bot-top)/D['axis_max']
    for p in range(0,10001,2500):
        y=bot-p*k; f.line(ax,y,1930,y,'#DDD5C4' if p else INK,2 if p else 4); f.text(ax-14,y,f'{p:,}',28,'#555','rm')
    t=D['target']; ty=bot-t['v']*k
    f.dash(ax,ty,1930,ty,CORAL,5,18,10); f.text(1930,ty-46,t['label'],34,'#C23B27','ra',bold=True)
    pts=D['points']; n=len(pts); slot=(1860-ax)/n; xs=[ax+slot*(i+0.5)+40 for i in range(n)]
    ys=[bot-p['v']*k for p in pts]
    for i in range(n-1): f.line(xs[i],ys[i],xs[i+1],ys[i+1],SLATE,5)
    for p,x,y in zip(pts,xs,ys):
        f.circle(x,y,18,fill='#fff' if p['hollow'] else CORAL,outline=CORAL,width=6) if p['hollow'] else f.circle(x,y,18,fill=CORAL)
        f.text(x,y-44,p['label'],42,INK,'ms',bold=True)
        f.text(x,bot+16,p['when'],32,INK,'ma',bold=True)
        f.text(x,bot+62,p['sub'],28,'#444','ma')
    # legend
    f.circle(1320,204,12,fill=CORAL); f.text(1346,188,D['legend'][0],28,'#333')
    f.circle(1620,204,12,fill='#fff',outline=CORAL,width=5); f.text(1646,188,D['legend'][1],28,'#333')
    f.text(70,970,D['notes'][0],30,'#333'); f.text(70,1014,D['notes'][1],30,'#333')
    f.source(D['source'])
    return f
