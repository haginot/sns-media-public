from sk import *
SL='P07-burgerking-600'
T=dict(bg='#F7F1E6',panel='#FBF7F0',ttl='#2A1C14',ink='#2A1C14',acc='#6A3A28',hatch='#D2B8A0',r=12,edge='#E2D4C4')
def deco(f):
    # wax-paper wrapper folds + pickle-slice rings (new world; not takeout-bag / lunch tray)
    f.rect(0,0,2000,18,fill='#E8DCC8')
    for x in range(0,2000,80):
        f.line(x,0,x+40,18,'#C4A888',2)
    for cx,cy in ((50,80),(1950,80),(50,1050),(1950,1050)):
        f.circle(cx,cy,22,outline='#4A6A38',width=3)
        f.circle(cx,cy,10,outline='#4A6A38',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    items=[
        dict(n='2024年12月末',v=254,col='#E8D4C0',lab='254店',kind='plan',sub='予定',hatch=T['hatch'],edge=T['acc']),
        dict(n='2025年12月30日',v=337,col='#E8D4C0',lab='337店',kind='plan',sub='予定',hatch=T['hatch'],edge=T['acc']),
        dict(n='2026年12月15日',v=401,col='#E8D4C0',lab='401店',kind='plan',sub='予定',hatch=T['hatch'],edge=T['acc']),
    ]
    xs=vbars_mix(f,T,200,1800,760,200,items,450)
    # deltas between bars
    f.text((xs[0]+xs[1])/2,180,'＋83店増（筆者計算）',28,T['ink'],'mm',bold=True)
    f.line(xs[0]+80,200,xs[1]-80,200,T['acc'],2)
    f.text((xs[1]+xs[2])/2,180,'＋64店増（筆者計算）',28,T['ink'],'mm',bold=True)
    f.line(xs[1]+80,200,xs[2]-80,200,T['acc'],2)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    cases=[
        ('直近並み','468店前後','翌年 132店増'),
        ('以前の比較期間並み','484店前後','翌年 116店増'),
        ('目標まで一定ペース','約502店','翌年 約98店増'),
    ]
    # 401 to 600 scale
    x0,x1=400,1500
    def X(v): return x0+(x1-x0)*v/600.0
    chip(f,70,155,'各ケースは筆者予想',28,'#7A4A28','#fff',padx=12,pady=5)
    f.line(x0,190,x1,190,T['ink'],2)
    for t,lab in ((0,'0'),(401,'401'),(468,'468'),(502,'502'),(600,'600')):
        f.line(X(t),190,X(t),198,T['ink'],2); f.text(X(t),176,lab,28,T['ink'],'mb')
    y=230
    for name,end,rest in cases:
        # parse approx
        ev={'468店前後':468,'484店前後':484,'約502店':502}[end]
        f.text(x0-16,y+40,name,28,T['ink'],'rm',bold=True)
        hatchbar(f,x0,y,X(ev),y+80,T['panel'],T['hatch'],edge=T['acc'])
        f.text(X(ev)-8,y+40,end,28,T['ink'],'rm',bold=True)
        f.dash(X(ev),y+40,X(600),y+40,T['acc'],3,10,8)
        f.dash(X(600),y,X(600),y+80,T['acc'],2,6,4)
        f.text(X(600)+16,y+24,'会社目標 600店',28,T['ink'],'lm',bold=True)
        f.text(X(600)+16,y+56,rest,28,T['ink'],'lm')
        y+=130
    f.text(x0,640,'起点 2026年12月15日 401店（予定）から、2027年末の試算値までを着色',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=700)
    return f
