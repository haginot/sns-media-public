from hx import *
SL='28-brown-forman-sazerac'
BG='#2A1A11'; PAR='#F1E3C6'; INK='#2A1A11'; AMB='#D98A1E'; BRN='#8A4B24'; COP='#B5532A'; HOOP='#6B4426'; CRM='#FFF4DC'
def barrel(f):
    for y in (60,1066):
        f.rect(0,y,2000,y+14,fill=HOOP)
        for x in range(30,2000,110): f.circle(x,y+7,4,fill='#C9965A')
def panel(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=PAR,r=14); f.rect(x0+8,y0+8,x1-8,y1-8,outline=BRN,width=2,r=8)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); barrel(f)
    title(f,D['title'],60,84,40,CRM,maxw=1880)
    panel(f,50,170,1950,730)
    x0=110; W=1780
    A=D['A']; B=D['B']; tot=A['v']+B['v']; wa=W*A['v']/tot
    f.text(x0,208,D['all_head'],30,INK,'lm',bold=True)
    yt=232; ht=90
    f.rect(x0,yt,x0+wa,yt+ht,fill=AMB,outline=INK,width=3); f.rect(x0+wa,yt,x0+W,yt+ht,fill=BRN,outline=INK,width=3)
    f.text(x0+wa/2,yt+30,A['n'],28,INK,'mm',bold=True); f.text(x0+wa/2,yt+64,A['t'],28,INK,'mm')
    f.text(x0+wa+(W-wa)/2,yt+30,B['n'],28,CRM,'mm',bold=True); f.text(x0+wa+(W-wa)/2,yt+64,B['t'],28,CRM,'mm')
    yb=545; hb=110; ytb=yt+ht
    f.poly([(x0,ytb),(x0+wa,ytb),(x0+W,yb),(x0,yb)],'#E9CF9C')
    f.line(x0+wa,ytb,x0+W,yb,AMB,3)
    wp=W*D['wpb']['v']/tot
    f.line(x0,ytb+14,x0+wp,ytb+14,COP,5); f.line(x0,ytb+4,x0,ytb+14,COP,5); f.line(x0+wp,ytb+4,x0+wp,ytb+14,COP,5)
    f.text(x0+10,ytb+42,D['wpb_all'],28,INK,'lm',bold=True)
    A_=A['v']; xx=x0; cols=[COP,'#E8A64A','#D8C9A5']
    for s,c in zip(D['segs'],cols):
        w=W*s['v']/A_
        f.rect(xx,yb,xx+w,yb+hb,fill=c,outline=INK,width=3)
        f.text(xx+w/2,yb+hb/2-18 if s['t'] else yb+hb/2,s['n'],30,CRM if c==COP else INK,'mm',bold=True)
        if s['t']: f.text(xx+w/2,yb+hb/2+22,s['t'],30,CRM if c==COP else INK,'mm')
        xx+=w
    wpw=W*(D['segs'][0]['v']+D['segs'][1]['v'])/A_
    f.line(x0,yb-14,x0+wpw,yb-14,COP,5); f.line(x0,yb-14,x0,yb,COP,5); f.line(x0+wpw,yb-14,x0+wpw,yb,COP,5)
    f.text(x0+wpw/2,yb-30,D['wpb']['n']+'　'+D['wpb']['t']+'＝'+D['wpb']['share'],30,COP,'mb',bold=True)
    f.text(x0+W,yb+hb+34,D['callout'],32,INK,'rm',bold=True)
    notes(f,D['notes'],60,755,28,1880,CRM,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); barrel(f)
    title(f,D['title'],60,84,46,CRM,maxw=1880)
    panel(f,50,170,980,710); panel(f,1020,170,1950,710)
    f.text(90,208,D['left_head'],32,INK,'lm',bold=True); f.text(1060,208,D['right_head'],32,INK,'lm',bold=True)
    k=560/32; y=245; x0=90
    for r in D['left']:
        f.text(x0,y,r['n'],28,INK,'lm',bold=(r['k']=='rep'))
        w=r['v']*k; col={'a':AMB,'b':BRN,'rep':INK}[r['k']]
        f.rect(x0,y+22,x0+w,y+70,fill=col,outline=INK,width=2)
        if r['k']=='rep': f.hatch(x0+2,y+24,x0+w-2,y+68,'#7C5A3A',step=14,width=3)
        f.text(x0+w+14,y+46,r['t'],34,INK,'lm',bold=True)
        y+=98
    chip(f,x0,y-8,D['prem'],28,COP,CRM,padx=14,pady=6)
    k2=620/146.8; x1=1060
    r1=D['r1']; r2=D['r2']
    f.text(x1,250,r1['n'],28,INK,'lm')
    wa=r1['a']*k2; wb=r1['b']*k2
    f.rect(x1,272,x1+wa,320,fill=AMB,outline=INK,width=2); f.rect(x1+wa,272,x1+wa+wb,320,fill=BRN,outline=INK,width=2)
    f.text(x1+wa+wb+14,296,r1['t'],34,INK,'lm',bold=True)
    f.text(x1+wa/2,332,r1['ta'].rsplit(' ',1)[0],28,INK,'mt'); f.text(x1+wa/2,364,r1['ta'].rsplit(' ',1)[1],28,INK,'mt',bold=True)
    f.text(x1+wa+wb/2,332,r1['tb'].rsplit(' ',1)[0],28,INK,'mt'); f.text(x1+wa+wb/2,364,r1['tb'].rsplit(' ',1)[1],28,INK,'mt',bold=True)
    f.text(x1,470,r2['n'],28,INK,'lm',bold=True)
    w=r2['v']*k2; f.rect(x1,492,x1+w,540,fill=INK,outline=INK,width=2); f.hatch(x1+2,494,x1+w-2,538,'#7C5A3A',step=14,width=3)
    f.text(x1,566,r2['t'],34,INK,'lm',bold=True)
    notes(f,D['notes'],60,735,28,1880,CRM,lh=1.28)
    return f
