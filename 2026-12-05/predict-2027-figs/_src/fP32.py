from sk import *
SL='P32-hr-services-ai'
T=dict(bg='#F3F2EE',panel='#F8F7F4',ttl='#1A2C38',ink='#1A2C38',acc='#3A6A7A',hatch='#D0D6D8',r=12,edge='#D0CCC6')
def deco(f):
    # org-chart connector dots + business-card letterpress plate marks
    f.rect(0,0,2000,14,fill='#1A2C38')
    for x in range(80,1920,80):
        f.circle(x,32,4,fill='#3A6A7A')
        f.line(x,32,x+80,32,'#C8D0D4',1)
    for x in range(40,1960,100):
        f.rect(x,1108,x+60,1122,outline='#3A6A7A',width=1)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'共通の日付軸。期末と完了は形の異なる点。金額に比例する棒は使っていない。',28,T['ink'],'lt')
    # date axis Jul-Nov 2026
    # Jul 31, Sep 1, Sep 30, Nov 16
    import datetime
    d0=datetime.date(2026,7,15)
    d1=datetime.date(2026,11,30)
    def X(s):
        d=datetime.date(*[int(x) for x in s.split('-')]) if isinstance(s,str) else s
        return 280+1440*(d-d0).days/(d1-d0).days
    y0,y1=280,430
    # ticks
    f.line(X('2026-07-15'),520,X('2026-11-30'),520,T['ink'],3)
    for ds,lab in (('2026-07-31','7/31'),('2026-09-01','9/1'),('2026-09-30','9/30'),('2026-11-16','11/16')):
        f.line(X(ds),512,X(ds),528,T['ink'],2)
        f.text(X(ds),548,lab,28,T['ink'],'mt')
    # KF band
    f.rect(200,200,1900,340,fill=T['panel'],outline=T['edge'],width=2,r=10)
    f.text(220,230,'Korn Ferry',28,T['ink'],'lt',bold=True)
    f.circle(X('2026-07-31'),270,16,fill='#1A2C38')
    # labels above band may clip title/legend - put to the side of points
    f.rect(X('2026-09-01')-14,256,X('2026-09-01')+14,284,fill=T['bg'],outline='#3A6A7A',width=4)
    # Aon band
    f.rect(200,360,1900,500,fill=T['panel'],outline=T['edge'],width=2,r=10)
    f.text(220,390,'Aon',28,T['ink'],'lt',bold=True)
    f.circle(X('2026-09-30'),430,16,fill='#1A2C38')
    f.rect(X('2026-11-16')-14,416,X('2026-11-16')+14,444,fill=T['bg'],outline='#3A6A7A',width=4)
    # captions under axis to avoid overlap
    f.text(80,600,'Korn Ferry　期末 2026年7月31日（四半期フィー収入 7億5,650万ドル）　AMS買収完了 2026年9月1日（四角）',28,T['ink'],'lt')
    f.text(80,650,'Aon　期末 2026年9月30日（四半期売上高 41億ドル）　USI買収完了 2026年11月16日（四角）',28,T['ink'],'lt')
    f.text(80,700,'直近実績の期末は、それぞれの買収完了より前に来る。',28,T['ink'],'lt',bold=True)
    # date labels on axis may collide with band - axis at 520, bands end 500. tight.
    foot(f,T,D['notes'],y=780)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(700,145,1300,250,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1000,175,'2027年',32,T['ink'],'mm',bold=True)
    f.text(1000,220,'（AonがUSIを含む見通しを更新するとした年）',28,T['ink'],'mm')
    chip(f,80,160,'各枝は筆者予想（金額・変化率は置かない）',28,T['acc'],'#fff',padx=12,pady=5)
    cases=[
        (80,'採用代行','固定料金を維持する場合と、成果連動へ移行する場合','契約当たり採算、成約連動の売上の現れ方が変わる'),
        (700,'保険・福利厚生','既存顧客への追加販売が進む場合','追加契約として売上が積み上がりやすい'),
        (1320,'人事ソフト','有料機能への移行が進む場合','契約更新と有料機能への移行が収益の現れ方になる'),
    ]
    for x,h,a,b in cases:
        hatchbar(f,x,290,x+600,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
        f.text(x+20,325,h,30,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(a,28,560)):
            f.text(x+20,390+j*36,l,28,T['ink'],'lt')
        for j,l in enumerate(f.wrap(b,28,560)):
            f.text(x+20,540+j*36,l,28,T['ink'],'lt')
        chip(f,x+20,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
