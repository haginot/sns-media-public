from hx import *
SL='17-target-q1'
BG='#FBFBF6'; RULE='#CADCEF'; MARG='#E37B7B'; PEN='#1F3A8A'; ORG='#E8821E'; INK='#1C2340'; PALE='#9FB4D8'
def frame(f,D):
    for y in range(190,H,48): f.line(0,y,W,y,RULE,2)
    f.line(120,0,120,H,MARG,3); f.line(128,0,128,H,MARG,2)
    for y in range(90,H,230): f.circle(52,y,16,fill='#E7E4D8',outline='#B9B6A6',width=3)
    title(f,D['title'],160,44,46,PEN,maxw=1760)
def sg(v): return ('＋' if v>0 else '−')+f'{abs(v):.1f}'
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.text(160,140,D['unit'],28,'#444','lm')
    z=570; k=40
    f.text(160,196,D['head_l'],34,INK,'lm',bold=True)
    f.line(160,z,1080,z,INK,3)
    f.line(1130,180,1130,830,MARG,2) if False else None
    for i,p in enumerate(D['periods']):
        cx=330+i*380; bw=190
        t,c=p['traffic'],p['ticket']
        # traffic
        y0=z; y1=z-t*k
        f.rect(cx-bw/2,min(y0,y1),cx+bw/2,max(y0,y1),fill=PEN,outline=INK,width=3)
        f.text(cx,(y0+y1)/2,'客数 '+sg(t),30,'#fff','mm',bold=True)
        y2=y1-c*k
        f.rect(cx-bw/2,min(y1,y2),cx+bw/2,max(y1,y2),fill=ORG,outline=INK,width=3)
        f.text(cx,(y1+y2)/2,'客単価 '+sg(c),28,INK,'mm',bold=True)
        # comp marker
        yc=z-p['comp']*k
        f.line(cx-bw/2-14,yc,cx+bw/2+14,yc,INK,4)
        f.poly([(cx+bw/2+40,yc),(cx+bw/2+26,yc-14),(cx+bw/2+12,yc),(cx+bw/2+26,yc+14)],INK) if False else None
        lab='既存店 '+sg(p['comp'])+'%'
        f.text(cx+bw/2+24,yc+(-24 if p['comp']>0 else 24),lab,30,INK,'lm',bold=True)
        f.text(cx,795,p['name'],34,INK,'ma',bold=True)
    # legend left
    lx=170; ly=236
    cols=(PEN,ORG,None)
    for n,(lab) in enumerate(D['leg_l']):
        xx=lx+n*200
        if n<2: f.rect(xx,ly-12,xx+26,ly+12,fill=cols[n],outline=INK,width=2)
        else: f.line(xx-4,ly,xx+30,ly,INK,5)
        f.text(xx+40,ly,lab,28,INK,'lm')
    # right
    f.line(1130,180,1130,800,MARG,2)
    f.text(1170,196,D['head_r'],34,INK,'lm',bold=True)
    zr=570; kr=30
    f.line(1160,zr,1930,zr,INK,3)
    for i,g in enumerate(D['chan']):
        cx=1330+i*400
        for j,(v,col) in enumerate(((g['v25'],PALE),(g['v26'],PEN))):
            bx=cx-130+j*135; h=abs(v)*kr
            y0,y1=(zr-h,zr) if v>=0 else (zr,zr+h)
            f.rect(bx,y0,bx+120,y1,fill=col,outline=INK,width=3)
            if v>=0: f.text(bx+60,y0-8,sg(v),30,INK,'ms',bold=True)
            else: f.text(bx+60,y1+8,sg(v),30,'#A12020','ma',bold=True)
        f.text(cx,795,g['name'],34,INK,'ma',bold=True)
    lx=1180; ly=236
    for n,lab in enumerate(D['leg_r']):
        xx=lx+n*230
        f.rect(xx,ly-12,xx+26,ly+12,fill=(PALE,PEN)[n],outline=INK,width=2); f.text(xx+38,ly,lab,28,INK,'lm')
    notes(f,D['notes'],160,865,28,1740,INK,lh=1.4)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.text(160,150,D['head_l'],34,INK,'lm',bold=True)
    x0=160; wmax=860; y=230
    sl=[]
    for i,b in enumerate(D['bars']):
        yy=y+i*130; w=wmax*b['net']/25443.0*(1 if True else 1)
        wm=w*b['merch']/b['net']
        f.text(x0,yy,b['name']+'（Net sales '+fmt(b['net'])+'）',30,INK,'lm',bold=True)
        f.rect(x0,yy+24,x0+wm,yy+84,fill=PEN,outline=INK,width=3)
        f.rect(x0+wm,yy+24,x0+w,yy+84,fill=ORG,outline=INK,width=2)
        f.text(x0+wm/2,yy+54,'商品売上 '+fmt(b['merch']),32,'#fff','mm',bold=True)
        sl.append((x0+wm,x0+w,yy+24,yy+84))
    # sliver labels
    for i,(a,bx,t,bt) in enumerate(sl):
        b=D['bars'][i]
        if i==0:
            f.line((a+bx)/2,t,(a+bx)/2,t-2,INK,2)
        f.text(bx+12,(t+bt)/2,'← '+b['ntxt'],30,'#A14E00','lm',bold=True) if False else None
    # zoom leader from 2026 sliver to right panel
    a,bx,t,bt=sl[0]
    f.dash(bx,t,1130,205,ORG,3,12,8); f.dash(bx,bt,1130,205,ORG,3,12,8)
    f.rect(1130,205,W-70,775,outline=ORG,width=4)
    f.text(1150,236,D['head_r'],32,INK,'lm',bold=True)
    # sliver labels below bars
    f.text(sl[0][0]-10,sl[0][3]+8,D['bars'][0]['ntxt']+'（橙の部分）',28,'#A14E00','ra',bold=True)
    f.text(sl[1][0]-10,sl[1][3]+8,D['bars'][1]['ntxt']+'（橙の部分）',28,'#A14E00','ra',bold=True)
    # facts
    fy=520
    for t in D['facts']:
        f.text(160,fy,'・'+t,30,INK,'lm',bold=t.startswith('非商品売上の伸び率')); fy+=56
    # right chart
    zr=730; kr=1.55
    f.line(1160,zr,1900,zr,INK,3)
    for i,g in enumerate(D['items']):
        cx=1270+i*270
        for j,(v,col) in enumerate(((g['v25'],PALE),(g['v26'],ORG))):
            bx2=cx-100+j*100; h=v*kr
            f.rect(bx2,zr-h,bx2+90,zr,fill=col,outline=INK,width=3)
            f.text(bx2+45,zr-h-6,str(v),28,INK,'ms',bold=True)
        f.text(cx,zr+10,g['name'],28,INK,'ma',bold=True)
    for n,lab in enumerate(D['leg_r']):
        xx=1160+n*230
        f.rect(xx,272,xx+26,296,fill=(PALE,ORG)[n],outline=INK,width=2); f.text(xx+38,284,lab,28,INK,'lm')
    notes(f,D['notes'],160,850,28,1740,INK,lh=1.4)
    return f
