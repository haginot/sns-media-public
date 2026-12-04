from hx import *
SL='14-starbucks-fy26-q2'
BG='#F6F3EA'; INK='#1E1E1E'; OCH='#D9A21B'; TEAL='#1F7F86'; BRICK='#B5412B'; GR='#DAD5C6'
def frame(f,D,tsize=44):
    f.rect(0,0,36,H,fill=INK)
    f.circle(18,70,10,fill=OCH); f.rect(8,110,28,130,fill=TEAL); f.poly([(8,190),(28,190),(18,170)],BRICK)
    return title(f,D['title'],76,44,tsize,INK,maxw=1850)
def sgn(v,dec=1,ints=False):
    s='＋' if v>0 else ('−' if v<0 else '')
    return s+(f'{abs(v):.0f}' if ints else f'{abs(v):.{dec}f}')
def diamond(f,cx,cy,r,fill):
    f.poly([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],fill)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    yb=frame(f,D,42)
    zero=650; k=50; x0=150; slot=300; bw=80
    t0,t1=D['tags']
    f.rect(x0,172,x0+slot*5-30,176,fill=INK); f.text(x0,200,t0,30,INK,'lm',bold=True)
    f.rect(x0+slot*5,172,x0+slot*6-10,176,fill=BRICK); f.text(x0+slot*5,200,t1,30,BRICK,'lm',bold=True)
    for v in (2,4,6,8):
        f.line(x0-20,zero-v*k,x0+slot*6-10,zero-v*k,GR,2); f.text(x0-28,zero-v*k,str(v),28,'#666','rm')
    f.line(x0-20,zero,x0+slot*6-10,zero,INK,3)
    f.dash(x0+slot*5-14,230,x0+slot*5-14,800,INK,3,12,9)
    for i,g in enumerate(D['groups']):
        cx=x0+slot*i+slot/2-10
        for j,(key,col) in enumerate((('comp',INK),('traffic',TEAL),('ticket',OCH))):
            v=g[key]; bx=cx-bw*1.5-8+j*(bw+8)
            h=abs(v)*k
            y0,y1=(zero-h,zero) if v>=0 else (zero,zero+h)
            f.rect(bx,y0,bx+bw,max(y1,y0+3),fill=col,outline=INK,width=3)
            lab=sgn(v)
            if v>=0: f.text(bx+bw/2,y0-8,lab,30,INK,'ms',bold=True)
            else: f.text(bx+bw/2,y1+8,lab,30,'#9A2B1F','ma',bold=True)
        f.text(cx,780,g['name'],34,INK,'ma',bold=True)
    lx=150; ly=850
    for n,(lab,col) in enumerate(zip((D['leg'][2],D['leg'][0],D['leg'][1]),(INK,TEAL,OCH))):
        xx=lx if n==0 else xx+36+f.tw(prev,28)+50
        prev=lab
        f.rect(xx,ly-12,xx+26,ly+12,fill=col,outline=INK,width=2); f.text(xx+36,ly,lab,28,INK,'lm')
    notes(f,D['notes'],70,890,28,1860,INK,lh=1.32)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    frame(f,D,44)
    zero=660; k=47; x0=150; slot=330; bw=92
    f.line(x0-20,zero,x0+slot*5+40,zero,INK,3)
    for v in (2,4,6,8):
        f.line(x0-20,zero-v*k,x0+slot*5+40,zero-v*k,GR,2); f.text(x0-28,zero-v*k,str(v),28,'#666','rm')
    f.dash(x0+slot*4-10+0,225,x0+slot*4-10,820,INK,3,12,9)
    cols=(INK,TEAL,OCH)
    cxs=[]
    for i,g in enumerate(D['groups']):
        gx=x0+slot*i+(40 if i==4 else 0)
        cx=gx+slot/2-30; cxs.append(cx)
        for j,(key,col) in enumerate((('comp',INK),('traffic',TEAL),('ticket',OCH))):
            v=g[key]; bx=cx-bw*1.5-8+j*(bw+8); h=v*k
            f.rect(bx,zero-h,bx+bw,zero,fill=col,outline=INK,width=3)
            f.text(bx+bw/2,zero-h-8,sgn(v,1,g.get('int')),30,INK,'ms',bold=True)
        f.text(cx,zero+18,g['name'],34,INK,'ma',bold=True)
        if g['end']: f.text(cx,zero+62,g['end'],28,'#444','ma')
    # annotations
    a0,a1=D['ann']
    xa=cxs[0]-170; xb=cxs[2]+170
    f.line(xa,205,xb,205,TEAL,5); f.line(xa,205,xa,222,TEAL,5); f.line(xb,205,xb,222,TEAL,5)
    f.text((xa+xb)/2,196,a0,32,TEAL,'mb',bold=True)
    xc,xd=cxs[3]-170,cxs[3]+170
    f.line(xc,205,xd,205,'#9A6B00',5); f.line(xc,205,xc,222,'#9A6B00',5); f.line(xd,205,xd,222,'#9A6B00',5)
    f.text((xc+xd)/2,196,a1,32,'#9A6B00','mb',bold=True)
    f.text(70,130,'世界・前年同期比（%）',30,INK,'lm',bold=True)
    lx=150; ly=790
    for n,(lab,col) in enumerate(zip(('既存店売上',D['leg'][0],D['leg'][1]),(INK,TEAL,OCH))):
        xx=lx if n==0 else xx+36+f.tw(prev,28)+50
        prev=lab
        f.rect(xx,ly-12,xx+26,ly+12,fill=col,outline=INK,width=2); f.text(xx+36,ly,lab,28,INK,'lm')
    notes(f,D['notes'],70,830,28,1860,INK,lh=1.32)
    return f
