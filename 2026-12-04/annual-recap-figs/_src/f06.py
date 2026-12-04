from figlib import *
SL='06-pizzahut-us-closures'
BG='#FFF6DC'; INK='#15130F'; BLUE='#2E62C8'; RED='#E0442A'; YEL='#FFD23F'
def head(f,D):
    f.rect(0,0,W,16,fill=INK); f.rect(0,16,W,30,fill=YEL)
    f.text(70,66,D['title'],54,INK,bold=True)
    f.text(70,140,D['subtitle'],32,'#444')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    y=205; x0=330
    for p in D['panels']:
        f.rect(70,y,1930,y+250,fill='#fff',outline=INK,width=4)
        f.text(100,y+16,p['head'],40,INK,bold=True); f.text(100+f.tw(p['head'],40,True)+12,y+24,p['unit'],30,'#444')
        mx=max(r['v'] for r in p['rows']); unit=1000/mx
        by=y+70
        for r in p['rows']:
            f.text(x0-20,by+26,r['name'],36,INK,'rm',bold=True)
            w=r['v']*unit; f.rect(x0,by,x0+w,by+52,fill=BLUE,outline=INK,width=3)
            f.text(x0+w-14,by+26,r['label'],34,'#fff','rm',bold=True)
            cx=x0+1000+40
            if r['neg']:
                f.rect(cx,by+1,cx+190,by+51,fill=RED,outline=INK,width=3,r=10); f.text(cx+95,by+26,r['yoy'],36,'#fff','mm',bold=True)
            else:
                f.rect(cx,by+1,cx+190,by+51,fill='#fff',outline=INK,width=3,r=10); f.text(cx+95,by+26,r['yoy'],36,INK,'mm',bold=True)
            by+=58
        y+=268
    f.text(70,1056,D['note'],28,'#444') if False else None
    f.text(70,y-4,D['note'],28,'#444')
    f.source(D['source'],y=1068)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    a=D['axis']; top=250; bot=800; k=(bot-top)/(a['max']-a['min']); zero=top+a['max']*k
    x0=160; n=len(D['items'])+1; slot=(1930-x0)/n; bw=120
    for v in [0,-1,-2,-3]:
        y=zero-v*k; f.line(x0,y,1930,y,'#E6DAB0' if v else INK,2 if v else 4); f.text(x0-14,y,('0' if v==0 else '▲%d'%-v),30,'#555','rm')
    f.text(x0-14,top-34,'ポイント',28,'#555','rm')
    run=0; 
    f.text(x0-14,bot+84,D['col_head'][0],28,'#555','rm'); f.text(x0-14,bot+124,D['col_head'][1],28,'#555','rm')
    for i,it in enumerate(D['items']):
        cx=x0+slot*(i+0.5); c=it['c']; y0=zero-run*k; run+=c; y1=zero-run*k
        col=RED if it.get('hi') else BLUE
        yt,yb=min(y0,y1),max(y0,y1)
        if abs(c)<1e-9: f.line(cx-bw/2,y0,cx+bw/2,y0,col,6)
        else: f.rect(cx-bw/2,yt,cx+bw/2,max(yb,yt+3),fill=col,outline=INK,width=3)
        lab=('▲%.2f'%-c) if c<0 else ('＋%.2f'%c if c>0 else '0.00')
        if c<0: f.text(cx,yb+10,lab,34,INK,'ma',bold=True)
        else:
            f.rect(cx-70,yt-52,cx+70,yt-6,fill=BG); f.text(cx,yt-10,lab,34,INK,'ms',bold=True)
        if i<len(D['items']) : f.dash(cx+bw/2,y1,cx+slot-bw/2,y1,'#777',2,8,6)
        ls=it['name'].split('\n'); yy=bot+14 if len(ls)==1 else bot+14
        for j,l in enumerate(ls): f.text(cx,bot+8+j*30,l,30,INK,'ma',bold=True)
        f.text(cx,bot+84,it['share'],28,'#333','ma'); f.text(cx,bot+124,it['g'],28,RED if it['g'].startswith('▲') else '#333','ma',bold=it['g'].startswith('▲'))
    assert abs(run-D['total']['c'])<0.01, run
    cx=x0+slot*(n-0.5); t=D['total']; y1=zero-t['c']*k
    f.rect(cx-bw/2,zero,cx+bw/2,y1,fill='#222',outline=INK,width=3)
    f.text(cx,y1+10,t['label'],36,INK,'ma',bold=True); f.text(cx,bot+8,t['name'],30,INK,'ma',bold=True)
    ry=zero+2*k
    f.dash(x0,ry,1930,ry,RED,4,16,10)
    f.line(1700,ry+6,1700,ry+120,RED,3); f.text(1900,ry+126,D['ref'],30,RED,'ra',bold=True)
    f.text(70,1000,D['note'],30,'#333')
    f.source(D['source'])
    return f
