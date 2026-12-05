from sk import *
SL='P24-monogatari'
T=dict(bg='#F4EFE8',panel='#FBF7F2',ttl='#1A3040',ink='#1A3040',acc='#3A6A8A',hatch='#D4DCE4',r=12,edge='#D8D0C6')
def deco(f):
    # nabe-lid steam holes + ceramic glaze ticks (not 物語 S38 world)
    f.rect(0,0,2000,14,fill='#1A3040')
    for x in range(50,1960,70):
        f.circle(x,32,5,fill='#3A6A8A')
        f.circle(x+18,32,3,fill='#3A6A8A')
    for x in range(30,1970,40):
        f.line(x,1112,x,1125,'#C4A888',3)
def fig1(D):
    f=new(SL,D,T,deco)
    rows=[
        ('国内直営',54,9,16.7),
        ('国内FC',9,4,44.4),
        ('海外',35,11,31.4),
    ]
    x0,x1=480,1500
    def X(v): return x0+(x1-x0)*v/54.0  # common store axis, max 54
    f.text(80,150,'共通の店数軸（通期計画の最大は54店）。進捗率は筆者計算。',28,T['ink'],'lt')
    y=220
    for name,plan,act,pct in rows:
        f.text(x0-16,y+35,name,28,T['ink'],'rm',bold=True)
        hatchbar(f,x0,y,X(plan),y+70,T['panel'],T['hatch'],edge=T['acc'])
        f.rect(x0,y,X(act),y+70,fill='#1A3040')
        f.text(X(act),y-8,f'第1四半期 {act}店',28,T['ink'],'mb',bold=True)
        f.text(X(plan)+16,y+20,f'通期計画 {plan}店',28,T['ink'],'lm',bold=True)
        f.text(X(plan)+16,y+52,f'進捗 {pct}％（筆者計算）',28,T['ink'],'lm')
        y+=140
    f.line(x0,640,X(54),640,T['ink'],3)
    for t in (0,20,40,54):
        f.line(X(t),640,X(t),652,T['ink'],2)
        f.text(X(t),668,f'{t}店',28,T['ink'],'mt')
    f.text(80,720,'全体：通期計画 98店、第1四半期実績 24店、進捗 24.5％（筆者計算）',30,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,620,360,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,185,'起点（実績）',28,T['ink'],'lt',bold=True)
    f.text(110,245,'2026年9月末 939店',32,T['ink'],'lt',bold=True)
    f.rect(80,400,620,560,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,430,'起点近くの更新（実績）',28,T['ink'],'lt',bold=True)
    f.text(110,490,'2026年10月末 946店',32,T['ink'],'lt',bold=True)
    f.line(620,255,860,255,T['ink'],3)
    hatchbar(f,860,150,1920,360,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(890,175,'残りの新規出店計画 74店をすべて出店',28,T['ink'],'lt',bold=True)
    f.text(890,230,'2027年6月末の試算 1,013店',32,T['ink'],'lt',bold=True)
    f.text(890,285,'（退店などによる増減なし・筆者計算）',28,T['ink'],'lt')
    chip(f,800,390,'条件付きの分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    f.line(1360,360,1360,430,T['ink'],3)
    f.line(900,430,1800,430,T['ink'],3)
    f.line(900,430,900,460,T['ink'],3)
    f.line(1800,430,1800,460,T['ink'],3)
    hatchbar(f,800,470,1320,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(830,510,'退店などによる増減なし',28,T['ink'],'lt',bold=True)
    f.text(830,570,'試算 1,013店を維持',28,T['ink'],'lt')
    chip(f,830,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1400,470,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1430,510,'退店あり',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('他の増減がない条件では、試算を下回る',28,460)):
        f.text(1430,570+j*36,l,28,T['ink'],'lt')
    chip(f,1430,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
