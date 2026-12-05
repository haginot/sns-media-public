from sk import *
SL='P21-zensho-matsuya'
T=dict(bg='#F5F1E8',panel='#FBF8F2',ttl='#1A3040',ink='#1A3040',acc='#2A6B5C',hatch='#D4DDD4',r=12,edge='#D8D0C4')
def deco(f):
    # rice-bowl steam curls drawn as short arcs via circles + tray-rail (not gyudon stamp)
    f.rect(0,1088,2000,1125,fill='#E8E0D4')
    f.rect(0,1088,2000,1096,fill='#1A3040')
    for x in range(40,1960,80):
        f.circle(x,40,10,outline='#2A6B5C',width=2)
        f.circle(x+8,28,7,outline='#2A6B5C',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'出店は右、退店・撤退は左。店舗総数は棒と軸を共有せず、各時点の注記。',28,T['ink'],'lt')
    # two company panels
    def company(x,title,rows):
        panel(f,T,x,190,x+920,820,head=title)
        mid=x+460
        f.line(mid,260,mid,760,T['ink'],3)
        f.text(mid-20,270,'退店',28,T['ink'],'rm')
        f.text(mid+20,270,'出店',28,T['ink'],'lm')
        # scale: max open 112, so 400px ~ 120 stores
        s=3.2
        yy=330
        for period,op,cl,endlab in rows:
            f.text(x+36,yy-16,period,28,T['ink'],'lt',bold=True)
            verb='退店' if 'すき家' in title else '撤退'
            f.rect(mid-cl*s,yy+16,mid,yy+70,fill='#8A4A3A')
            f.text(mid-12,yy+88,f'{verb} {cl}店',28,T['ink'],'rt',bold=True)
            f.rect(mid,yy+16,mid+op*s,yy+70,fill='#2A6B5C')
            f.text(mid+12,yy+88,f'出店 {op}店',28,T['ink'],'lt',bold=True)
            f.text(x+36,yy+130,endlab,28,T['ink'],'lt')
            yy+=240
    company(60,'グローバルすき家',[
        ('2026年3月期（通期）',112,83,'期末 2,650店'),
        ('2027年3月期中間期',51,40,'中間期末 2,661店'),
    ])
    company(1020,'松屋フーズHD・牛めし業態',[
        ('2026年3月期（通期）',88,11,'期末 1,185店'),
        ('2027年3月期中間期',28,5,'中間期末 1,208店'),
    ])
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # facts
    f.rect(80,145,960,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,170,'国内すき家・11月（既存店前年同月比）',28,T['ink'],'lt',bold=True)
    f.text(110,220,'売上高 106.5％　客数 101.2％　客単価 105.3％',28,T['ink'],'lt')
    f.text(110,260,'（国内月次）',28,T['ink'],'lt')
    f.rect(1040,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1070,170,'松屋・11月速報（既存店前年同月比）',28,T['ink'],'lt',bold=True)
    f.text(1070,220,'売上高 99.0％　客数 98.2％　客単価 100.9％',28,T['ink'],'lt')
    f.text(1070,260,'中間期連結販管費率 61.3％（松屋フーズHD）',28,T['ink'],'lt')
    chip(f,80,320,'条件分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,375,960,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,410,'すき家',30,T['ink'],'lt',bold=True)
    f.text(110,455,'客数が前年並みで、客単価が前年を超える場合',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('既存店売上は客単価に支えられやすい。全店の伸びは出退店の純増も合わせて見る。',28,800)):
        f.text(110,510+j*36,l,28,T['ink'],'lt')
    chip(f,110,720,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,375,1920,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,410,'松屋フーズHD',30,T['ink'],'lt',bold=True)
    f.text(1070,455,'客数が前年割れで、新店売上が伸びる場合',28,T['ink'],'lt',bold=True)
    f.text(1070,495,'全店売上と既存店売上は分かれやすい。',28,T['ink'],'lt')
    f.text(1070,555,'客数が前年を超え、販管費率も低下する場合',28,T['ink'],'lt',bold=True)
    f.text(1070,595,'売上と利益の両方に波及しやすい。',28,T['ink'],'lt')
    chip(f,1070,720,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
