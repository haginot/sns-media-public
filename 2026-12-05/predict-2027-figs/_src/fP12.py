from sk import *
SL='P12-ministop'
T=dict(bg='#EEF2F4',panel='#F7F9FA',ttl='#1A3344',ink='#1A3344',acc='#C45C3E',hatch='#E8C8BC',r=12,edge='#C8D0D4')
def deco(f):
    # ice-cream chest lid gasket + latch ticks (not 7-Eleven stripe)
    f.rect(0,0,2000,14,fill='#1A3344')
    f.rect(0,14,2000,22,fill='#C45C3E')
    for x in range(40,1960,80):
        f.rect(x,14,x+24,22,fill='#EEF2F4')
    for cx,cy in ((40,80),(1960,80),(40,1060),(1960,1060)):
        f.rect(cx-14,cy-10,cx+14,cy+10,fill='#1A3344',r=3)
def fig1(D):
    f=new(SL,D,T,deco)
    # top: +15 vs -28 on shared zero
    f.text(80,145,'通期予想の前回と修正後（ゼロ線を共有）',28,T['ink'],'lt',bold=True)
    z=360
    # scale: 15 to -43-ish, use -50 to +20
    x0,x1=280,980
    def X(v): return 1130+(v/50.0)*400  # wait I'll use vertical? brief says 正負の棒 - could be horizontal from zero or vertical.
    # vertical bars from shared zero, vmax 50
    items=[
        dict(n='前回通期予想',v=15,col='#3A6A80',lab='＋15億円',kind='outlook',sub='会社予想',hatch=T['hatch'],edge='#3A6A80'),
        dict(n='修正後通期予想',v=-28,col='#C45C3E',lab='−28億円',kind='outlook',sub='会社予想',hatch='#E8C8BC',edge=T['acc']),
    ]
    # custom because one positive one negative
    cx1,cx2=500,900
    s=6.0  # 50 yen * 6 = 300 px
    f.line(300,z,1100,z,T['ink'],3)
    f.text(280,z,'0',28,T['ink'],'rm')
    hatchbar(f,cx1-70,z-15*s,cx1+70,z,'#DCE6EA',T['hatch'],edge='#3A6A80')
    f.text(cx1,z-15*s-10,'＋15億円',32,T['ink'],'mb',bold=True)
    f.text(cx1,z+16,'前回通期予想',28,T['ink'],'mt',bold=True)
    f.text(cx1,z+50,'会社予想',28,T['ink'],'mt')
    hatchbar(f,cx2-70,z,cx2+70,z+28*s,'#F6E4DE',T['hatch'],edge=T['acc'])
    f.text(cx2,z+28*s+10,'−28億円',32,T['ink'],'mt',bold=True)
    f.text(cx2,z-16,'修正後通期予想',28,T['ink'],'mb',bold=True)
    f.text(cx2,z-50,'会社予想',28,T['ink'],'mb')
    f.text(1300,z-20,'修正幅 −43億円',36,T['ink'],'lm',bold=True)
    f.text(1300,z+30,'（筆者計算）',28,T['ink'],'lm')
    # bottom equation
    f.line(80,640,1920,640,'#C8D0D4',2)
    f.text(80,665,'中間期実績 ＋ 下半期に必要な利益 ＝ 修正後通期予想',28,T['ink'],'lt',bold=True)
    def card(x,y,w,h,t1,t2,kind):
        if kind=='fact':
            f.rect(x,y,x+w,y+h,fill=T['panel'],outline=T['ink'],width=3,r=12)
        else:
            hatchbar(f,x,y,x+w,y+h,T['panel'],T['hatch'],edge=T['acc'],r=12)
        lines=t1.splitlines()
        for j,l in enumerate(lines):
            f.text(x+w/2,y+20+j*30,l,28,T['ink'],'mt')
        f.text(x+w/2,y+h-36,t2,32,T['ink'],'mm',bold=True)
    card(80,710,560,160,'中間期実績','−28億36百万円','fact')
    f.text(680,790,'＋',40,T['ink'],'mm',bold=True)
    card(740,710,560,160,'下半期に必要な利益\n（筆者計算・通期予想との差額）','＋36百万円','forecast')
    f.text(1340,790,'＝',40,T['ink'],'mm',bold=True)
    card(1400,710,520,160,'修正後通期予想','−28億円','outlook')
    # notes a bit lower? foot may overlap - skip extra foot y
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # facts strip
    f.rect(80,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'確認する実績',28,T['ink'],'lt',bold=True)
    f.text(110,230,'年間閉店計画 80店　／　中間期末までの閉店実績 75店',28,T['ink'],'lt')
    f.text(110,270,'中間期の売上総利益率 30.2％',28,T['ink'],'lt')
    f.text(1000,230,'10月の既存店日販 前年同月比 102.6％',28,T['ink'],'lt')
    f.text(1000,270,'10月の既存店客数 前年同月比 98.4％',28,T['ink'],'lt')
    chip(f,80,325,'各枝の見立ては筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,380,960,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,415,'店舗の運営費が減るか',30,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('閉店後の運営費が減り、残存店の粗利を保てるなら営業損益が改善する可能性',28,800)):
        f.text(110,470+j*36,l,28,T['ink'],'lt')
    f.text(110,600,'通期決算で確認：販管費と国内事業の営業損益',28,T['ink'],'lt',bold=True)
    chip(f,110,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,380,1920,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,415,'既存店の客数と粗利率が戻るか',30,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('日販が伸びても、客数と粗利率が回復しないなら下半期の黒字が小幅か赤字が残る可能性',28,820)):
        f.text(1070,470+j*36,l,28,T['ink'],'lt')
    f.text(1070,600,'通期決算で確認：既存店客数と粗利率',28,T['ink'],'lt',bold=True)
    chip(f,1070,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
