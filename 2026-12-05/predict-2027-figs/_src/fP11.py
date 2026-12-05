from sk import *
SL='P11-starbucks-fy27'
T=dict(bg='#F3EBE0',panel='#FBF6F0',ttl='#1C2C38',ink='#1C2C38',acc='#6B3E2E',hatch='#E2CDB8',r=12,edge='#D8C8B8')
def deco(f):
    # corrugated cup-sleeve ridges (not coffee beads / annual Starbucks worlds)
    f.rect(0,0,2000,18,fill='#6B3E2E')
    for y in (18,26,34):
        f.line(0,y,2000,y,'#C9A888',2)
    for x in range(30,1970,90):
        f.line(x,1088,x+40,1125,'#6B3E2E',2)
def fig1(D):
    f=new(SL,D,T,deco)
    groups=[
        ('2026年度第2四半期',4.4,2.6,7.1,'売上高 7.1%増'),
        ('2026年度第4四半期',2.7,5.0,7.9,'売上高 7.9%増'),
        ('2026年度通期',3.6,3.0,6.6,'売上高 6.6%増'),
    ]
    x0,w=520,820
    vmax=6.0
    # legend
    f.rect(80,145,140,185,fill='#3A6A80')
    f.text(155,165,'客数（取引件数）',28,T['ink'],'lm',bold=True)
    f.rect(480,145,540,185,fill='#6B3E2E')
    f.text(555,165,'客単価',28,T['ink'],'lm',bold=True)
    f.text(900,165,'売上高の増加率は右に独立表示（積み上げない）',28,T['ink'],'lm')
    ys=[220,390,600]
    for i,(name,tr,at,sl,slab) in enumerate(groups):
        y=ys[i]
        if i==2:
            f.line(80,560,1920,560,'#C9A888',3)
        panel(f,T,80,y,1920,y+150)
        f.text(100,y+75,name,28,T['ink'],'lm',bold=True)
        # 客数
        f.text(x0-16,y+40,'客数',28,T['ink'],'rm')
        f.rect(x0,y+16,x0+w*tr/vmax,y+64,fill='#3A6A80')
        f.text(x0+w*tr/vmax+12,y+40,f'{tr}%増',28,T['ink'],'lm',bold=True)
        f.text(x0-16,y+110,'客単価',28,T['ink'],'rm')
        f.rect(x0,y+86,x0+w*at/vmax,y+134,fill='#6B3E2E')
        f.text(x0+w*at/vmax+12,y+110,f'{at}%増',28,T['ink'],'lm',bold=True)
        f.rect(1500,y+30,1880,y+120,fill='#EEE4D6',outline=T['acc'],width=2,r=10)
        f.text(1690,y+75,slab,30,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=780)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # 会社見通し independent
    hatchbar(f,80,145,1920,250,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,110,160,'会社見通し（分岐の外）',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(110,215,'2027年度 北米既存店売上高 約4.0%増',32,T['ink'],'lm',bold=True)
    chip(f,80,275,'各枝は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    cases=[
        (80,'下振れケース','客数 0%（横ばい）','客単価 3.0%増','売上高 3.0%増'),
        (700,'見通しに近いケース','客数 2%増','客単価 2%増','売上高 4.04%増'),
        (1320,'上振れケース','客数 3.6%増','客単価 2%増','売上高 約5.7%増'),
    ]
    for x,name,a,b,c in cases:
        hatchbar(f,x,330,x+600,760,T['panel'],T['hatch'],edge=T['acc'],r=12)
        f.text(x+24,370,name,30,T['ink'],'lt',bold=True)
        f.text(x+24,430,a,28,T['ink'],'lt')
        f.text(x+24,475,b,28,T['ink'],'lt')
        f.text(x+24,560,c,36,T['ink'],'lt',bold=True)
        chip(f,x+24,680,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=800)
    return f
