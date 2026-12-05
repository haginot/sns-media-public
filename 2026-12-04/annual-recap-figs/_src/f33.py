from hx import *
SL='33-saintmarc-tsurutontan'
BG='#F3E6D4'; INK='#3A2418'; CAR='#A3522A'; TW='#8A6238'; PALE='#E8D3B6'; CREAM='#FBF3E6'; GAP='#C46A3A'; BV='#5E6B4A'; GREY='#7A6A58'
def deco(f):
    # bakery-box twine + corner flaps (new world)
    f.rect(0,0,2000,18,fill=PALE); f.rect(0,1107,2000,1125,fill=PALE)
    for x in range(40,1960,28):
        f.line(x,6,x+14,16,TW,2); f.line(x,1111,x+14,1121,TW,2)
    for (x,y,dx,dy) in ((0,0,70,70),(2000,0,-70,70),(0,1125,70,-70),(2000,1125,-70,-70)):
        f.poly([(x,y),(x+dx,y),(x,y+dy)], PALE)
        f.line(x+dx*0.15,y+dy*0.15,x+dx*0.7,y,TW,2)
        f.line(x+dx*0.15,y+dy*0.15,x,y+dy*0.7,TW,2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    chip(f,70,168,D['chip1'],28,CAR,'#fff',padx=14,pady=6)
    chip(f,70+f.tw(D['chip1'],28,True)+50,168,D['chip2'],28,BV,'#fff',padx=14,pady=6)
    x0,x1,y0=420,1680,250
    items=[
        ('pay',D['pay'],CAR,D['lab_pay'],True),
        ('sales',D['sales'],'#6A4A32',D['lab_sales'],False),
        ('bv',D['bv'],BV,D['lab_bv'],False),
    ]
    h=88; gap=36; xmax=128
    def X(v): return x0+(x1-x0)*v/xmax
    for i,(k,v,col,lab,split) in enumerate(items):
        y=y0+i*(h+gap)
        f.text(x0-16,y+h/2,lab,28,INK,'rm',bold=True)
        if split:
            xb=X(D['bv']); xf=X(D['pay'])
            f.rect(x0,y,xb,y+h,fill=BV)
            f.rect(xb,y,xf,y+h,fill=GAP)
            f.text((x0+xb)/2,y+h/2,'簿価',28,'#fff','mm',bold=True)
            f.text((xb+xf)/2,y+h/2,D['lab_gap'],28,'#fff','mm',bold=True)
            f.text(xf+16,y+h/2,'128億円',34,INK,'lm',bold=True)
        else:
            xf=X(v)
            f.rect(x0,y,xf,y+h,fill=col)
            labv=f'{v}億円'
            if xf-x0 > f.tw(labv,32,True)+24:
                f.text((x0+xf)/2,y+h/2,labv,32,'#fff','mm',bold=True)
            else:
                f.text(xf+16,y+h/2,labv,32,INK,'lm',bold=True)
        f.line(x0,y+h,x1,y+h,PALE,2)
    # axis ticks
    ay=y0+3*(h+gap)-gap+8
    f.line(x0,ay,x1,ay,INK,2)
    for t in (0,20,40,60,80,100,120,128):
        x=X(t); f.line(x,ay,x,ay+8,INK,2)
        f.text(x,ay+12,str(t) if t!=128 else '128',28,GREY,'mt')
    f.text(x1+20,ay+12,'億円',28,GREY,'lt')
    notes(f,D['notes'],70,880,28,1860,INK,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    f.text(70,175,'総資産 '+D['assets']+'　／　純資産 '+D['equity']+'（2026年9月末）',30,INK,'lt',bold=True)
    yb,yt=820,230
    def Y(v): return yb-(yb-yt)*v/50
    f.line(280,yt,280,yb,INK,2)
    for t in (0,10,20,30,40,46.8,50):
        y=Y(t); f.line(272,y,280,y,INK,2)
        lab='46.8' if t==46.8 else f'{t:g}'
        f.text(264,y,lab,28,GREY,'rm')
    f.text(280,yt-8,'％',28,GREY,'rb')
    # actual
    x=520; w=280
    f.rect(x,Y(D['r0']),x+w,yb,fill=CAR)
    f.text(x+w/2,Y(D['r0'])-12,D['val0'],40,INK,'mb',bold=True)
    f.text(x+w/2,yb+16,D['lab0'],30,INK,'mt',bold=True)
    # trial hatched dashed
    x=1060
    y1=Y(D['r1'])
    f.rect(x,y1,x+w,yb,fill=PALE,outline=CAR,width=3)
    f.hatch(x+4,y1+4,x+w-4,yb-4,CAR,step=16,width=3)
    f.dashrect(x,y1,x+w,yb,CAR,3,16,10)
    f.text(x+w/2,y1-12,D['val1'],40,INK,'mb',bold=True)
    f.text(x+w/2,yb+16,D['lab1'],30,INK,'mt',bold=True)
    f.text(x+w/2,yb+52,D['sub1'],28,CAR,'mt',bold=True)
    # 100? no, ratio chart 0 baseline is correct
    notes(f,D['notes'],70,920,28,1860,INK,lh=1.28)
    return f
