from sk import *
SL='P45-green-expo-2027'
T=dict(bg='#F1F5F0',panel='#F6F9F5',ttl='#1A3A2A',ink='#1A3A2A',acc='#1A4A32',hatch='#C8D8CC',r=12,edge='#C5D0C4')
def deco(f):
    # seed-packet tear notches + greenhouse glazing-bar clips (not rosette / mint grid)
    for x in range(40,1960,36):
        f.poly([(x,0),(x+10,16),(x+20,0)], fill='#1A4A32')
    for y in range(80,1060,90):
        f.rect(1974,y,1994,y+24,outline='#1A4A32',width=2,r=2)
        f.line(1978,y+12,1990,y+12,T['acc'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'累計販売枚数。通期パスを含む',28,T['ink'],'lt',bold=True)
    vals=[2899344,3178567]
    labs=['2,899,344枚','3,178,567枚']
    names=['2026年10月18日時点','2026年11月18日時点']
    x0,x1,z,top=280,1280,800,220
    vmax=3800000
    s=(z-top)/vmax
    f.line(x0,z,x1,z,T['ink'],3)
    f.line(x0,z,x0,top,T['ink'],3)
    f.text(x0-8,top-8,'枚',28,T['ink'],'rb',bold=True)
    step=(x1-x0)/2; bw=step*0.4
    for i,(v,lab,nm) in enumerate(zip(vals,labs,names)):
        cx=x0+step*(i+.5)
        y=z-v*s
        f.rect(cx-bw/2,y,cx+bw/2,z,fill=T['acc'])
        f.text(cx,y-12,lab,30,T['ink'],'mb',bold=True)
        f.text(cx,z+16,nm,28,T['ink'],'mt',bold=True)
    # difference panel
    f.rect(1360,280,1920,700,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1400,320,'差',28,T['ink'],'lt',bold=True)
    f.text(1400,380,'279,223枚',36,T['ink'],'lt',bold=True)
    chip(f,1400,470,'筆者計算',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,960,300,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(110,170,'公表事実',28,T['ink'],'lt',bold=True)
    f.text(110,220,'2026年9月18日　来場日時・駅シャトル・駐車場の予約開始',28,T['ink'],'lt')
    f.rect(1040,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(1070,170,'公表事実',28,T['ink'],'lt',bold=True)
    f.text(1070,220,'2026年11月30日　夜間催事の概要公表',28,T['ink'],'lt')
    chip(f,80,325,'下段の分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    items=[
        (80,'往路の乗り換えに余裕があるなら','往路の軽食需要が駅周辺に出やすい'),
        (720,'夜間催事後も営業・空席があるなら','復路の外食需要が駅周辺に回る余地がある'),
        (1360,'来場車と地元客・配送の時間帯が重なるなら','地元客の減少や納品の遅れが追加需要を打ち消しうる'),
    ]
    for x,cond,out in items:
        hatchbar(f,x,390,x+580,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
        for j,l in enumerate(f.wrap(cond,28,548)):
            f.text(x+16,415+j*32,l,28,T['ink'],'lt',bold=True)
        f.arrow(x+290,520,x+290,555,T['ink'],3,12)
        for j,l in enumerate(f.wrap(out,28,548)):
            f.text(x+16,570+j*32,l,28,T['ink'],'lt')
        chip(f,x+16,740,'筆者予想',28,T['acc'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=860)
    return f
