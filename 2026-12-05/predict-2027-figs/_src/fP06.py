from sk import *
SL='P06-tsuruha-singapore'
T=dict(bg='#F0F3F4',panel='#F9FBFC',ttl='#1A2430',ink='#1A2430',acc='#2A5A6A',hatch='#A8B8C0',r=12,edge='#C8D2D6')
def deco(f):
    # pharmacy blister-pack foil pockets (new world; not waybill)
    f.rect(0,0,2000,26,fill='#DEE4E8')
    for x in range(30,1970,36):
        f.rect(x,4,x+28,22,fill='#F0F3F4',outline='#2A5A6A',width=1,r=3)
    f.rect(0,1102,2000,1125,fill='#DEE4E8')
    for x in range(30,1970,36):
        f.rect(x,1106,x+28,1121,fill='#F0F3F4',outline='#2A5A6A',width=1,r=3)
def fig1(D):
    f=new(SL,D,T,deco)
    years=['2024年2月期','2025年2月期','2026年2月期']
    sales=[3119,3370,3116]; loss=[391,392,528]
    # sales
    f.text(70,150,'売上高（百万円）',32,T['ink'],'lt',bold=True)
    x0,x1,z,top=200,1900,430,200
    vbars(f,T,x0,x1,z,top,sales,years,[T['acc']]*3,3500,vlabs=['3,119','3,370','3,116'])
    f.text(70,500,'営業損失（百万円、損失の大きさを正の値で表示）',32,T['ink'],'lt',bold=True)
    z2,top2=820,560
    vbars(f,T,x0,x1,z2,top2,loss,years,['#8A3A3A']*3,600,vlabs=['391','392','528'])
    foot(f,T,D['notes'],y=880)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,170,800,360,fill=T['acc'],r=12)
    f.text(440,240,'株式譲渡実行予定日',28,'#F0F3F4','mm')
    f.text(440,290,'2027年2月26日',36,'#fff','mm',bold=True)
    # two branches
    f.dash(800,240,980,240,T['acc'],3,10,8)
    hatchbar(f,980,160,1920,360,T['panel'],T['hatch'],edge=T['acc'])
    chip(f,1000,175,'筆者予想',28,'#7A4A28','#fff',padx=10,pady=4)
    f.text(1000,230,'予定どおり実行',32,T['ink'],'lt',bold=True)
    f.para(1000,280,'従来の集計基準なら対象法人の店舗を除外。赤字が続いていれば、連結除外後の対象法人の営業赤字は連結損益の集計外',28,880,T['ink'],lh=1.25)
    f.dash(800,320,980,470,T['acc'],3,10,8)
    hatchbar(f,980,400,1920,620,T['panel'],T['hatch'],edge='#6A3030')
    chip(f,1000,415,'筆者予想',28,'#7A4A28','#fff',padx=10,pady=4)
    f.text(1000,470,'実行が延期され、支配が続く',32,T['ink'],'lt',bold=True)
    f.text(1000,530,'支配が続く間は従来の連結範囲',28,T['ink'],'lt')
    # fact outside
    f.rect(80,500,800,700,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(100,545,'分岐の外：過去の実績',28,T['ink'],'lt',bold=True)
    f.text(100,610,'2026年2月期の対象会社の営業損失',28,T['ink'],'lt')
    f.text(100,655,'528百万円',36,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=760)
    return f
