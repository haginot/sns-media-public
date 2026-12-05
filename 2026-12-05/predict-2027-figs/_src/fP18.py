from sk import *
SL='P18-toridoll-marugame'
T=dict(bg='#F4EFE4',panel='#FBF7F0',ttl='#1A2F28',ink='#1A2F28',acc='#2F5E46',hatch='#D2DDD0',r=12,edge='#D8D0C4')
def deco(f):
    # flour-sack stitch + rolling-pin end rings (not bamboo steamer / udon wood)
    f.rect(0,0,2000,16,fill='#1A2F28')
    for x in range(20,1980,16):
        f.line(x,4,x+8,12,'#F4EFE4',2)
    for cx,cy in ((40,80),(1960,80),(40,1060),(1960,1060)):
        f.circle(cx,cy,16,outline='#2F5E46',width=3)
        f.circle(cx,cy,7,outline='#2F5E46',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    months=['4月','5月','6月','7月','8月','9月','10月','11月']
    guest=[100.9,102.4,90.1,95.1,97.3,101.8,99.8,106.8]
    ticket=[101.7,101.8,103.3,102.5,103.3,103.2,101.4,98.7]
    x0,x1,y0,y1=220,1680,200,720
    def X(i): return x0+(x1-x0)*i/7.0
    def Y(v): return y1-(y1-y0)*(v-88)/22.0  # 88-110
    f.line(x0,y1,x1,y1,T['ink'],3)
    f.line(x0,y0,x0,y1,T['ink'],3)
    # 100% line
    f.dash(x0,Y(100),x1,Y(100),T['acc'],3,10,8)
    f.text(x0-12,Y(100),'100％',28,T['ink'],'rm',bold=True)
    for t in (90,95,105,110):
        f.dash(x0,Y(t),x1,Y(t),'#D8D0C4',1,8,6)
        f.text(x0-12,Y(t),f'{t}％',28,T['ink'],'rm')
    # lines
    for i in range(7):
        f.line(X(i),Y(guest[i]),X(i+1),Y(guest[i+1]),'#1A4A6A',4)
        f.line(X(i),Y(ticket[i]),X(i+1),Y(ticket[i+1]),'#2F5E46',4)
    for i,m in enumerate(months):
        f.circle(X(i),Y(guest[i]),7,fill='#1A4A6A')
        f.circle(X(i),Y(ticket[i]),7,fill='#2F5E46')
        f.text(X(i),y1+16,m,28,T['ink'],'mt',bold=True)
    # Nov labels
    f.text(X(7)+12,Y(106.8),'客数 106.8％',28,'#1A4A6A','lm',bold=True)
    f.text(X(7)+12,Y(98.7),'客単価 98.7％',28,'#2F5E46','lm',bold=True)
    # value cut note near Nov
    f.text(1100,167,'値下げ開始 2026年11月25日（11月の月次には値下げ前の日付も含む）',28,T['ink'],'lm')
    # legend
    f.rect(80,150,140,185,fill='#1A4A6A')
    f.text(155,167,'客数（うどんの販売杯数）',28,T['ink'],'lm',bold=True)
    f.rect(620,150,680,185,fill='#2F5E46')
    f.text(695,167,'客単価',28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,980,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'共通の仮定',28,T['ink'],'lt',bold=True)
    f.text(110,225,'客単価 98.7％が続く場合',28,T['ink'],'lt')
    f.text(110,265,'売上横ばい（100％）に必要な客数 約101.3％（筆者計算）',28,T['ink'],'lt')
    f.rect(1060,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1090,175,'枝の外側：11月実績（参照）',28,T['ink'],'lt',bold=True)
    f.text(1090,230,'客数 106.8％ ／ 客単価 98.7％',28,T['ink'],'lt')
    f.text(1090,270,'（分岐点そのものではない）',28,T['ink'],'lt')
    chip(f,80,325,'条件つきの枝は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    cases=[
        (80,'客数が分岐点を下回る','売上は前年を割りやすい'),
        (700,'客数が分岐点付近','売上はほぼ横ばい'),
        (1320,'客数が分岐点を上回る','売上は前年を超えやすい'),
    ]
    for x,a,b in cases:
        hatchbar(f,x,380,x+600,720,T['panel'],T['hatch'],edge=T['acc'],r=12)
        for j,l in enumerate(f.wrap(a,28,560)):
            f.text(x+24,410+j*36,l,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(b,28,560)):
            f.text(x+24,520+j*36,l,28,T['ink'],'lt')
        chip(f,x+24,640,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(80,750,'分岐点はうどんと同時購入分を合わせた既存店売上の近似。事業利益や通期計画の達成水準ではない。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=820)
    return f
