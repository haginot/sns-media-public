from hx import *
SL='42-childrens-place-ch11'
BG='#F4F1EA'; INK='#2A2620'; US='#3A5A78'; OS='#C47A4A'; FOG='#E6DFD4'; GREY='#5C564C'; PALE='#F8F5F0'; TEAL='#3A5A78'
def deco(f):
    # court-docket hole punches + garment-size-tag string holes (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(40,1960,48):
        f.circle(x,9,4,fill=US)
        f.circle(x+12,1116,3,fill=OS)
    for cx,cy in ((40,56),(1960,56),(40,1070),(1960,1070)):
        f.circle(cx,cy,8,outline=US,width=3)
        f.circle(cx,cy,2,fill=US)
def stamp(f,x,y,s,col=US):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    # legend
    f.rect(70,130,110,166,fill=US); f.text(122,148,'米国部門',28,INK,'lm',bold=True)
    f.rect(300,130,340,166,fill=OS); f.text(352,148,'海外部門',28,INK,'lm',bold=True)
    # left: stores
    f.text(520,200,'店舗数（期末時点）',30,INK,'mm',bold=True)
    # right: sales
    f.text(1480,200,'第2四半期売上高（13週間、千ドル）',30,INK,'mm',bold=True)
    # store bars
    smax=600
    def Hs(v): return v/smax*520
    base=760
    pairs=[(250,'2025/8/2',437,57,494),(620,'2026/8/1',458,56,514)]
    bw=200
    for x,lab,us,os,tot in pairs:
        y=base
        f.rect(x,y-Hs(us),x+bw,y,fill=US)
        f.text(x+bw/2,y-Hs(us)/2,f'{us}店',28,'#fff','mm',bold=True)
        y-=Hs(us)
        f.rect(x,y-Hs(os),x+bw,y,fill=OS)
        if Hs(os)>48:
            f.text(x+bw/2,y-Hs(os)/2,f'{os}店',28,'#fff','mm',bold=True)
        else:
            f.text(x+bw+10,y-Hs(os)/2,f'{os}店',28,OS,'lm',bold=True)
        f.text(x+bw/2,base+24,lab,28,INK,'mt',bold=True)
        f.text(x+bw/2,base-Hs(tot)-16,f'{tot}店',28,INK,'mm',bold=True)
    for t in (0,200,400,600):
        y=base-Hs(t)
        f.line(200,y,230,y,FOG,2)
        f.text(190,y,str(t),28,GREY,'rm')
    f.text(70,base-Hs(300),'店',28,GREY,'lm')
    # sales bars (thousand USD)
    sales=[(1180,'2025/8/2まで',273187,24819,298006),(1550,'2026/8/1まで',220116,21684,241800)]
    smax2=320000
    def Hv(v): return v/smax2*520
    for t in (0,100000,200000,300000):
        y=base-Hv(t)
        f.line(1100,y,1130,y,FOG,2)
        lab=f'{t//1000:,}' if t else '0'
        f.text(1090,y,lab,28,GREY,'rm')
    f.text(1000,base-Hv(160000),'千ドル',28,GREY,'lm')
    for x,lab,us,os,tot in sales:
        y=base
        f.rect(x,y-Hv(us),x+bw,y,fill=US)
        f.text(x+bw/2,y-Hv(us)/2,f'{us:,}',28,'#fff','mm',bold=True)
        y-=Hv(us)
        f.rect(x,y-Hv(os),x+bw,y,fill=OS)
        f.text(x+bw+10,y-Hv(os)/2,f'{os:,}',28,OS,'lm',bold=True)
        f.text(x+bw/2,base+24,lab,28,INK,'mt',bold=True)
        f.text(x+bw/2,base-Hv(tot)-16,f'{tot:,}',28,INK,'mm',bold=True)
    notes(f,D['notes'],70,860,28,1860,INK,lh=1.22)
    f.source('出典：The Children’s Place Form 10-Q（2026年8月1日終了）。494店は筆者計算。',GREY,1080)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,1180,118,'12/4時点で売却は未完了')
    # vertical timeline
    events=[
        (0,'11/8','チャプター11を申請',False),
        (1,'11/12','入札手続きの命令',False),
        (2,'11/22','Mithaqと知的財産譲渡契約。現金の基本価格3,100万ドル（価格調整前）',False),
        (3,'11/23','ストーキングホース指定の命令が出たが、同日取り消された',False),
        (4,'12/2','無担保債権者委員会が指定と契約の一部条項に異議',False),
        (5,'12/3','会社が指定を認める修正命令案の提出を届け出',False),
        (6,'12/4','事件記録上、指定に関する審理は12/7の予定',False),
        (7,'12/7','指定に関する審理（予定）',True),
        (8,'12/9','適格入札の締め切り（予定）',True),
        (9,'12/11','必要に応じて競売（予定）',True),
        (10,'12/15','必要に応じて売却承認の審理（予定）　※指定の審理とは別',True),
    ]
    x=200; y0=200; y1=920
    n=len(events)
    def Y(i): return y0+(y1-y0)*i/(n-1)
    # line: solid through 12/4 (index 6), dashed after
    f.line(x,Y(0),x,Y(6),US,5)
    f.dash(x,Y(6),x,Y(10),US,5,12,8)
    for i,date,txt,fut in events:
        y=Y(i)
        if fut:
            f.circle(x,y,8,outline=US,width=3)
            f.dashrect(250,y-22,1930,y+22,US,2,8,6)
            f.hatch(252,y-20,1928,y+20,'#E8D8C0',step=16,width=2)
        else:
            f.circle(x,y,8,fill=US)
        f.text(70,y,date,28,INK,'lm',bold=True)
        f.text(270,y,txt,28,INK,'lm')
    notes(f,D['notes'],70,948,28,1860,INK,lh=1.18)
    f.source('出典：会社発表、SEC提出資料、裁判所の命令と事件記録。',GREY,1080)
    return f
