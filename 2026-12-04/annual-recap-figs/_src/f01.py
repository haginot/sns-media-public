from figlib import *
SL='01-saks-global-ch11'
INK='#16140F'; GOLD='#B08A3E'; GOLDL='#E8D9B0'; GREY='#8A8578'; PAPER='#F8F4EA'
def fig1(D):
    f = Fig(PAPER, *paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=INK)
    f.text(70,48,D['title'],60,INK,bold=True,serif=True)
    x0=100; tot=sum(b['v'] for b in D['bar']); unit=1380/tot; y0=250; bh=120
    cols=[(INK,'#fff'),(GOLD,'#fff'),('#C9C4B6',INK)]
    x=x0; pos=[]
    for b,(c,tc) in zip(D['bar'],cols):
        w=b['v']*unit; f.rect(x,y0,x+w,y0+bh,fill=c); pos.append((x,x+w)); x+=w
    for a,b in pos[:-1]: f.line(b,y0,b,y0+bh,PAPER,3)
    for (a,b),bar,(c,tc) in zip(pos,D['bar'],cols):
        f.text((a+b)/2,y0+bh/2,bar['label'],46 if bar['v']>3 else 40,tc,'mm',bold=True)
    bx0,bx1=pos[0][0],pos[1][1]; by=y0-26
    f.line(bx0,by,bx1,by,INK,3); f.line(bx0,by,bx0,by+14,INK,3); f.line(bx1,by,bx1,by+14,INK,3)
    f.text((bx0+bx1)/2,by-14,D['bracket'],38,INK,'ms',bold=True)
    ly=y0+bh+22
    f.text(pos[0][0],ly,D['dip_note'][0],32,INK,bold=True); f.text(pos[0][0],ly+42,D['dip_note'][1],30,'#444')
    f.text(pos[1][0],ly,D['reemerge_note'][0],32,'#7A5C1C',bold=True); f.text(pos[1][0],ly+42,D['reemerge_note'][1],30,'#444')
    cxm=(pos[2][0]+pos[2][1])/2
    f.line(cxm,y0+bh,cxm,ly+70,GREY,2)
    f.text(pos[2][1],ly+74,D['abl_note'][0],32,'#444','ra'); f.text(pos[2][1],ly+114,D['abl_note'][1],32,INK,'ra',bold=True)
    nx=1560
    f.rect(nx,y0-60,1930,y0+bh+40,fill='#fff',outline=GOLD,width=3)
    f.text(nx+24,y0-38,D['company_box'][0],32,'#444'); f.text(nx+24,y0+2,D['company_box'][1],50,INK,bold=True)
    f.para(nx+24,y0+70,D['company_box'][2],28,330,'#444',lh=1.3)
    ty=640
    f.text(70,ty-100,D['timeline_title'],38,INK,bold=True)
    f.line(75,ty,1925,ty,INK,4)
    cw=440; gap=30
    for i,c in enumerate(D['timeline']):
        xl=75+i*(cw+gap); cx=xl+cw/2
        f.circle(cx,ty,15,fill=INK if i<3 else GOLD); f.circle(cx,ty,6,fill=PAPER)
        f.line(cx,ty+15,cx,ty+52,GREY,2)
        f.rect(xl,ty+52,xl+cw,ty+340,fill='#fff',outline=GOLDL if i<3 else GOLD,width=3)
        f.text(xl+22,ty+66,c['date'],36,INK,bold=True)
        yy=ty+120
        for t_,b_ in c['lines']:
            f.text(xl+22,yy,t_,30,INK if b_ else '#333',bold=bool(b_)); yy+=40
    f.source(D['source'])
    return f
def fig2(D):
    f = Fig(PAPER, *paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=INK)
    f.text(70,48,D['title'],60,INK,bold=True,serif=True)
    f.text(70,128,D['subtitle'],34,'#555')
    # left panel
    lx=70; lw=1190
    f.rect(lx,200,lx+lw,1050,fill='#fff',outline=GOLDL,width=3)
    f.text(lx+30,222,D['left_head'],40,INK,bold=True)
    # legend
    lgx=lx+30; 
    for i,(t,c) in enumerate(zip(D['legend'],(INK,GOLD))):
        f.rect(lgx,296,lgx+34,330,fill=c); f.text(lgx+46,294,t,32,'#333'); lgx+=46+f.tw(t,32)+50
    unit=36; bx=lx+310; y=390
    for b in D['bars']:
        f.text(bx-24,y+45,b['name'],34,INK,'rm',bold=True)
        wa=b['a']*unit; wb=b['b']*unit
        if b['a']: f.rect(bx,y,bx+wa,y+90,fill=INK); f.text(bx+wa/2,y+45,str(b["a"]),38,'#fff','mm',bold=True)
        if b['b']: f.rect(bx+wa,y,bx+wa+wb,y+90,fill=GOLD); f.text(bx+wa+wb/2,y+45,str(b["b"]),38,'#fff','mm',bold=True)
        if wa+wb==0: f.line(bx,y,bx,y+90,INK,4)
        f.text(bx+wa+wb+22,y+45,b['total'],36,INK,'lm',bold=True)
        y+=130
    f.line(bx,370,bx,y-20,INK,3)
    f.rect(lx+30,820,lx+lw-30,1030,fill=PAPER)
    f.text(lx+54,836,D['calc'][0],32,INK,bold=True)
    f.text(lx+54,882,D['calc'][1],32,INK)
    f.dashrect(lx+54,934,lx+lw-54,1014,GREY,2)
    f.text(lx+74,952,D['caveat'],30,'#444')
    # right panel
    rx=1300; rw=630
    f.rect(rx,200,rx+rw,1050,fill='#fff',outline=GOLDL,width=3)
    f.text(rx+30,222,D['right_head'],40,INK,bold=True)
    y=330
    for i,fl in enumerate(D['flow']):
        f.rect(rx+40,y,rx+rw-40,y+290,fill=PAPER,outline=GOLD if i else GREY,width=4)
        f.text(rx+70,y+22,fl['date'],34,'#555',bold=True)
        f.text(rx+70,y+70,fl['big'],72 if i else 60,INK,bold=True)
        f.para(rx+70,y+170,fl['sub'],30,rw-140,'#333',lh=1.35)
        if i==0: 
            f.arrow(rx+rw/2,y+290,rx+rw/2,y+350,INK,4,20); y+=360
    f.source(D['source'])
    return f
