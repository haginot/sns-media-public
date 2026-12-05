from hx import *
SL='46-gaishoku-nov'
BG='#F4F2EC'; INK='#26221C'; MCD='#2A4E6E'; OSHO='#8B3A2A'; GD='#3A6A52'
SALES='#2A4E6E'; CUST='#8B3A2A'; UNIT='#C48A3A'
FOG='#E6E0D6'; GREY='#5A5448'; PALE='#F8F6F0'
def deco(f):
    # guest-check stub numbers + day-part divider rules (unused world; not restaurant-food motifs)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(40,1960,70):
        f.line(x,3,x,15,MCD,2)
        f.text(x+8,9,'#',28,GREY,'mm')  # wait size 28 might overflow 18px band - DON'T put text in 18px band
    # redo without text in band — I'll not call text in deco after all. Keep ticks only.
def deco(f):
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(28,1972,28):
        f.line(x,3,x,15,MCD,2)
        f.line(x+8,1110,x+8,1122,OSHO,2)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.line(cx-12,cy,cx+12,cy,GD,3)
        f.line(cx,cy-8,cx,cy+8,GD,2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    # legend
    f.rect(70,128,110,164,fill=SALES); f.text(122,146,'売上高',28,INK,'lm',bold=True)
    f.rect(280,128,320,164,fill=CUST); f.text(332,146,'客数',28,INK,'lm',bold=True)
    f.rect(450,128,490,164,fill=UNIT); f.text(502,146,'客単価',28,INK,'lm',bold=True)
    # axis -3 to +9
    x0,x1=520,1880
    lo,hi=-3.0,9.0
    def X(v): return x0+(x1-x0)*(v-lo)/(hi-lo)
    # company rows
    rows=[
        ('マクドナルド','既存店', [7.8,4.8,2.9], ['＋7.8％','＋4.8％','＋2.9％'], False),
        ('王将','直営既存店', [-1.4,-0.7,-0.7], ['98.6％','99.3％','99.3％'], True),
        ('グローバルダイニング','国内直営既存店', [-0.4,-1.3,0.9], ['−0.4％','−1.3％','＋0.9％'], False),
    ]
    # grid
    ytop,ybot=190,760
    for t in range(-3,10):
        x=X(t)
        f.line(x,ytop,x,ybot,FOG,2)
        f.text(x,ybot+8,('0' if t==0 else sign(t,0)+'％' if t else '0'),28,GREY,'mt')
    f.line(X(0),ytop,X(0),ybot,INK,3)
    colors=(SALES,CUST,UNIT)
    h=36
    gap=14
    # each company band height
    band=170
    for i,(name,scope,vals,labs,ohsho) in enumerate(rows):
        yb=210+i*band
        f.text(90,yb+20,name,30,INK,'lt',bold=True)
        f.text(90,yb+58,scope,28,GREY,'lt')
        for j,(v,lab,col) in enumerate(zip(vals,labs,colors)):
            y=yb+20+j*(h+gap)
            xA,xB=X(0),X(v)
            if xB<xA: xA,xB=xB,xA
            f.rect(xA,y,xB,y+h,fill=col)
            # label: for short/negative put outside
            if v>=2:
                f.text(X(v)-8,y+h/2,lab,28,'#fff','rm',bold=True)
            elif v>0:
                f.text(X(v)+10,y+h/2,lab,28,col,'lm',bold=True)
            else:
                f.text(X(v)-10,y+h/2,lab,28,col,'rm',bold=True)
    f.text(520,800,'前年同月比の増減率（％）。王将のラベルは公表の100比。棒の位置だけ100を引いて揃えている。',28,GREY,'lt')
    notes(f,D['notes'],70,840,28,1860,INK,lh=1.2)
    f.source('出典：日本マクドナルドHD、王将フードサービス、グローバルダイニングの11月月次。',GREY,1080)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    sales=[11.7,8.0,2.4,5.0,5.7,2.7,5.1,3.5,10.0,9.7,7.8]
    cust=[9.2,6.9,-0.9,1.3,0.6,-1.5,0.3,1.3,3.3,5.7,4.8]
    unit=[2.2,1.1,3.3,3.7,5.0,4.2,4.8,2.2,6.5,3.9,2.9]
    x0,x1,y0,y1=160,1680,200,820
    lo,hi=-3.0,13.0
    def X(i): return x0+(x1-x0)*i/10
    def Y(v): return y1-(y1-y0)*(v-lo)/(hi-lo)
    # grid
    for t in range(-2,14,2):
        y=Y(t)
        f.line(x0,y,x1,y,FOG,2)
        f.text(x0-12,y,(sign(t,0)+'％' if t else '0％'),28,GREY,'rm')
    f.line(x0,Y(0),x1,Y(0),INK,3)
    months='1月 2月 3月 4月 5月 6月 7月 8月 9月 10月 11月'.split()
    for i,m in enumerate(months):
        f.line(X(i),y1,X(i),y1+8,GREY,2)
        f.text(X(i),y1+14,m,28,GREY,'mt')
    def draw(series,col,w=4):
        for i in range(10):
            f.line(X(i),Y(series[i]),X(i+1),Y(series[i+1]),col,w)
        for i,v in enumerate(series):
            f.circle(X(i),Y(v),6,fill=col)
    draw(sales,SALES,5)
    draw(cust,CUST,5)
    draw(unit,UNIT,5)
    # labels: 客数 in Mar (i=2) and Jun (i=5); all three in Nov at the right margin
    f.text(X(2)+10,Y(-0.9)+22,'客数 −0.9％',28,CUST,'lm',bold=True)
    f.text(X(5)+10,Y(-1.5)+22,'客数 −1.5％',28,CUST,'lm',bold=True)
    f.text(1720,Y(7.8),'11月 売上 ＋7.8％',28,SALES,'lm',bold=True)
    f.text(1720,Y(4.8),'11月 客数 ＋4.8％',28,CUST,'lm',bold=True)
    f.text(1720,Y(2.9),'11月 客単価 ＋2.9％',28,UNIT,'lm',bold=True)
    # legend
    f.rect(70,130,106,160,fill=SALES); f.text(116,145,'売上高',28,INK,'lm',bold=True)
    f.rect(260,130,296,160,fill=CUST); f.text(306,145,'客数',28,INK,'lm',bold=True)
    f.rect(420,130,456,160,fill=UNIT); f.text(466,145,'客単価',28,INK,'lm',bold=True)
    notes(f,D['notes'],70,900,28,1860,INK,lh=1.22)
    f.source('出典：日本マクドナルドホールディングスの月次動向（2026年1〜11月）。',GREY,1080)
    return f
