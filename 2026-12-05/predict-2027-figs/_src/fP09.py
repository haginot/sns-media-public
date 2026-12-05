from sk import *
SL='P09-skylark-plan'
T=dict(bg='#F4EFE6',panel='#FBF8F2',ttl='#1B3A4B',ink='#1B3A4B',acc='#2A7A6E',hatch='#C5D8D2',r=12,edge='#D8D0C4')
def deco(f):
    # table-number stand + menu-clip bar (not annual #10 skylark dots)
    f.rect(0,0,2000,16,fill='#1B3A4B')
    for x in range(80,1920,120):
        f.rect(x-18,16,x+18,36,fill='#F4EFE6',outline='#1B3A4B',width=2)
        f.rect(x-10,20,x+10,32,fill='#2A7A6E')
    for cx,cy in ((40,80),(1960,80),(40,1060),(1960,1060)):
        f.rect(cx-16,cy-22,cx+16,cy+10,fill='#E8E0D2',outline='#1B3A4B',width=2,r=2)
        f.rect(cx-6,cy+10,cx+6,cy+22,fill='#1B3A4B')
def fig1(D):
    f=new(SL,D,T,deco)
    # stacked: 59 + 29 + 74 + 109 = 271, hollow to 300
    x0,x1,y=220,1760,260
    W=x1-x0
    def X(v): return x0+W*v/300.0
    f.line(x0,y+140,X(300),y+140,T['ink'],3)
    segs=[(0,59,'#3A6A80',['2025年実績','59店'],False),
          (59,29,'#5A8A9A',['2026年分 29店','（筆者計算）'],True),
          (88,74,'#2A7A6E',['資さんうどん','74店'],False),
          (162,109,'#1E5A52',['しんぱち食堂','109店'],False)]
    for a,w,c,labs,outside in segs:
        f.rect(X(a),y,X(a+w),y+120,fill=c)
        if outside:
            f.text(X(a+w/2),y-44,labs[0],28,T['ink'],'mb',bold=True)
            f.text(X(a+w/2),y-12,labs[1],28,T['ink'],'mb',bold=True)
        else:
            f.text(X(a+w/2),y+44,labs[0],28,'#fff','mm',bold=True)
            f.text(X(a+w/2),y+80,labs[1],28,'#fff','mm',bold=True)
    # hollow remainder
    hatchbar(f,X(271),y,X(300),y+120,T['panel'],T['hatch'],edge=T['acc'])
    f.text(X(285.5),y+44,'差 29店',28,T['ink'],'mm',bold=True)
    f.text(X(285.5),y+80,'（筆者計算）',28,T['ink'],'mm')
    f.line(X(300),y-16,X(300),y+140,T['acc'],4)
    f.text(X(300)+16,y+36,'目標の目安',28,T['ink'],'lm',bold=True)
    f.text(X(300)+16,y+76,'約300店',28,T['ink'],'lm',bold=True)
    # group brackets
    f.line(X(0),y+200,X(88),y+200,T['ink'],3)
    f.line(X(0),y+190,X(0),y+200,T['ink'],3)
    f.line(X(88),y+190,X(88),y+200,T['ink'],3)
    f.text(X(44),y+214,'既存ブランド出店 88店',28,T['ink'],'mt')
    f.line(X(88),y+200,X(271),y+200,'#1E5A52',3)
    f.line(X(88),y+190,X(88),y+200,'#1E5A52',3)
    f.line(X(271),y+190,X(271),y+200,'#1E5A52',3)
    f.text(X(179.5),y+214,'M&A加入分 183店',28,T['ink'],'mt')
    f.text(x0,y+280,'目盛りは約300店を基準。2026年分29店と差29店は筆者計算。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    def box(x0,y0,x1,y1,txt,kind='fact'):
        if kind=='fact':
            f.rect(x0,y0,x1,y1,fill=T['panel'],outline=T['ink'],width=3,r=12)
        elif kind=='calc':
            f.rect(x0,y0,x1,y1,fill='#E8F0EE',outline=T['acc'],width=3,r=12)
        else:
            hatchbar(f,x0,y0,x1,y1,T['panel'],T['hatch'],edge=T['acc'],r=12)
        lines=[]
        for para in txt.splitlines():
            lines += f.wrap(para,28,x1-x0-24) or [para]
        for j,l in enumerate(lines):
            f.text((x0+x1)/2,y0+28+j*34,l,28,T['ink'],'mt',bold=True)
    box(80,170,400,320,'国内直近出店実績\n271店\n（2026年11月12日資料）','fact')
    f.line(400,245,560,245,T['ink'],3)
    f.text(480,160,'＋10月 国内新店 5店',28,T['ink'],'mb',bold=True)
    box(560,170,980,320,'仮加算後 276店\n目安まで 24店\n（筆者計算）','calc')
    f.line(980,245,1100,245,T['ink'],3)
    box(1100,170,1560,320,'年末の会社集計\n（実績はこれから）','outlook')
    f.text(1330,148,'会社集計（未公表）',28,T['acc'],'mb',bold=True)
    # split to 3
    mx=1330
    f.line(mx,320,mx,340,T['ink'],3)
    f.line(200,340,1780,340,T['ink'],3)
    for x in (200,1000,1780):
        f.line(x,340,x,370,T['ink'],3)
    chip(f,80,360,'各分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    box(80,400,620,640,'目安に達していれば\n持ち越しなし','forecast')
    box(680,400,1320,640,'差が残り、必要数を開業・算入\nできれば目安に到達\n残り24店を12か月で割ると\n月平均2店（筆者計算）','forecast')
    box(1380,400,1920,640,'開業・算入が必要数を\n下回れば目安未達','forecast')
    foot(f,T,D['notes'],y=820)
    return f
