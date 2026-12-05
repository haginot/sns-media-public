from sk import *
SL='P29-recruit-indeed'
T=dict(bg='#F3F5F6',panel='#F8FAFB',ttl='#1A3040',ink='#1A3040',acc='#2A7A6E',hatch='#C9D8D4',r=12,edge='#C8D2D4')
def deco(f):
    # job-listing pinboard holes + thumbtack grid (not pegboard)
    f.rect(0,0,2000,14,fill='#1A3040')
    for x in range(40,1960,40):
        f.circle(x,28,3,fill='#2A7A6E')
    for x in range(30,1970,70):
        f.line(x,1110,x,1125,'#1A3040',2)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,150,'2026年7〜9月、前年同期比。棒は足し合わせていない。US ARPJは無料求人を含む日次平均求人数で米国売上を割った数字。',28,T['ink'],'lt')
    # three diverging/same axis bars, -2 to +39, scale -10 to 45
    x0,z=900,500
    def X(v): return z+(x0)*v/45.0  # wait use horizontal from a zero line
    # Better: horizontal bars from 0, negative to the left
    z=700
    def X(v): return z+(1100)*v/45.0
    items=[
        (230,'米国掲載求人',-2,'約−2％','#8A4A3A',None),
        (370,'米国の求人当たり売上','US ARPJ',39,'＋39％','#2A7A6E'),
        (510,'HRテクノロジー事業','米国売上収益',36.6,'＋36.6％','#1A3040'),
    ]
    # rewrite more clearly below
    f.line(z,200,z,680,T['ink'],3)
    f.text(z,185,'0',28,T['ink'],'mb')
    # listing
    f.text(80,280,'米国掲載求人',28,T['ink'],'lm',bold=True)
    f.rect(X(-2),245,z,315,fill='#8A4A3A')
    f.text(X(-2)-16,220,'約−2％',32,T['ink'],'mb',bold=True)
    # ARPJ
    f.text(z-16,420,'米国の求人当たり売上（US ARPJ）',28,T['ink'],'rm',bold=True)
    f.rect(z,385,X(39),455,fill='#2A7A6E')
    f.text(X(39)+12,420,'＋39％',32,T['ink'],'lm',bold=True)
    # revenue
    f.text(z-16,560,'HRテクノロジー事業の米国売上収益',28,T['ink'],'rm',bold=True)
    f.rect(z,525,X(36.6),595,fill='#1A3040')
    f.text(X(36.6)+12,545,'＋36.6％',32,T['ink'],'lm',bold=True)
    f.text(X(36.6)+12,585,'実額 18.2億ドル',28,T['ink'],'lm')
    f.text(80,720,'本文の筆者計算（棒から離して注記）：約＋36.2％',28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    hatchbar(f,80,145,960,300,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,110,160,'会社見通し',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(110,215,'2027年3月期下半期',28,T['ink'],'lt')
    f.text(110,255,'米国 US ARPJ 約＋29％（前年同期比）',28,T['ink'],'lt',bold=True)
    f.rect(1040,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1070,175,'当局実績（政府の欠員数。Indeedの掲載求人とは別指標）',28,T['ink'],'lt',bold=True)
    f.text(1070,230,'2026年10月 米国の欠員数 770万件',28,T['ink'],'lt')
    f.text(1070,270,'（前月からほぼ横ばい）',28,T['ink'],'lt')
    chip(f,80,320,'各条件と帰結は筆者予想（確率や売上予想額は置かない）',28,T['acc'],'#fff',padx=12,pady=5)
    cases=[
        (80,'掲載求人が横ばいで、有料出稿や上位広告が伸びる','求人当たり売上は支えられやすい'),
        (700,'欠員と掲載求人が増え、有料出稿も増える','件数と単価の両方に追い風が出やすい'),
        (1320,'欠員と有料出稿が減り、求人当たり売上も鈍る','見通しの前提は見直しが必要になる'),
    ]
    for x,a,b in cases:
        hatchbar(f,x,375,x+600,720,T['panel'],T['hatch'],edge=T['acc'],r=12)
        for j,l in enumerate(f.wrap(a,28,560)):
            f.text(x+20,405+j*34,l,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(b,28,560)):
            f.text(x+20,530+j*34,l,28,T['ink'],'lt')
        chip(f,x+20,650,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.rect(80,750,1920,860,fill=T['panel'],outline=T['ink'],width=2,r=10)
    f.text(110,785,'確認欄：米国の次回JOLTS公表予定 2027年1月5日（米東部時間）',28,T['ink'],'lt',bold=True)
    f.text(110,825,'政府の欠員数とIndeedの掲載求人は別の指標として見る。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=900)
    return f
