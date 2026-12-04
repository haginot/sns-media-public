from hx import *
SL='10-skylark-shinpachi'
BG='#FFF4D2'; INK='#2B2118'; VER='#D2402A'; SLATE='#3F5F7F'; DOT='#EBD79A'
def frame(f):
    for y in range(60,H,54): f.dash(70,y,W-30,y,DOT,2,6,8) if y>0 and False else None
    f.rect(0,0,56,H,fill='#F6E4A0')
    for y in range(40,H,70): f.circle(28,y,11,fill=BG)
    f.line(56,0,56,H,INK,3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],110,40,48,INK,maxw=1800)
    f.rect(110,112,W-70,116,fill=INK)
    # chips
    cs=[(D['chip_s'],VER,110),(D['chip_t'],SLATE,1030)]
    for c,col,x in cs:
        f.rect(x,140,x+890,236,fill=col)
        f.text(x+24,170,c['name'],36,'#fff','lm',bold=True)
        f.text(x+24+f.tw(c['name'],36,True)+28,170,c['price'],36,'#fff','lm',bold=True)
        f.text(x+24,210,c['sub'],30,'#fff','lm')
    # panels
    px=[110,780,1450]; pw=480
    for pi,p in enumerate(D['panels']):
        x=px[pi]
        f.rect(x-20,266,x+pw+80,810,outline=INK,width=3)
        f.text(x,296,p['head'],34,INK,'lm',bold=True)
        f.text(x,336,'（'+p['unit']+'）' if pi==0 else p['unit'],28,'#444','lm')
        for i,(v,l) in enumerate(zip(p['vals'],p['labels'])):
            y=400+i*200; col=(VER,SLATE)[i]
            f.text(x,y,D['names'][i],32,INK,'lm',bold=True)
            w=v/p['max']*370
            f.rect(x,y+24,x+w,y+124,fill=col)
            f.text(x+w+14,y+74,l,38,INK,'lm',bold=True)
    notes(f,D['notes'],110,845,30,1800,INK)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],110,40,48,INK,maxw=1800)
    f.rect(110,112,W-70,116,fill=INK)
    base=850; k=520/127; slot=285; x0=120; bw=190
    f.line(110,base,1360,base,INK,3)
    for i,b in enumerate(D['bars']):
        cx=x0+slot*i+bw/2+20; h=b['v']*k; plan=b['kind']=='plan'
        if plan:
            f.rect(cx-bw/2,base-h,cx+bw/2,base,fill=BG,outline=VER,width=4)
            f.hatch(cx-bw/2+4,base-h+4,cx+bw/2-4,base-4,'#F2C9BE',step=18,width=3)
            f.rect(cx-bw/2,base-h,cx+bw/2,base-h+5,fill=BG)
            f.dashrect(cx-bw/2,base-h,cx+bw/2,base,VER,4,16,10)
        else:
            f.rect(cx-bw/2,base-h,cx+bw/2,base,fill=VER)
        f.text(cx,base-h-12,b['txt']+('（予定）' if plan else ''),36,INK,'ms',bold=True)
        for m,l in enumerate(b['label'].split('\n')): f.text(cx,base+14+m*36,l,32,INK,'ma',bold=True)
        for m,l in enumerate(f.wrap(b['src'],28,slot-30)): f.text(cx,base+98+m*34,l,28,'#444','ma')
    # legend
    f.rect(130,160,160,190,fill=VER); f.text(172,175,D['legend_actual'],30,INK,'lm')
    f.dashrect(480,160,510,190,VER,3,8,5); f.text(522,175,D['legend_plan'],30,INK,'lm')
    # notes at right
    nx=1410; y=170
    f.rect(nx-30,150,W-50,900,outline=INK,width=3)
    for l in D['notes']:
        y=f.para(nx,y+6,'※'+l,28,W-100-nx,INK,lh=1.4)+14
    return f
