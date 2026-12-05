from hx import *
import math
SL='39-avante-series-a'
BG='#EDE8F0'; INK='#2A2636'; STR='#3A3550'; GOLD='#B8964A'; LIL='#C9C0D6'; PALE='#F7F4FA'; GREY='#6A6674'; A='#3A3550'; F='#6A4A78'
def deco(f):
    # benefits-card magnetic stripe + rounded card corners (new world)
    f.rect(0,0,2000,56,fill=STR)
    f.rect(0,22,2000,40,fill=GOLD)
    for (x,y) in ((24,80),(1976,80),(24,1045),(1976,1045)):
        f.rect(x-20,y-20,x+20,y+20,outline=LIL,width=3,r=10)
    f.rect(0,1090,2000,1125,fill=STR)
    f.rect(0,1100,2000,1112,fill=GOLD)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,70,38,INK,maxw=1860)
    rows=[
        ('Avante',40,30,10,'3,000万ドル','1,000万ドル','4,000万ドル',A,GOLD,True),
        ('Firstwork',20,15,None,'1,500万ドル',None,'2,000万ドル',F,LIL,False),
    ]
    x0,x1=280,1500
    def X(v): return x0+(x1-x0)*v/40
    f.line(x0,210,x1,210,GREY,2)
    for t in (0,10,15,20,30,40):
        x=X(t); f.line(x,210,x,218,GREY,2)
        f.text(x,196,str(t),28,GREY,'mb')
    f.text(x1+16,196,'百万ドル',28,GREY,'lb')
    y=260
    for name,tot,now,prev,sn,sp,st,c0,c1,has_prev in rows:
        f.text(70,y+50,name,34,INK,'lm',bold=True)
        f.rect(x0,y,X(now),y+110,fill=c0)
        f.rect(X(now),y,X(tot),y+110,fill=c1)
        # labels
        if X(now)-x0 > 280:
            f.text((x0+X(now))/2,y+40,'今回のシリーズA',28,'#fff','mm',bold=True)
            f.text((x0+X(now))/2,y+76,sn+'（75%）',30,'#fff','mm',bold=True)
        f.text(X(tot)+16,y+55,f'累計 {st}',32,INK,'lm',bold=True)
        if has_prev:
            f.text((X(now)+X(tot))/2,y+55,sp,28,INK,'mm',bold=True)
        else:
            f.text(X(now)+8,y-12,'それ以前（内訳は非開示）',28,GREY,'lb',bold=True)
        # 累計 stays to the right of the whole bar (already drawn)
        y+=180
    notes(f,D['notes'],70,700,28,1860,INK,lh=1.26)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,70,36,INK,maxw=1860)
    f.text(70,175,'対数目盛（左端は10万人）',30,STR,'lt',bold=True)
    items=[
        (D['now'],385000,A,False,'現在の支援対象（従業員と家族）'),
        (D['goal'],100000000,GOLD,True,'会社の目標（世界を含む・見込みではない）'),
        (D['us'],180000000,STR,False,'職場経由で福利厚生を受ける米国人（会社の説明）'),
    ]
    x0,x1=90,1280
    lo,hi=math.log10(1e5),math.log10(3e8)
    def X(v): return x0+(x1-x0)*(math.log10(v)-lo)/(hi-lo)
    y=240
    for lab,v,c,goal,sub in items:
        if goal:
            f.rect(x0,y,X(v),y+100,fill='#F3EAD0',outline=c,width=3)
            f.hatch(x0+4,y+4,X(v)-4,y+96,c,step=16,width=3)
            f.dashrect(x0,y,X(v),y+100,c,3,12,8)
        else:
            f.rect(x0,y,X(v),y+100,fill=c)
        col='#fff' if not goal else INK
        # label to the right always (current bar is short)
        f.text(X(v)+16,y+32,lab,32,INK,'lm',bold=True)
        f.text(X(v)+16,y+72,sub,28,GREY,'lm')
        y+=150
    # log axis
    ay=710
    f.line(x0,ay,x1,ay,INK,2)
    for t,lab in ((1e5,'10万'),(385000,'38.5万'),(1e6,'100万'),(1e7,'1,000万'),(1e8,'1億'),(1.8e8,'1.8億')):
        x=X(t); f.line(x,ay,x,ay+8,INK,2)
        f.text(x,ay+12,lab,28,GREY,'mt')
    f.text(x1+12,ay+12,'人（対数）',28,GREY,'lt')
    chip(f,70,780,'38万5,000 ÷ 1億8,000万 ＝ 約0.21%（筆者計算）',28,A,'#fff',padx=12,pady=6)
    chip(f,70,830,'38万5,000 ÷ 1億 ＝ 約0.39%（筆者計算）',28,GOLD,'#fff',padx=12,pady=6)
    notes(f,D['notes'],70,890,28,1860,INK,lh=1.24)
    return f
