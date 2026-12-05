from sk import *
SL='P04-yamada-edion'
T=dict(bg='#ECEEF0',panel='#F8F9FB',ttl='#141A24',ink='#141A24',acc='#2A4A68',hatch='#A8B4C0',r=12,edge='#C8CDD4')
def deco(f):
    # speaker-grille dots (new world; not appliance boxes)
    f.rect(0,0,2000,22,fill='#DDE0E4')
    for y in (6,14):
        for x in range(30,1970,14):
            f.circle(x,y,2,fill='#2A4A68')
    f.rect(0,1104,2000,1125,fill='#DDE0E4')
    for y in (1110,1118):
        for x in range(30,1970,14):
            f.circle(x,y,2,fill='#2A4A68')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(70,155,'2026年3月末の速報値（単純合算）',30,T['ink'],'lt',bold=True)
    chip(f,70,200,'直営',28,T['acc'],'#fff',padx=12,pady=5)
    chip(f,200,200,'FC',28,'#6A8AA0','#fff',padx=12,pady=5)
    x0,x1=380,1680
    def X(v): return x0+(x1-x0)*v/9954
    rows=[('ヤマダHD',957,7817,'957店','7,817店','8,774店'),
          ('エディオン',453,727,'453店','727店','1,180店')]
    y=280
    for name,a,b,sa,sb,st in rows:
        f.text(x0-16,y+50,name,32,T['ink'],'rm',bold=True)
        f.rect(x0,y,X(a),y+100,fill=T['acc'])
        f.rect(X(a),y,X(a+b),y+100,fill='#6A8AA0')
        if X(a)-x0>160: f.text((x0+X(a))/2,y+50,sa,28,'#fff','mm',bold=True)
        else: f.text((x0+X(a))/2,y-14,sa,28,T['ink'],'mb',bold=True)
        f.text((X(a)+X(a+b))/2,y+50,sb,28,'#fff','mm',bold=True)
        y+=160
    f.text(x0,620,'両社合算　直営 1,410店（筆者計算）　／　FC 8,544店（筆者計算）　／　FC含む 9,954店',30,T['ink'],'lt',bold=True)
    f.line(x0,700,x1,700,T['ink'],2)
    for t in (0,1410,8544,9954):
        x=X(t) if t!=8544 else X(1410+8544) if False else X(t)
        # 8544 is FC only not a position on stacked 9954 axis
        if t in (0,1410,9954):
            f.line(X(t),700,X(t),708,T['ink'],2); f.text(X(t),716,f'{t:,}',28,T['ink'],'mt' if t<9954 else 'rt')
    f.text(x1,752,'店',28,T['ink'],'rt')
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # timeline
    steps=[
        ('2026年6月5日','基本合意書の締結・公表','実施済み',True),
        ('2026年11月6日','予定の再掲','実施済み',True),
        ('2027年5〜6月','株式移転計画の作成と\n最終契約の締結・公表予定','予定',False),
        ('2027年6月','両社定時株主総会の予定','予定',False),
        ('2027年10月1日','効力発生と新会社株式の\n上場予定','予定',False),
    ]
    xs=[160,520,900,1280,1680]; y=300
    f.line(xs[0],y,xs[1],y,T['acc'],6)
    f.dash(xs[1],y,xs[-1],y,T['acc'],5,12,8)
    for x,(d,t,st,done) in zip(xs,steps):
        if done: f.circle(x,y,16,fill=T['acc'])
        else:
            f.rect(x-16,y-16,x+16,y+16,fill=T['panel'],outline=T['acc'],width=4)
        f.text(x,y-28,d,28,T['ink'],'mb',bold=True)
        chip(f,x,y+24,st,28,T['acc'] if done else T['panel'], '#fff' if done else T['ink'],padx=10,pady=4,anchor='c',outline=T['acc'],width=2)
        f.para(x,y+80,t,28,300,T['ink'],lh=1.2,bold=True,anchor='c')
    # parallel lane
    f.dashrect(80,560,1920,700,T['acc'],3,10,8)
    f.text(110,600,'当局手続（日付を置かない並行レーン）',30,T['ink'],'lt',bold=True)
    f.text(110,650,'両社で承認・必要な当局手続等がそろえば予定日に向けて進む',28,T['ink'],'lt')
    chip(f,80,730,'筆者予想',28,'#7A4A28','#fff',padx=12,pady=5)
    f.text(260,748,'手続が長引く場合は日程が変わり得る。審査の開始日・終了日や総会との前後関係は表示していない',28,T['ink'],'lm')
    foot(f,T,D['notes'],y=820)
    return f
