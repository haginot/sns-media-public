from hx import *
SL='47-salesforce-q3'
BG='#EEF1F4'; INK='#1E2630'; INF='#2C5F73'; REST='#8A6A3A'; BASE='#3A4650'; FOG='#D6DCE2'; GREY='#4E5860'; PALE='#F5F7F9'
def deco(f):
    # subscription-invoice period rules + renewal-window notches (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(24,1976,32):
        f.line(x,3,x,15,INF,2)
        f.rect(x+8,1110,x+20,1121,outline=REST,width=2)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.line(cx-16,cy-6,cx+16,cy-6,INF,3)
        f.line(cx-16,cy+6,cx+16,cy+6,INF,2)
def stamp(f,x,y,s,col=INF):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,130,'単位：百万ドル')
    # waterfall: 10259 -> +470 -> +901 -> 11630
    # y scale 0 to 13000
    vals=[
        ('start',10259,'前年同期','10,259',BASE,False),
        ('up',470,'Informaticaの寄与','約470',INF,False),
        ('up',901,'それ以外（筆者計算）','約901',REST,True),
        ('end',11630,'当期','11,630',BASE,False),
    ]
    ymax=13000
    x0,base,bw,gap=160,820,280,80
    def H(v): return v/ymax*600
    # 0 line
    f.line(120,base,1880,base,GREY,2)
    f.text(110,base,'0',28,GREY,'rm')
    f.text(110,base-H(10000),'10,000',28,GREY,'rm')
    f.line(120,base-H(10000),1880,base-H(10000),FOG,2)
    run=0
    xs=[]
    for i,(kind,v,lab,num,col,hatch) in enumerate(vals):
        x=x0+i*(bw+gap)
        xs.append(x)
        if kind=='start' or kind=='end':
            f.rect(x,base-H(v),x+bw,base,fill=col)
            f.text(x+bw/2,base-H(v)/2,num,32,'#fff','mm',bold=True)
            f.text(x+bw/2,base-H(v)-18,lab,28,INK,'mm',bold=True)
            run=v
        else:
            yb=base-H(run)
            yt=base-H(run+v)
            f.rect(x,yt,x+bw,yb,fill=col)
            if hatch:
                f.hatch(x+4,yt+4,x+bw-4,yb-4,'#E6D4A8',step=16,width=3)
            # increments are thin vs the totals; put amount and name above the bar
            f.text(x+bw/2,yt-52,lab,28,INK,'mm',bold=True)
            f.text(x+bw/2,yt-18,num,32,col,'mm',bold=True)
            # connector from previous top
            px=xs[i-1]+bw
            f.dash(px,yb,x,yb,GREY,2,8,6)
            run+=v
    # last connector already included
    notes(f,D['notes'],70,870,28,1860,INK,lh=1.24)
    f.source('出典：Salesforce Form 10-Qおよび決算資料。Informatica以外と控除後の前年比は筆者計算。',GREY,1080)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,122,'調整後EPS（ドル／株）　表示は小数第2位まで')
    ymax=5.0
    x0,base,bw,gap=180,780,360,160
    def H(v): return v/ymax*540
    f.line(140,base,1900,base,GREY,2)
    f.text(130,base,'0',28,GREY,'rm')
    for tk in (1,2,3,4,5):
        f.line(140,base-H(tk),1900,base-H(tk),FOG,2)
        f.text(130,base-H(tk),f'{tk:.0f}',28,GREY,'rm')
    x=x0
    f.rect(x,base-H(3.25),x+bw,base,fill=BASE)
    f.text(x+bw/2,base-H(3.25)/2,'3.25',36,'#fff','mm',bold=True)
    f.text(x+bw/2,base-H(3.25)-22,'前年同期',28,INK,'mm',bold=True)
    f.text(x+bw/2,base+20,'調整後純利益 3,091百万ドル',28,GREY,'mt')
    f.text(x+bw/2,base+52,'希薄化後株数 952百万株',28,GREY,'mt')
    x2=x0+(bw+gap)
    f.rect(x2,base-H(3.58),x2+bw,base,fill=INF)
    f.hatch(x2+5,base-H(3.58)+5,x2+bw-5,base-5,'#8AA8B4',step=16,width=3)
    f.text(x2+bw/2,base-H(3.58)/2,'約3.58',36,'#fff','mm',bold=True)
    f.text(x2+bw/2,base-H(3.58)-50,'当期利益×前年の株数',28,INK,'mm',bold=True)
    f.text(x2+bw/2,base-H(3.58)-20,'（筆者計算）',28,INK,'mm')
    f.text(x2+bw/2,base+20,'3,410百万ドル ÷ 952百万株',28,GREY,'mt')
    x3=x0+2*(bw+gap)
    f.rect(x3,base-H(4.14),x3+bw,base,fill=REST)
    f.text(x3+bw/2,base-H(4.14)/2,'4.14',36,'#fff','mm',bold=True)
    f.text(x3+bw/2,base-H(4.14)-22,'当期',28,INK,'mm',bold=True)
    f.text(x3+bw/2,base+20,'3,410百万ドル ÷ 823百万株',28,GREY,'mt')
    f.text(x3+bw/2,base+52,'株数変化の差 約0.56ドル（筆者計算）',28,GREY,'mt')
    f.dash(x+bw,base-H(3.25),x2,base-H(3.25),GREY,2,8,6)
    f.dash(x2+bw,base-H(3.58),x3,base-H(3.58),GREY,2,8,6)
    notes(f,D['notes'],70,900,28,1860,INK,lh=1.2)
    f.source('出典：Salesforce決算資料の調整後純利益と希薄化後株数。約3.58ドルと約0.56ドルは筆者計算。',GREY,1080)
    return f
