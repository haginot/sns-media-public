from sk import *
SL='P16-walmart-fy27'
T=dict(bg='#F0F2F0',panel='#F7F8F7',ttl='#1B3340',ink='#1B3340',acc='#3D5C4A',hatch='#C5D2C8',r=12,edge='#C8D0C8')
def deco(f):
    # supercenter parking-stall T marks (not Walmart shelf / shop-floor dashes)
    f.rect(0,1088,2000,1125,fill='#E2E6E2')
    for x in range(80,1960,90):
        f.line(x,1096,x,1125,'#1B3340',3)
        f.line(x-22,1096,x+22,1096,'#1B3340',3)
    f.rect(0,0,2000,14,fill='#1B3340')
def fig1(D):
    f=new(SL,D,T,deco)
    qs=['2027年度第1四半期','2027年度第2四半期','2027年度第3四半期']
    comps=[4.1,2.6,2.9]
    bps=[530,510,530]
    x0,x1=300,1800
    step=(x1-x0)/3
    # top comps
    f.text(80,155,'既存店売上（燃料を除く、前年同期比）',28,T['ink'],'lt',bold=True)
    z1=420
    f.line(x0,z1,x1,z1,T['ink'],3)
    vmax=5.0
    s1=(z1-200)/vmax
    for i,(q,v) in enumerate(zip(qs,comps)):
        cx=x0+step*(i+.5)
        f.rect(cx-70,z1-v*s1,cx+70,z1,fill='#3D5C4A')
        f.text(cx,z1-v*s1-10,f'{v}％増',32,T['ink'],'mb',bold=True)
        f.text(cx,z1+16,q,28,T['ink'],'mt',bold=True)
    # bottom bps
    f.text(80,520,'既存店売上の伸び率へのeコマース寄与（ベーシスポイント）',28,T['ink'],'lt',bold=True)
    z2=800
    f.line(x0,z2,x1,z2,T['ink'],3)
    s2=(z2-560)/600.0
    for i,(q,v) in enumerate(zip(qs,bps)):
        cx=x0+step*(i+.5)
        f.rect(cx-70,z2-v*s2,cx+70,z2,fill='#1B3340')
        f.text(cx,z2-v*s2-10,f'{v}bp',32,'#fff' if False else T['ink'],'mb',bold=True)
    foot(f,T,D['notes'],y=880)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    hatchbar(f,80,145,900,280,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,110,160,'発表予定',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(110,225,'2027年2月18日 第4四半期決算（米中部時間）',28,T['ink'],'lt',bold=True)
    f.rect(940,145,1920,280,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(970,175,'直近実績（2027年度第3四半期）',28,T['ink'],'lt',bold=True)
    f.text(970,230,'既存店売上2.9％増　取引件数1.5％増　平均客単価1.4％増',28,T['ink'],'lt')
    f.text(970,260,'eコマース売上23％増　店舗起点の配送40％超増　営業利益9.0％増',28,T['ink'],'lt')
    chip(f,80,305,'条件から導く見方は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    branches=[
        (80,'取引件数','第3四半期 1.5％増','件数の伸びが続くか','続くなら客数ベースの見方を維持。鈍化なら見直す'),
        (700,'店舗起点の配送','第3四半期 40％超増','eコマースの伸びに受取・配送が引き続き寄与するか','寄与が続くなら店舗起点の見方を維持'),
        (1320,'営業利益','第3四半期 9.0％増','費用増を吸収して増益が続くか','続くなら増益の見方を維持。吸収できないなら見直す'),
    ]
    for x,name,fact,cond,view in branches:
        hatchbar(f,x,360,x+600,860,T['panel'],T['hatch'],edge=T['acc'],r=12)
        f.text(x+20,395,name,30,T['ink'],'lt',bold=True)
        f.text(x+20,445,fact,28,T['ink'],'lt')
        f.text(x+20,500,'次回確認する条件',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(cond,28,560)):
            f.text(x+20,540+j*36,l,28,T['ink'],'lt')
        f.text(x+20,650,'見方',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(view,28,560)):
            f.text(x+20,690+j*36,l,28,T['ink'],'lt')
        chip(f,x+20,790,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=900)
    return f
