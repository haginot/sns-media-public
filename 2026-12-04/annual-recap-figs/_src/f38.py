from hx import *
SL='38-fastretailing-fy2026'
BG='#EFEAE2'; INK='#1F2320'; RUST='#B2553A'; OLIVE='#5A6B55'; STONE='#D8D2C6'; PALE='#F7F4EE'; GREY='#6A6E68'; OVER='#B2553A'; DOM='#3D4A44'; GU='#6A7A5A'; GB='#8A7A5A'; REST='#8A8478'
def deco(f):
    # folded-garment size-chip stack (new world; not denim/thread of #26)
    f.rect(0,0,2000,22,fill=STONE)
    for i,lab in enumerate(('S','M','L','XL')):
        x=40+i*70
        f.rect(x,4,x+58,28,fill=PALE,outline=OLIVE,width=2,r=4)
        f.text(x+29,16,lab,28,OLIVE,'mm',bold=True)
        x2=1680+i*70
        f.rect(x2,4,x2+58,28,fill=PALE,outline=OLIVE,width=2,r=4)
        f.text(x2+29,16,lab,28,OLIVE,'mm',bold=True)
    f.rect(0,1106,2000,1125,fill=STONE)
    # faint fold creases in margins only
    f.line(20,80,20,1040,STONE,3); f.line(1980,80,1980,1040,STONE,3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    # increase-only waterfall (visible deltas) + start/end
    f.text(70,165,'連結事業利益（百万円）：551,156 → 718,499（増加 167,343）',30,INK,'lt',bold=True)
    chip(f,70,205,'海外ユニクロの寄与 80.4%（筆者計算）',28,OVER,'#fff',padx=12,pady=5)
    chip(f,70+f.tw('海外ユニクロの寄与 80.4%（筆者計算）',28,True)+50,205,'国内ユニクロ 8.8%（筆者計算）',28,DOM,'#fff',padx=12,pady=5)
    x0,x1,yb,yt=160,1860,720,280
    # horizontal waterfall of the +167,343 only
    xs=x0+80
    total=D['inc']
    def W(v): return (x1-xs-80)*v/total
    cols=[DOM,OVER,GU,GB,REST]
    xx=xs
    y,h=330,160
    f.text(x0,y+h/2-18,'前期',28,INK,'rm',bold=True)
    f.text(x0,y+h/2+18,'551,156',28,INK,'rm',bold=True)
    for row,c in zip(D['rows'],cols):
        w=max(W(row['d']), 8)
        f.rect(xx,y,xx+w,y+h,fill=c,outline=PALE,width=2)
        lab=('＋'+f'{row["d"]:,}')
        if w>=240:
            f.text(xx+w/2,y+h/2-18,row['n'],28,'#fff','mm',bold=True)
            f.text(xx+w/2,y+h/2+18,lab,28,'#fff','mm',bold=True)
        elif w>=80:
            f.text(xx+w/2,y-12,lab,28,INK,'mb',bold=True)
            # name may wrap - put below in table instead
        else:
            # stagger thin-slice leaders so +3,129 and +180 do not collide
            lift = 36 if row['d']!=180 else 78
            f.line(xx+w/2,y,xx+w/2,y-lift,c,2)
            f.text(xx+w/2,y-lift-4,lab,28,INK,'mb',bold=True)
        xx+=w
    f.text(xx+16,y+h/2-18,'当期',28,INK,'lm',bold=True)
    f.text(xx+16,y+h/2+18,'718,499',28,INK,'lm',bold=True)
    # number row so thin slices are readable
    labs=[
        '国内ユニクロ ＋14,702',
        '海外ユニクロ ＋134,588（80.4%）',
        'ジーユー ＋3,129',
        'グローバルブランド ＋180',
        '4事業以外（筆者計算の差額）＋14,744',
    ]
    cols2=cols
    # two fixed rows so the last chip is not clipped
    row1=list(zip(labs[:3],cols2[:3]))
    row2=list(zip(labs[3:],cols2[3:]))
    x=70; y2=530
    for lab,c in row1:
        chip(f,x,y2,lab,28,c,'#fff',padx=10,pady=6)
        x += f.tw(lab,28,True)+36
    x=70; y2=586
    for lab,c in row2:
        chip(f,x,y2,lab,28,c,'#fff',padx=10,pady=6)
        x += f.tw(lab,28,True)+36
    notes(f,D['notes'],70,780,28,1860,INK,lh=1.26)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    # grouped bars + sales line, 100% baseline, axis 85-115
    x0,gapi=260,420
    yb,yt=780,250
    lo,hi=85,120
    def Y(v): return yb-(yb-yt)*(v-lo)/(hi-lo)
    f.line(180,yt,180,yb,INK,2); f.line(180,yb,1900,yb,INK,2)
    f.dash(180,Y(100),1900,Y(100),RUST,3,12,8)
    f.text(172,Y(100),'100',28,RUST,'rm',bold=True)
    for t in (85,90,95,105,110,115,120):
        y=Y(t); f.line(172,y,180,y,INK,2); f.text(164,y,str(t),28,GREY,'rm')
    f.text(180,yt-8,'前年比％',28,GREY,'rb')
    bw=48
    # legend
    chip(f,200,175,'客数',28,DOM,'#fff',padx=10,pady=5)
    chip(f,310,175,'客単価',28,RUST,'#fff',padx=10,pady=5)
    f.line(450,195,510,195,OLIVE,4); f.circle(480,195,7,fill=OLIVE); f.text(522,195,'売上高',28,OLIVE,'lm',bold=True)
    pts=[]
    for i,m in enumerate(D['months']):
        cx=x0+i*gapi
        f.text(cx+80,yb+16,m,30,INK,'mt',bold=True)
        # cust, atv
        for j,(v,c) in enumerate(((D['cust'][i],DOM),(D['atv'][i],RUST))):
            x=cx+j*70
            y=Y(v)
            if v>=100:
                f.rect(x,y,x+bw,Y(100),fill=c)
            else:
                f.rect(x,Y(100),x+bw,y,fill=c)
            # keep bar labels on the outer side of each bar
            if j==0:  # 客数: left of bar
                if v>=100:
                    f.text(x-6,y,f'{v}',28,INK,'rm',bold=True)
                else:
                    f.text(x-6,y,f'{v}',28,INK,'rm',bold=True)
            else:  # 客単価: right of bar, slightly up
                if v>=100:
                    f.text(x+bw+6,y-6,f'{v}',28,INK,'lm',bold=True)
                else:
                    f.text(x+bw+6,y+6,f'{v}',28,INK,'lm',bold=True)
        # sales point
        sx=cx+35+70/2
        sy=Y(D['sales'][i])
        pts.append((sx,sy))
        f.circle(sx,sy,8,fill=OLIVE,outline=INK,width=2)
        # sales labels sit above the point, offset so they miss bar labels
        # September and cumulative: sales is very close to 客単価, park sales to the left
        if i in (0,3):
            f.text(sx-18,sy-24,f'{D["sales"][i]}',28,OLIVE,'rb',bold=True)
        else:
            f.text(sx+18,sy-22,f'{D["sales"][i]}',28,OLIVE,'lb',bold=True)
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        f.line(x1,y1,x2,y2,OLIVE,4)
    notes(f,D['notes'],70,860,28,1860,INK,lh=1.28)
    return f
