from sk import *
SL='P01-sysco-jetro'
T=dict(bg='#E8EEF0',panel='#F7FAFB',ttl='#102033',ink='#1A2A38',acc='#1B6B6A',hatch='#8AAEAC',r=12,edge='#C5D0D4')
def deco(f):
    # cold-chain temp-logger tick marks (new world)
    f.rect(0,0,2000,16,fill='#D5E0E2'); f.rect(0,1109,2000,1125,fill='#D5E0E2')
    for x in range(40,1960,22):
        h=8 if (x//22)%5 else 14
        f.line(x,16-h,x,16,T['acc'],2); f.line(x,1109,x,1109+h,T['acc'],2)
    f.rect(24,80,40,1040,fill='#D5E0E2',r=4)
    f.rect(1960,80,1976,1040,fill='#D5E0E2',r=4)
def fig1(D):
    f=new(SL,D,T,deco)
    # stores
    f.text(70,155,'倉庫店舗数（35州）',32,T['ink'],'lt',bold=True)
    x0,x1,y=560,1680,200
    def X(v): return x0+(x1-x0)*v/180
    f.line(x0,190,x1,190,T['ink'],2)
    for t in (0,50,100,150,170):
        x=X(t); f.line(x,190,x,198,T['ink'],2); f.text(x,176,str(t),28,T['ink'],'mb')
    rows=[(220,'2026年3月30日発表',166,'166店',T['acc'],False),
          (330,'2026年11月4日提出\nの四半期報告書',170,'170店',T['ink'],False)]
    for y,lab,v,txt,c,plan in rows:
        f.text(x0-16,y+36,lab,28,T['ink'],'rm',bold=True)
        f.rect(x0,y,X(v),y+72,fill=c)
        f.text(X(v)+16,y+36,txt,32,T['ink'],'lm',bold=True)
    # dollars separate axis
    f.text(70,470,'2025暦年の事業規模',32,T['ink'],'lt',bold=True)
    def Xd(v): return x0+(x1-x0)*v/180
    f.line(x0,510,x1,510,T['ink'],2)
    for t in (0,21,50,100,160):
        x=Xd(t); f.line(x,510,x,518,T['ink'],2); f.text(x,496,str(t),28,T['ink'],'mb')
    f.text(x1,536,'億ドル',28,T['ink'],'rt')
    rows2=[(540,'売上高','約160億ドル',160,T['acc']),
           (650,'EBITDA','約21億ドル',21,'#3A4A58')]
    for y,lab,txt,v,c in rows2:
        f.text(x0-16,y+36,lab,28,T['ink'],'rm',bold=True)
        f.rect(x0,y,Xd(v),y+72,fill=c)
        f.text(Xd(v)+16,y+36,txt,32,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,70,150,'上段：会社見通しと契約上の期限',28,T['acc'],'#fff',padx=12,pady=6)
    chip(f,620,150,'下段の経路は筆者予想',28,'#7A4A28','#fff',padx=12,pady=6)
    # top milestones
    items=[('2027年1〜3月','会社の完了見通しの目安\n（2027会計年度第3四半期）',T['acc']),
           ('2027年9月30日','未成立なら解除権が\n生じ得る契約上の期限',T['ink']),
           ('2028年3月30日','自動延長1回（6カ月）後\nの期限',T['ink'])]
    xs=[280,1000,1720]; y=280
    f.line(xs[0],y,xs[-1],y,T['acc'],5)
    for x,(d,t,c) in zip(xs,items):
        f.circle(x,y,14,fill=c)
        f.text(x,y-24,d,30,T['ink'],'mb',bold=True)
        f.para(x,y+28,t,28,420,T['ink'],lh=1.25,bold=True,anchor='c')
    # branches
    f.text(70,470,'筆者予想の経路',30,T['ink'],'lt',bold=True)
    paths=[
        (520,'四半期内に完了条件を満たす','HSRクリアランスとほかの完了条件を充足して完了',T['acc']),
        (620,'審査が続く','2027年9月30日の期限に向かう',T['ink']),
        (720,'延長条件を満たす','6カ月自動延長 → 2028年3月30日',T['ink']),
        (820,'延長条件を満たさず、解除権を行使','契約終了に至る（解除権を行使）','#7A4A28'),
    ]
    for y,h,b,c in paths:
        f.dashrect(90,y,1910,y+88,c,3,10,8)
        hatchbar(f,90,y,90+18,y+88,T['panel'],T['hatch'],edge=c,ew=0)
        f.text(130,y+28,h,30,c,'lt',bold=True)
        f.text(130,y+62,b,28,T['ink'],'lt')
    foot(f,T,D['notes'],y=930)
    return f
