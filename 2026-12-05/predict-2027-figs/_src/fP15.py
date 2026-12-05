from sk import *
SL='P15-taxfree-refund'
T=dict(bg='#F5F0E8',panel='#FBF8F2',ttl='#1A3040',ink='#1A3040',acc='#2C6B6A',hatch='#C9D8D4',r=12,edge='#D8D0C4')
def deco(f):
    # passport stamp boxes (not waybill / service tickets)
    f.rect(0,0,2000,16,fill='#1A3040')
    for x in range(40,1960,90):
        f.rect(x,20,x+50,50,outline='#2C6B6A',width=2)
        f.line(x+8,28,x+42,28,'#2C6B6A',2)
    for cx,cy in ((40,1080),(1960,1080)):
        f.rect(cx-22,cy-16,cx+22,cy+16,outline='#1A3040',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'新方式の適用開始日 2026年11月1日',28,T['acc'],'#fff',padx=12,pady=5)
    # three stages
    stages=[
        (80,'店頭（旅行者と店）','対象者の確認 → 税込での支払い → 購入記録の送信 → 返金方法の案内'),
        (700,'出国時（旅行者から税関へ）','持ち出しの確認。確認期限は購入日の翌日から90日'),
        (1320,'確認後','店が確認情報を取得・保存。店または委託先から旅行者に消費税相当額が返る'),
    ]
    for x,h,body in stages:
        f.rect(x,220,x+600,500,fill=T['panel'],outline=T['ink'],width=3,r=12)
        f.text(x+24,255,h,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(body,28,550)):
            f.text(x+24,310+j*36,l,28,T['ink'],'lt')
    # money vs info flows
    f.text(80,510,'支払い（税込）は店へ。返金（消費税相当額）は旅行者へ。向きは逆。',28,T['ink'],'lt')
    f.line(80,580,200,580,T['acc'],4)
    f.text(215,580,'金銭の流れ（実線）',28,T['ink'],'lm')
    f.dash(620,580,780,580,T['acc'],4,14,10)
    f.text(795,580,'購入記録・確認情報（破線）',28,T['ink'],'lm')
    # official procedure branch (not a forecast)
    f.rect(80,620,1920,800,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,660,'分岐：確認できない商品が同じ購入記録に含まれるとき',30,T['ink'],'lt',bold=True)
    f.text(110,720,'その記録全体が免税不成立となる（当局資料に基づく手続）',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=840)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(600,145,1400,260,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1000,175,'条件：訪日客数が維持される',28,T['ink'],'mm',bold=True)
    f.text(1000,220,'（人数そのものの増減は置かない）',28,T['ink'],'mm')
    f.line(1000,260,1000,300,T['ink'],3)
    f.line(400,300,1600,300,T['ink'],3)
    f.line(400,300,400,340,T['ink'],3)
    f.line(1600,300,1600,340,T['ink'],3)
    chip(f,80,300,'各分岐は筆者予想（増減率や確率は置かない）',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,360,960,700,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,400,'購入率が下がる場合',30,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('免税売上が客数ほど伸びにくい。',28,800)):
        f.text(110,460+j*36,l,28,T['ink'],'lt')
    chip(f,110,620,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,360,1920,700,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,400,'手続への慣れなどを背景に購入が回復する場合',30,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('購入件数や単価の回復に応じて売上が持ち直し得る。',28,820)):
        f.text(1070,460+j*36,l,28,T['ink'],'lt')
    chip(f,1070,620,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.rect(80,730,1920,880,fill=T['panel'],outline=T['ink'],width=2,r=10)
    f.text(110,765,'根拠：個社の実績（高島屋、2026年11月、前年同月比）',28,T['ink'],'lt',bold=True)
    f.text(110,815,'免税売上高 29.1％減　　インバウンド件数 22.7％減　　インバウンド単価 8.4％減',28,T['ink'],'lt')
    f.text(110,855,'購入件数と単価の両方が下がった個社の事例。予想の分岐には使っていない。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=920)
    return f
