from sk import *
SL='P27-minimum-wage'
T=dict(bg='#F3F1EC',panel='#F9F8F4',ttl='#1A2C38',ink='#1A2C38',acc='#3A5A4A',hatch='#D4D8D0',r=12,edge='#D0CCC6')
def deco(f):
    # yen-coin edge reeds + wage-poster thumbtack row (not price rails)
    f.rect(0,0,2000,14,fill='#1A2C38')
    for x in range(30,1970,18):
        f.line(x,16,x,32,'#3A5A4A',2)
    for x in range(50,1960,80):
        f.circle(x,1110,4,fill='#1A2C38')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,150,'単位は円／時間。共通の横軸。政府目標には到達年を付けていない。',28,T['ink'],'lt')
    x0,x1=280,1720
    def X(v): return x0+(x1-x0)*(v-1100)/450.0  # 1100-1550
    y=420
    f.line(x0,y,x1,y,T['ink'],3)
    # 1121 and 1177 are close: 2025 labels to the left, 2026 to the right
    f.circle(X(1121),y,16,fill='#1A2C38')
    f.text(X(1121)-20,y-44,'2025年度 改定実績',28,T['ink'],'rb',bold=True)
    f.text(X(1121)-20,y+50,'1,121円／時間',32,T['ink'],'rt',bold=True)
    f.circle(X(1177),y,16,fill='#3A5A4A')
    f.text(X(1177)+20,y-44,'2026年度 改定実績',28,T['ink'],'lb',bold=True)
    f.text(X(1177)+20,y+50,'1,177円／時間',32,T['ink'],'lt',bold=True)
    f.circle(X(1500),y,18,fill=T['bg'])
    f.circle(X(1500),y,16,outline='#8A5A20',width=4)
    f.text(X(1500),y-44,'政府目標',28,T['ink'],'mb',bold=True)
    f.text(X(1500),y+50,'1,500円／時間',32,T['ink'],'mt',bold=True)
    # brackets
    f.line(X(1121),y+130,X(1177),y+130,T['acc'],3)
    f.line(X(1121),y+120,X(1121),y+130,T['acc'],3)
    f.line(X(1177),y+120,X(1177),y+130,T['acc'],3)
    f.text((X(1121)+X(1177))/2,y+150,'増額 56円／時間',28,T['ink'],'mt',bold=True)
    f.line(X(1177),y+200,X(1500),y+200,T['acc'],3)
    f.line(X(1177),y+190,X(1177),y+200,T['acc'],3)
    f.line(X(1500),y+190,X(1500),y+200,T['acc'],3)
    f.text((X(1177)+X(1500))/2,y+220,'差 323円／時間（筆者計算）',28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,620,400,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,185,'起点（実績）',28,T['ink'],'lt',bold=True)
    f.text(110,250,'2026年度',28,T['ink'],'lt')
    f.text(110,305,'1,177円／時間',36,T['ink'],'lt',bold=True)
    chip(f,80,430,'各枝は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    f.text(80,480,'端数を丸めた全国加重平均の条件別試算',28,T['ink'],'lt')
    cases=[
        (700,150,'2026年度並み','5.0％','約1,236円／時間','約59円／時間増'),
        (1140,150,'2025年度並み','6.3％','約1,251円／時間','約74円／時間増'),
        (1580,150,'2029年度改定で','約8.42％','約1,276円／時間','約99円／時間増'),
    ]
    # third title too long — use wrap inside
    f.line(620,275,700,275,T['ink'],3)
    for i,(x,y,name,rate,amt,delta) in enumerate(cases):
        hatchbar(f,x,150,x+400 if i<2 else 1920,720,T['panel'],T['hatch'],edge=T['acc'],r=12)
        if i==2:
            f.text(x+20,190,'2029年度改定で',28,T['ink'],'lt',bold=True)
            f.text(x+20,230,'1,500円に届く一定率',28,T['ink'],'lt',bold=True)
        else:
            f.text(x+20,200,name,28,T['ink'],'lt',bold=True)
        f.text(x+20,320,rate,32,T['ink'],'lt',bold=True)
        f.text(x+20,400,amt,32,T['ink'],'lt',bold=True)
        f.text(x+20,470,delta,28,T['ink'],'lt')
        chip(f,x+20,620,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    # start box only to y=400, chip at 430 overlaps? chip is at 80,430 left. columns start 700. ok
    foot(f,T,D['notes'],y=780)
    return f
