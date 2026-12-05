from sk import *
SL='P22-trial-retail-ai'
T=dict(bg='#EEF1F3',panel='#F6F8F9',ttl='#1A2C3A',ink='#1A2C3A',acc='#2A5E8A',hatch='#C9D4DC',r=12,edge='#C8D0D4')
def deco(f):
    # handheld terminal keypad grid (not cart casters / trial worlds)
    f.rect(0,0,2000,16,fill='#1A2C3A')
    for x in range(40,1960,36):
        f.rect(x,20,x+20,40,outline='#2A5E8A',width=2)
    for y in (1105,1115):
        f.line(0,y,2000,y,'#3D7A5C',2)
def fig1(D):
    f=new(SL,D,T,deco)
    items=[('グロサリー',23,'#1A2C3A'),('菓子',6,'#2A5E8A'),('生活消耗品',16,'#3D7A5C'),('日配品',17,'#1A2C3A')]
    x0,x1=520,1600
    def X(v): return x0+(x1-x0)*v/25.0
    f.text(80,150,'実証時の補充作業人時。各店の総人時や人件費には換算していない。',28,T['ink'],'lt')
    f.line(x0,200,x0,780,T['ink'],3)
    y=230
    for name,v,c in items:
        f.text(x0-16,y+35,name,28,T['ink'],'rm',bold=True)
        f.rect(x0,y,X(v),y+70,fill=c)
        f.text(X(v)+16,y+35,f'{v}％削減',32,T['ink'],'lm',bold=True)
        y+=130
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,700,300,fill=T['panel'],outline='#2A5E8A',width=3,r=12)
    f.text(110,175,'発注側の公表事実',28,'#2A5E8A','lt',bold=True)
    f.text(110,230,'AI発注の本格導入完了 264店',28,T['ink'],'lt',bold=True)
    f.rect(740,145,1360,300,fill=T['panel'],outline='#3D7A5C',width=3,r=12)
    f.text(770,175,'会計側の公表事実',28,'#3D7A5C','lt',bold=True)
    f.text(770,230,'小型カートの横幅 従来比約20％縮小',28,T['ink'],'lt',bold=True)
    hatchbar(f,1400,145,1920,300,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,1420,155,'会社計画（欄外）',28,T['acc'],'#fff',padx=8,pady=4)
    f.text(1420,210,'出店・改装投資',28,T['ink'],'lt')
    f.text(1420,245,'3年間で1,200億円',28,T['ink'],'lt',bold=True)
    f.text(1420,278,'（DX単独投資ではない）',28,T['ink'],'lt')
    chip(f,80,320,'条件分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,370,960,620,T['panel'],T['hatch'],edge='#2A5E8A',r=12)
    f.text(110,400,'発注側の条件',28,'#2A5E8A','lt',bold=True)
    for j,l in enumerate(f.wrap('補充・発注確認の人時が減り、欠品率は同程度',28,800)):
        f.text(110,450+j*36,l,28,T['ink'],'lt')
    hatchbar(f,1040,370,1920,620,T['panel'],T['hatch'],edge='#3D7A5C',r=12)
    f.text(1070,400,'会計側の条件',28,'#3D7A5C','lt',bold=True)
    for j,l in enumerate(f.wrap('ピーク時の待ち時間と案内込みの会計人時が減る',28,800)):
        f.text(1070,450+j*36,l,28,T['ink'],'lt')
    # merge then split
    f.line(520,620,520,650,T['ink'],3)
    f.line(1480,620,1480,650,T['ink'],3)
    f.line(520,650,1480,650,T['ink'],3)
    f.line(1000,650,1000,680,T['ink'],3)
    f.rect(560,670,1440,820,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1000,700,'勤務表への反映と、保守・教育費込みの採算を確認',28,T['ink'],'mm',bold=True)
    f.text(1000,750,'改装時の採用を検討',28,T['ink'],'mm')
    f.text(1000,785,'導入範囲を絞る',28,T['ink'],'mm')
    chip(f,1280,780,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    # chip at 780 may overlap the bottom box. Move later if needed.
    foot(f,T,D['notes'],y=860)
    return f
