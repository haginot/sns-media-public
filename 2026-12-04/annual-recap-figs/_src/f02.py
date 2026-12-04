from figlib import *
SL='02-starbucks-fy28-targets'
BG='#F6F0E4'; GREEN='#1E5B45'; KRAFT='#D2A56E'; INK='#1B1B18'; GREY='#8C8576'
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=GREEN)
    f.text(70,48,D['title'],60,INK,bold=True)
    f.text(70,134,D['subtitle'],34,'#555')
    # legend
    lx=70
    for t,c in zip(D['legend'],(GREEN,KRAFT)):
        f.rect(lx,214,lx+34,248,fill=c); f.text(lx+48,212,t,32,'#333'); lx+=48+f.tw(t,32)+60
    x0=200; unit=1500/D['axis_max']; 
    # axis gridlines
    top=330; bot=860
    for p in range(0,int(D['axis_max'])+1):
        x=x0+p*unit
        f.line(x,top,x,bot,'#D9D1C0',2)
        f.text(x,bot+14,f'{p}%',32,'#555','ma')
    y=380; bh=150
    for b in D['bars']:
        f.text(x0,y-12,b['name'],36,INK,'ls',bold=True)
        wc=b['comp']*unit; wn=b['new']*unit
        f.rect(x0,y,x0+wc,y+bh,fill=GREEN); f.text(x0+wc/2,y+bh/2,D['comp_label'],42,'#fff','mm',bold=True)
        f.rect(x0+wc,y,x0+wc+wn,y+bh,fill=KRAFT); f.text(x0+wc+wn/2,y+bh/2,b['new_label'],42,INK,'mm',bold=True)
        f.line(x0+wc,y,x0+wc,y+bh,BG,3)
        f.text(x0+wc+wn+24,y+bh/2,b['sum'],60,INK,'lm',bold=True)
        y+=250
    # reference line at 5%
    xr=x0+5*unit
    f.dash(xr,top-40,xr,bot,INK,4,16,10)
    f.text(xr,top-48,D['ref_label'],36,INK,'ms',bold=True)
    # upside arrow
    f.text(70,bot+70,D['upside'],30,'#333')
    f.text(70,bot+112,D['calc'],32,INK,bold=True)
    if D.get('frame'):
        f.text(70,bot+154,D['frame'],30,'#333')
    f.source(D['source'])
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=GREEN)
    f.text(70,48,D['title'],60,INK,bold=True)
    f.text(70,134,D['subtitle'],34,'#555')
    lx=1000
    f.rect(lx,150,lx+34,184,fill=GREEN); f.text(lx+48,148,D['legend'][0],32,'#333')
    lx2=lx+48+f.tw(D['legend'][0],32)+50
    f.rect(lx2,150,lx2+34,184,fill=KRAFT,outline=GREEN,width=3); f.text(lx2+48,148,D['legend'][1],32,'#333')
    ax=190; top=250; bot=800; amax=D['axis_max']; ppd=(bot-top)/amax
    for p in range(0,5):
        y=bot-p*ppd
        f.line(ax,y,1930,y,'#D9D1C0' if p else INK,2 if p else 4)
        f.text(ax-18,y,f'{p}',34,'#555','rm')
    f.text(ax-18,top-34,'ドル',30,'#555','rm')
    cols=D['actual']+D['range']; n=4; slot=(1930-ax)/n; bw=210
    for i,c in enumerate(cols):
        cx=ax+slot*(i+0.5)
        if 'v' in c:
            h=c['v']*ppd; f.rect(cx-bw/2,bot-h,cx+bw/2,bot,fill=GREEN)
            f.text(cx,bot-h-14,c['label'],44,INK,'ms',bold=True)
        else:
            yl=bot-c['lo']*ppd; yh=bot-c['hi']*ppd
            f.rect(cx-bw/2,yh,cx+bw/2,yl,fill=KRAFT,outline=GREEN,width=3)
            f.dash(cx,bot,cx,yl,GREY,2,10,8)
            f.text(cx,yh-14,c['label'],44,INK,'ms',bold=True)
        f.text(cx,bot+16,c['year'],40,INK,'ma',bold=True)
        tag=c.get('tag')
        if tag: f.text(cx,bot+66,tag+('・'+c['sub'] if c.get('sub') else ''),32,'#444','ma')
        else: f.text(cx,bot+66,'実績',32,'#444','ma')
    f.text(70,925,D['notes'][0],32,'#333'); f.text(70,975,D['notes'][1],32,'#333')
    f.source(D['source'])
    return f
