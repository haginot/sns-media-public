from sk import *
SL='P42-imf-weo'
T=dict(bg='#F0F2F4',panel='#F6F8F9',ttl='#1A2A40',ink='#1A2A40',y1='#2A5A7A',y2='#C46A2A',hatch='#C8D0D6',r=12,edge='#C8D0D4')
def deco(f):
    # atlas fold-out hinge holes + lat-long tick marks (no globe logo)
    for y in range(80,1060,80):
        f.circle(18,y,6,outline='#1A2A40',width=2)
        f.circle(1982,y,6,outline='#1A2A40',width=2)
    for x in range(60,1960,50):
        h=12 if (x//50)%5==0 else 6
        f.line(x,1110,x,1110+h,T['ink'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'IMF見通し　実質GDP前年比　全行で同じ尺度',28,T['y1'],'#fff',padx=12,pady=5)
    # year legend moved right, below title row
    rows=[
        ('世界',3.1,3.4,'3.1％','3.4％'),
        ('米国',2.3,2.3,'2.3％','2.3％'),
        ('日本',0.7,0.7,'0.7％','0.7％'),
        ('中国',4.5,4.0,'4.5％','4.0％'),
        ('ユーロ圏',1.1,1.2,'1.1％','1.2％'),
    ]
    x0,x1=520,1680
    vmax=5.2
    ys=[215,345,475,605,735]
    h=36
    f.rect(1180,155,1210,185,fill=T['y1']); f.text(1220,170,'2026年',28,T['ink'],'lm',bold=True)
    f.rect(1400,155,1430,185,fill=T['y2']); f.text(1440,170,'2027年',28,T['ink'],'lm',bold=True)
    f.line(x0,205,x0,830,T['ink'],3)
    f.line(x0,830,x1,830,T['ink'],3)
    for t in (0,1,2,3,4,5):
        x=x0+(x1-x0)*t/vmax
        f.line(x,830,x,842,T['ink'],2)
        f.text(x,856,f'{t}',28,T['ink'],'mt')
    f.text(1100,890,'％',28,T['ink'],'mt',bold=True)
    for y,(name,a,b,la,lb) in zip(ys,rows):
        f.text(x0-16,y+h,name,28,T['ink'],'rm',bold=True)
        xa=x0+(x1-x0)*a/vmax
        xb=x0+(x1-x0)*b/vmax
        hatchbar(f,x0,y,xa,y+h,T['y1'],T['hatch'],edge=T['ink'],ew=2)
        hatchbar(f,x0,y+h+8,xb,y+h+8+h,T['y2'],T['hatch'],edge=T['ink'],ew=2)
        f.text(xa+12,y+h/2,la,28,T['ink'],'lm',bold=True)
        f.text(xb+12,y+h+8+h/2,lb,28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=940)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # energy
    f.text(80,145,'エネルギー',28,T['ink'],'lt',bold=True)
    f.rect(80,185,700,360,fill=T['panel'],outline=T['y1'],width=3,r=10)
    f.text(110,205,'IMFの原油価格前提',28,T['ink'],'lt',bold=True)
    f.text(110,255,'2026年　95.74ドル／バレル',28,T['ink'],'lt')
    f.text(110,300,'2027年　87.39ドル／バレル',28,T['ink'],'lt')
    hatchbar(f,740,185,1920,355,T['panel'],T['hatch'],edge=T['y1'],r=10)
    f.text(770,205,'調達費が落ち着き販売数量も維持されるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('国内店舗の粗利が改善する余地がある。',28,1100)):
        f.text(770,255+j*32,l,28,T['ink'],'lt')
    chip(f,770,305,'筆者予想',28,T['y1'],'#fff',padx=8,pady=3)
    hatchbar(f,740,375,1920,545,T['panel'],T['hatch'],edge=T['y1'],r=10)
    f.text(770,395,'供給正常化が遅れコストが上がるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('欧州向け事業の採算が下振れしやすい。',28,1100)):
        f.text(770,445+j*32,l,28,T['ink'],'lt')
    chip(f,770,495,'筆者予想',28,T['y1'],'#fff',padx=8,pady=3)
    f.arrow(700,270,730,270,T['ink'],3,12)
    f.arrow(700,270,730,450,T['ink'],3,12)
    # tech independent
    f.text(80,575,'技術投資（独立した経路）',28,T['ink'],'lt',bold=True)
    hatchbar(f,80,615,1920,800,T['panel'],T['hatch'],edge=T['y2'],r=10)
    f.text(110,640,'投資計画が発注に移り調達が間に合うなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('米国向け事業では、案件にひもづく採用や外注が先に動きやすい。',28,1700)):
        f.text(110,690+j*32,l,28,T['ink'],'lt')
    chip(f,110,745,'筆者予想',28,T['y2'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=840)
    return f
