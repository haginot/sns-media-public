from sk import *
from datetime import date
SL='P39-ai-safety-deadlines'
T=dict(bg='#F1F0EC',panel='#F7F6F2',ttl='#1A2A38',ink='#1A2A38',law='#1A3A58',pol='#4A5A3A',co='#6A4A2A',hatch='#D0D0C8',r=12,edge='#D0CCC4')
def deco(f):
    # compliance-calendar punch holes + official-date window frames (not gazette rules / directory tabs)
    for y in range(80,1060,90):
        f.circle(16,y,7,outline='#1A2A38',width=2)
    for x in range(80,1900,220):
        f.rect(x,8,x+70,36,outline='#1A3A58',width=2,r=3)
        f.line(x+8,22,x+62,22,T['ink'],1)
def fig1(D):
    f=new(SL,D,T,deco)
    t0=date(2025,6,1); t1=date(2028,11,1)
    x0,x1=300,1920
    def X(d):
        return x0+(x1-x0)*((d-t0).days)/(t1-t0).days
    # year axis only (no month labels that collide with event dates)
    ay=175
    f.line(x0,ay,x1,ay,T['ink'],2)
    for y in (2025,2026,2027,2028):
        d=date(y,1,1 if y>2025 else 8); 
        # 2025 starts mid-year; put 2025 at Aug and also a 2025 mark at left
        pass
    for y,m,lab in ((2025,8,'2025年'),(2026,1,'2026年'),(2027,1,'2027年'),(2028,1,'2028年')):
        x=X(date(y,m,1))
        f.line(x,ay,x,ay+10,T['ink'],2)
        f.text(x,ay-8,lab,28,T['ink'],'mb')
    lanes=[
        (250,'EU',T['law'],150),
        (430,'日本',T['pol'],140),
        (590,'ニューヨーク州',T['law'],130),
        (740,'Anthropic',T['co'],150),
    ]
    # slightly tighter lanes; descriptions inside
    # actually rewrite positions more carefully below
    # EU lane
    ye=300
    f.rect(70,230,270,380,fill=T['panel'],outline=T['law'],width=2,r=8)
    f.text(170,305,'EU',30,T['ink'],'mm',bold=True)
    f.line(300,ye,1920,ye,'#D0CCC4',2)
    # events with staggered labels
    # 2025-08-02: below-right of point, clear of axis
    e1=X(date(2025,8,2))
    f.circle(e1,ye,8,fill=T['law'])
    f.text(e1+14,ye+22,'2025年8月2日',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('旧来の汎用AIモデルを区切る基準日',28,420)):
        f.text(e1+14,ye+54+j*30,l,28,T['ink'],'lt')
    # 2027-08-01 above-left of cluster
    e2=X(date(2027,8,1))
    e3=X(date(2027,8,2))
    e4=X(date(2027,12,2))
    e5=X(date(2028,8,2))
    f.circle(e2,ye,8,fill=T['law'])
    f.circle(e3,ye,8,fill=T['law'])
    f.line(e2,ye-16,e2,ye-40,T['ink'],2)
    f.text(e2-8,ye-46,'2027年8月1日',28,T['ink'],'rb',bold=True)
    f.text(e2-8,ye-78,'実務指針の公表期限',28,T['ink'],'rb')
    # 8/2 below
    f.line(e3,ye+16,e3,ye+36,T['ink'],2)
    f.text(e3+10,ye+40,'2027年8月2日',28,T['ink'],'lt',bold=True)
    f.text(e3+10,ye+72,'旧来モデルの適合期限',28,T['ink'],'lt')
    # 12/2 above-right
    f.circle(e4,ye,8,fill=T['law'])
    f.line(e4,ye-16,e4,ye-40,T['ink'],2)
    f.text(e4+8,ye-46,'2027年12月2日',28,T['ink'],'lb',bold=True)
    f.text(e4+8,ye-78,'附属書IIIの適用開始',28,T['ink'],'lb')
    # 2028-08-02
    f.circle(e5,ye,8,fill=T['law'])
    f.text(e5,ye+22,'2028年8月2日',28,T['ink'],'mt',bold=True)
    for j,l in enumerate(f.wrap('附属書I組み込み高リスクAIの適用開始',28,340)):
        f.text(e5,ye+54+j*30,l,28,T['ink'],'mt')
    # Japan
    yj=500
    f.rect(70,440,270,570,fill=T['panel'],outline=T['pol'],width=2,r=8)
    f.text(170,505,'日本',30,T['ink'],'mm',bold=True)
    f.line(300,yj,1920,yj,'#D0CCC4',2)
    xj=X(date(2026,7,14))
    f.circle(xj,yj,8,fill=T['pol'])
    f.text(xj,yj-22,'2026年7月14日',28,T['ink'],'mb',bold=True)
    for j,l in enumerate(f.wrap('第Ⅱ期計画の閣議決定（起点）。制度の継続見直し方針',28,560)):
        f.text(xj,yj+20+j*30,l,28,T['ink'],'mt')
    # NY
    yn=655
    f.rect(70,600,270,720,fill=T['panel'],outline=T['law'],width=2,r=8)
    f.text(170,660,'ニューヨーク州',28,T['ink'],'mm',bold=True)
    f.line(300,yn,1920,yn,'#D0CCC4',2)
    xn=X(date(2027,1,1))
    f.circle(xn,yn,8,fill=T['law'])
    f.text(xn,yn-22,'2027年1月1日',28,T['ink'],'mb',bold=True)
    f.text(xn,yn+20,'RAISE法の透明性条項の施行',28,T['ink'],'mt')
    # Anthropic: narrow January band + readable callout to the right
    ya=810
    f.rect(70,750,270,900,fill=T['panel'],outline=T['co'],width=2,r=8)
    f.text(170,825,'Anthropic',28,T['ink'],'mm',bold=True)
    f.line(300,ya,1920,ya,'#D0CCC4',2)
    xa0,xa1=X(date(2027,1,1)),X(date(2027,1,31))
    # make band at least 18px wide
    if xa1-xa0<18: xa1=xa0+18
    f.rect(xa0,ya-12,xa1,ya+12,fill=T['panel'],outline=T['co'],width=3)
    f.dashrect(xa0,ya-12,xa1,ya+12,T['co'],3,8,6)
    # callout to the right
    f.line(xa1,ya,xa1+40,ya,T['co'],2)
    f.rect(xa1+40,ya-70,xa1+40+620,ya+70,fill=T['panel'],outline=T['co'],width=2,r=8)
    f.text(xa1+56,ya-48,'2027年1月（幅）',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('次期モデルの事前学習。延期幅の下限は6週間。会社の説明・条件つき',28,580)):
        f.text(xa1+56,ya-10+j*30,l,28,T['ink'],'lt')
    foot(f,T,D['notes'],y=940)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,140,'条件から先は筆者予想',28,T['law'],'#fff',padx=12,pady=5)
    rows=[
        ('EU・モデル調達','2027年8月2日  旧来の汎用モデルの適合期限',
         '継続提供なら、版と資料を確認する。','提供終了なら、切替後の業務を試験する。'),
        ('EU・採用システム','2027年12月2日  附属書IIIの適用開始日',
         '人の監督・ログを確認できるなら、対象業務を広げやすい。','確認にベンダー対応が要るなら、限定工程から試す。'),
        ('日本・行政調達','2026年7月14日  第Ⅱ期計画の閣議決定',
         '評価方法や責任分担が調達仕様に入るなら、民間提案にも流用しやすい。','提出形式が異なる場合は、個別審査が残る。'),
        ('Anthropic・製品導入','2026年11月  事前学習の延期に関する公表',
         '延期が長引くなら、現行版で先行する用途と後継版を待つ用途に分かれる。',None),
    ]
    y=195
    for i,(head,start,a,b) in enumerate(rows):
        h=155 if b else 155
        f.rect(80,y,500,y+h,fill=T['panel'],outline=T['ink'],width=2,r=8)
        f.text(100,y+16,head,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(start,28,380)):
            f.text(100,y+56+j*32,l,28,T['ink'],'lt')
        if b:
            hatchbar(f,530,y,1190,y+h,T['panel'],T['hatch'],edge=T['law'],r=8)
            for j,l in enumerate(f.wrap(a,28,630)):
                f.text(550,y+20+j*32,l,28,T['ink'],'lt')
            hatchbar(f,1220,y,1920,y+h,T['panel'],T['hatch'],edge=T['law'],r=8)
            for j,l in enumerate(f.wrap(b,28,670)):
                f.text(1240,y+20+j*32,l,28,T['ink'],'lt')
            f.arrow(500,y+h/2,522,y+h/2,T['ink'],2,10)
        else:
            hatchbar(f,530,y,1920,y+h,T['panel'],T['hatch'],edge=T['co'],r=8)
            for j,l in enumerate(f.wrap(a,28,1340)):
                f.text(550,y+30+j*32,l,28,T['ink'],'lt')
            chip(f,550,y+h-42,'筆者予想',28,T['co'],'#fff',padx=8,pady=3)
            f.arrow(500,y+h/2,522,y+h/2,T['ink'],2,10)
        y+=h+12
    # chip 筆者予想 once more at top already; add small chips on first rows if space - might crowd. Top chip covers all.
    foot(f,T,D['notes'],y=900)
    return f
