from sk import *
SL='P08-aeon-midplan'
T=dict(bg='#EFECE6',panel='#F7F4EE',ttl='#1C1A16',ink='#1C1A16',acc='#3A5A48',hatch='#C4C0A8',r=12,edge='#D4D0C4')
def deco(f):
    # escalator groove lines + terrazzo chips (new world; not aeon pink/moss annual 18)
    f.rect(0,0,2000,20,fill='#E0DCD0')
    for x in range(0,2000,8):
        f.line(x,0,x+6,20,'#3A5A48',1)
    for cx,cy in ((40,80),(1960,80),(40,1055),(1960,1055)):
        f.circle(cx,cy,5,fill='#8A7A62'); f.circle(cx+10,cy+6,4,fill='#6A8A70'); f.circle(cx-8,cy+8,3,fill='#A09078')
def fig1(D):
    f=new(SL,D,T,deco)
    # top: two pairs
    f.text(70,145,'通期実績と通期目標',30,T['ink'],'lt',bold=True)
    # revenue
    f.text(80,190,'連結営業収益',28,T['ink'],'lt',bold=True)
    x0=80
    # 10.7153 vs 15, scale 16
    def Xr(v): return 80+v/16*700
    f.rect(80,230,Xr(10.7153),300,fill=T['acc'])
    f.text(Xr(10.7153)+12,265,'2025年度実績 10兆7,153億円',28,T['ink'],'lm',bold=True)
    hatchbar(f,80,315,Xr(15),385,T['panel'],T['hatch'],edge=T['acc'])
    f.text(Xr(15)/2+40,350,'2030年度目標 15兆円',28,T['ink'],'mm',bold=True)
    # profit separate axis
    f.text(1000,190,'連結営業利益',28,T['ink'],'lt',bold=True)
    def Xp(v): return 1000+v/5500*500
    f.rect(1000,230,Xp(2704.59),300,fill='#4A3A28')
    f.text(Xp(2704.59)+12,265,'実績 2,704億59百万円',28,T['ink'],'lm',bold=True)
    hatchbar(f,1000,315,Xp(5300),385,T['panel'],T['hatch'],edge='#4A3A28')
    f.text(Xp(5300)+12,350,'目標 5,300億円',28,T['ink'],'lm',bold=True)
    # bottom diverging mid-year
    f.text(70,430,'2027年2月期中間期の営業利益・前年同期差',28,T['ink'],'lt',bold=True)
    mid=900
    def X(v): return mid+v/400*6.5  # 369 is max, 124
    def X(v): return mid + v*1.4
    f.line(X(-200),500,X(400),500,T['ink'],2)
    f.line(mid,500,mid,780,T['ink'],3)
    for t in (-200,0,200,400):
        f.line(X(t),500,X(t),508,T['ink'],2)
        f.text(X(t),486,str(int(t)),28,T['ink'],'mb')
    rows=[('連結',126.14,'＋126億14百万円',T['acc']),
          ('GMS',-124.06,'−124億6百万円','#8A3A3A'),
          ('ヘルス＆ウエルネス',369.82,'＋369億82百万円','#2A6A58')]
    y=530
    for name,v,lab,c in rows:
        if v>=0:
            f.rect(mid,y,X(v),y+70,fill=c)
            f.text(X(v)+12,y+35,lab,28,T['ink'],'lm',bold=True)
            f.text(mid-12,y+35,name,28,T['ink'],'rm',bold=True)
        else:
            f.rect(X(v),y,mid,y+70,fill=c)
            f.text(X(v)-12,y+35,lab,28,T['ink'],'rm',bold=True)
            f.text(mid+12,y+35,name,28,T['ink'],'lm',bold=True)
        y+=80
    foot(f,T,D['notes'],y=780)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,155,700,330,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(100,185,'春に確認する起点',28,T['ink'],'lt',bold=True)
    f.text(100,230,'連結営業利益予想 3,400億円',28,T['ink'],'lt')
    f.text(100,270,'中間期 GMS営業損失 126億31百万円',28,T['ink'],'lt')
    f.text(100,310,'既存店総労働時間 64,495,416時間',28,T['ink'],'lt')
    f.text(100,348,'（前年同期差 −484,001時間）',28,T['ink'],'lt')
    # three condition boxes
    boxes=[
        (155,'GMSの下期増益と利益率改善','条件が成立したかは春の確認項目'),
        (370,'連結予想到達・GMS下期減益','条件が成立したかは春の確認項目'),
        (585,'店舗作業時間とセンターを含む費用が減少','両方が確認できた場合に物流効果を判定'),
    ]
    for y,h,b in boxes:
        hatchbar(f,760,y,1920,y+190,T['panel'],T['hatch'],edge=T['acc'])
        chip(f,780,y+16,'筆者予想につなぐ見立て',28,'#7A4A28','#fff',padx=10,pady=4)
        f.text(780,y+80,h,32,T['ink'],'lt',bold=True)
        f.text(780,y+130,b,28,T['ink'],'lt')
    foot(f,T,D['notes'],y=800)
    return f
