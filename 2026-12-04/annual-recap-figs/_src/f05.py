from figlib import *
SL='05-seiyu-trial-conversion'
BG='#FFF4CF'; RED='#D4281F'; BLUE='#1D4E9E'; TAN='#D9CFA8'; INK='#1A1713'
def head(f,D):
    f.rect(0,0,W,120,fill=RED)
    f.text(70,62,D['title'],62,'#FFF',anchor='lm',bold=True)
    f.text(70,150,D['subtitle'],34,'#444')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    x0=520; unit=1000/D['max']
    lx=70; ly=210
    cols=[RED,TAN,BLUE]
    for i,t in enumerate(D['legend']):
        if i<3: f.rect(lx,ly,lx+30,ly+30,fill=cols[i])
        else: f.dashrect(lx,ly,lx+30,ly+30,INK,3,8,5)
        f.text(lx+42,ly-4,t,28,'#222'); lx+=42+f.tw(t,28)+36
    y=275; bh=80
    f.text(70,y,D['group1'],38,INK,bold=True); y+=60
    for b in D['bars1']:
        f.text(x0-22,y+bh/2,b['name'],36,INK,'rm',bold=True)
        wh=b['hit']*unit; wo=b['other']*unit
        f.rect(x0,y,x0+wh,y+bh,fill=RED); f.rect(x0+wh,y,x0+wh+wo,y+bh,fill=TAN)
        f.line(x0+wh,y,x0+wh,y+bh,BG,3)
        f.text(x0+wh/2,y+bh/2,b['hit_label'],40,'#fff','mm',bold=True)
        f.text(x0+wh+wo/2,y+bh/2,b['other_label'],36,INK,'mm',bold=True)
        # dashed update
        u=b['upd']; xu=x0+u['to']*unit; f.dashrect(x0+wh,y-6,xu,y+bh+6,INK,3,10,6)
        f.text(xu+14,y+bh/2,b['total_label'],38,INK,'lm',bold=True) if False else None
        f.text(x0+(wh+wo)+18,y+bh/2,b['total_label'],40,INK,'lm',bold=True)
        f.text(xu,y-12,u['t'],28,INK,'ms')
        f.text(x0,y+bh+10,b['sub'],28,'#333')
        y+=bh+80
    y+=4
    f.text(70,y,D['group2'],38,INK,bold=True); y+=60
    for b in D['bars2']:
        f.text(x0-22,y+bh/2,b['name'],36,INK,'rm',bold=True)
        w=b['v']*unit; f.rect(x0,y,x0+w,y+bh,fill=BLUE)
        f.text(x0+w/2,y+bh/2,b['label'],36,'#fff','mm',bold=True)
        e=x0+w
        if 'upd' in b:
            xu=x0+b['upd']['to']*unit; f.dashrect(e,y-6,xu,y+bh+6,INK,3,10,6); e=xu
            f.text(e+18,y+bh/2-22,'12月1日の更新で50店',28,INK,'lm',bold=True) 
            f.text(e+18,y+bh/2+22,b['note'],28,'#333','lm')
        y+=bh+34
    f.text(70,y+4,D['note'],26,'#333') if False else None
    f.para(70,y+4,D['note'],28,1860,'#333',lh=1.3)
    f.source(D['source'])
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); head(f,D)
    top=300; bot=850; k=(bot-top)/D['axis_max']; x0=140; slot=300; bw=210
    for p in range(0,801,200):
        y=bot-p*k; f.line(x0,y,1480,y,'#E3D8AC' if p else INK,2 if p else 4); f.text(x0-14,y,str(p),28,'#555','rm')
    f.text(x0-14,top-60,'億円',28,'#555','rm')
    run=0; prev=None
    for i,s in enumerate(D['steps']):
        cx=x0+110+i*slot+bw/2-50
        if s['kind']=='start': y0,y1=0,s['v']; run=s['v']; c=BLUE
        elif s['kind']=='up': y0,y1=run,run+s['v']; run+=s['v']; c=BLUE
        elif s['kind']=='down': y0,y1=run-s['v'],run; run-=s['v']; c=RED
        else: y0,y1=0,s['v']; c='#222'
        assert abs(run-s['v'])<1e-9 if s['kind']=='end' else True
        yt=bot-y1*k; yb=bot-y0*k
        f.rect(cx-bw/2,yt,cx+bw/2,yb,fill=c)
        f.text(cx,yt-14,s['label'],42,INK,'ms',bold=True)
        f.text(cx,bot+16,s['name'],38,INK,'ma',bold=True)
        f.text(cx,bot+64,s['sub'],28,'#444','ma')
        if prev is not None: f.dash(prev[0]+bw/2,prev[1],cx-bw/2,prev[1],'#777',2,8,6)
        prev=(cx, bot-(run if s['kind']!='down' else run)*k)
        if s['kind'] in ('start','up'): prev=(cx,bot-run*k)
        if s['kind']=='down': prev=(cx,bot-run*k)
    f.text(70,960,D['calc'],34,INK,bold=True)
    # right notes
    f.dashrect(1510,300,1930,800,INK,3,12,8)
    yy=325
    for t in D['notes']:
        for l in [m for part in t.split('\n') for m in f.wrap(part,30,370)]: f.text(1530,yy,l,30,'#222'); yy+=40
        yy+=24
    f.source(D['source'])
    return f
