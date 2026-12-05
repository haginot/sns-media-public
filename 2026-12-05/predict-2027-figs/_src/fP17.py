from sk import *
SL='P17-target-2027'
T=dict(bg='#EEF1F0',panel='#F7F9F8',ttl='#1A3340',ink='#1A3340',acc='#2A7A6E',hatch='#C5D8D2',r=12,edge='#C8D2CE')
def deco(f):
    # fitting-room hook rail (not Target bullseye)
    f.rect(0,0,2000,14,fill='#1A3340')
    for x in range(50,1960,80):
        f.line(x,14,x,36,T['ink'],3)
        f.circle(x,42,5,outline=T['acc'],width=2)
    for x in range(40,1960,70):
        f.line(x,1110,x+24,1125,T['acc'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    x0,x1=420,1500
    def X(v): return x0+(x1-x0)*v/100.0
    f.text(80,150,'同じ尺度（第3四半期の商品売上＝100％）。2本の棒は別の軸で、内訳としては結んでいない。',28,T['ink'],'lt')
    # bar 1 origin
    f.text(100,250,'注文の起点',30,T['ink'],'lt',bold=True)
    f.rect(x0,300,X(19.8),370,fill='#2A7A6E')
    f.rect(X(19.8),300,X(100),370,fill='#D5DDD8')
    f.text(X(19.8)+12,335,'デジタル起点 19.8％',28,T['ink'],'lm',bold=True)
    f.text(x0,390,'例：店頭購入の注文 ／ アプリやウェブからの注文',28,T['ink'],'lt')
    # bar 2 fulfillment
    f.text(100,480,'受け渡しの担当',30,T['ink'],'lt',bold=True)
    f.rect(x0,530,X(97.4),600,fill='#1A3340')
    f.rect(X(97.4),530,X(100),600,fill='#D5DDD8')
    f.text(X(97.4)-12,565,'店舗が受け渡し 97.4％',28,'#fff','rm',bold=True)
    f.text(x0,620,'例：店頭購入、店舗からの発送、店舗での受け取り',28,T['ink'],'lt')
    f.line(x0,680,x1,680,T['ink'],3)
    for t,lab in ((0,'0％'),(50,'50％'),(100,'100％')):
        f.line(X(t),680,X(t),692,T['ink'],2)
        f.text(X(t),708,lab,28,T['ink'],'mt')
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,60,145,760,760,head='会社開示')
    f.rect(100,230,720,430,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(120,260,'第1四半期のAI経由アクセス',28,T['ink'],'lt')
    f.text(120,320,'前年同期比 2,000％増',36,T['ink'],'lt',bold=True)
    f.text(120,380,'（Targetの説明。注文件数・売上の伸びではない）',28,T['ink'],'lt')
    hatchbar(f,100,470,720,700,T['panel'],T['hatch'],edge=T['acc'],r=10)
    chip(f,120,490,'会社見通し',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(120,555,'2027年の設備投資全体',28,T['ink'],'lt')
    f.text(120,610,'50億〜60億ドル',36,T['ink'],'lt',bold=True)
    f.text(120,665,'（AI限定の金額ではない）',28,T['ink'],'lt')
    chip(f,800,145,'条件から先は筆者予想（確率は置かない）',28,T['acc'],'#fff',padx=12,pady=5)
    cards=[
        (800,210,'欠品が少なく購入手続きが使いやすい','日常のまとめ買い'),
        (1360,210,'新店が未対応の商圏をカバー','店舗受け取りの範囲拡大'),
        (800,500,'似た条件の客でも購入割合の差が続く','自社での商品提案を拡大'),
        (1360,500,'取扱量が小さく既存の経路からの移行が中心','全社売上への上乗せは限定的'),
    ]
    for x,y,cond,out in cards:
        hatchbar(f,x,y,x+540,y+260,T['panel'],T['hatch'],edge=T['acc'],r=12)
        f.text(x+20,y+24,'条件',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(cond,28,500)):
            f.text(x+20,y+60+j*34,l,28,T['ink'],'lt')
        f.text(x+20,y+150,'起こり得る変化',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(out,28,500)):
            f.text(x+20,y+186+j*34,l,28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=800)
    return f
