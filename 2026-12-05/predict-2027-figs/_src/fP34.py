from sk import *
SL='P34-hyperscaler-capex'
T=dict(bg='#EEF0F3',panel='#F6F8FA',ttl='#1A2C40',ink='#1A2C40',acc='#2A5A7A',muted='#6A7A88',hatch='#C8D2DA',r=12,edge='#C5CED4')
def deco(f):
    # cable-tray rungs + raised-floor tile corner bolts (not rivet aluminum / warehouse racks)
    for y in (1100,1112):
        f.line(40,y,1960,y,T['ink'],2)
    for x in range(80,1960,70):
        f.line(x,1094,x,1118,T['ink'],3)
    for cx,cy in ((30,30),(1970,30),(30,1095),(1970,1095)):
        f.circle(cx,cy,8,outline=T['ink'],width=2)
        f.circle(cx,cy,2,fill=T['ink'])
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'会社見通し　集計範囲は各社で異なる　合計や順位は示していない',28,T['acc'],'#fff',padx=12,pady=5)
    # axis 0 to 2400
    x0,x1,z=520,1860,0
    vmax=2400
    def X(v): return x0+(x1-x0)*v/vmax
    rows=[
        ('Microsoft','約1,700億ドル',1700,None,'ファイナンスリース開始時の元本を含む'),
        ('Alphabet','1,950〜2,050億ドル',1950,2050,'会社発表の設備投資'),
        ('Amazon','約2,200億ドル',2200,None,'現金ベース（物流網への投資も含む）'),
        ('Meta','1,350〜1,450億ドル',1350,1450,'ファイナンスリースの元本返済込み'),
    ]
    ys=[230,400,570,740]
    f.line(X(0),200,X(0),850,T['ink'],3)
    f.line(X(0),850,X(2400),850,T['ink'],3)
    for t in (0,500,1000,1500,2000,2400):
        f.line(X(t),850,X(t),862,T['ink'],2)
        f.text(X(t),876,f'{t:,}',28,T['ink'],'mt')
    f.text(1868,850,'億ドル',28,T['ink'],'lm',bold=True)
    for y,(name,lab,a,b,scope) in zip(ys,rows):
        f.text(80,y,name,30,T['ink'],'lm',bold=True)
        f.text(80,y+36,scope,28,T['ink'],'lm')
        if b is None:
            f.circle(X(a),y,12,fill=T['acc'])
            f.text(X(a)+18,y,lab,28,T['ink'],'lm',bold=True)
        else:
            f.line(X(a),y,X(b),y,T['acc'],6)
            f.line(X(a),y-12,X(a),y+12,T['acc'],4)
            f.line(X(b),y-12,X(b),y+12,T['acc'],4)
            f.circle(X((a+b)/2),y,10,fill=T['acc'])
            f.text(X(b)+16,y,lab,28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=940)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,520,340,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(300,200,'設備を調達',30,T['ink'],'ma',bold=True)
    f.text(300,260,'電力確保・稼働',30,T['ink'],'ma',bold=True)
    f.arrow(530,245,700,245,T['ink'],3,16)
    hatchbar(f,720,150,1920,330,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(750,175,'予定どおりなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('計算枠が広がりうる。追加枠の時期と地域が利用企業の目安になる。',28,1100)):
        f.text(750,225+j*36,l,28,T['ink'],'lt')
    chip(f,750,280,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,720,360,1920,540,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(750,385,'供給が遅れるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('計算枠の追加は後ずれしうる。',28,1100)):
        f.text(750,435+j*36,l,28,T['ink'],'lt')
    chip(f,750,480,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.arrow(530,245,700,430,T['ink'],3,16)
    # facts box
    f.rect(80,570,1920,780,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,600,'決算の観測値（実績）',28,T['ink'],'lt',bold=True)
    f.text(110,655,'Google Cloud 2026年7〜9月期売上高 307億ドル（前年同期比103%増）',28,T['ink'],'lt')
    f.text(110,705,'Amazon 直近12カ月のフリーキャッシュフロー 424億ドルの流出',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=810)
    return f
