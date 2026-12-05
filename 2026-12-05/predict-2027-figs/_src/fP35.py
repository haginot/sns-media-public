from sk import *
SL='P35-nvidia-roadmap'
T=dict(bg='#EEF3F2',panel='#F5F9F8',ttl='#16323A',ink='#16323A',acc='#1E6B68',dc='#1E6B68',co='#3A4A52',hatch='#C5D8D4',r=12,edge='#C5D0CE')
def deco(f):
    # heatsink fin slots + PCB silkscreen ticks (not rivet aluminum)
    for i,x in enumerate(range(8,40,5)):
        f.rect(x,80,x+2,1040,fill='#16323A' if i%2==0 else '#2A4A4A')
    for x in range(60,1960,40):
        f.line(x,1108,x+16,1108,T['ink'],3)
        if (x//40)%4==0:
            f.line(x+8,1100,x+8,1118,T['ink'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    # grouped bars: two groups Q2 Q3, each 全社 / DC, zero same scale
    x0,x1,z,top=200,1280,800,210
    vmax=1300
    s=(z-top)/vmax
    f.line(x0,z,x1,z,T['ink'],3)
    for t in (0,400,800,1200):
        y=z-t*s
        f.line(x0,y,x1,y,'#D5DEDC',1)
        f.text(x0-12,y,f'{t:,}',28,T['ink'],'rm')
    f.text(190,195,'億ドル',28,T['ink'],'rb',bold=True)
    groups=[
        ('第2四半期',962,890),
        ('第3四半期',1158,1076),
    ]
    # two clusters
    centers=[440,1000]
    bw=90
    gap=30
    cols=[T['co'],T['dc']]
    labs_q=['全社','データセンター']
    vals_q=[[962,890],[1158,1076]]
    vlabs=[['962億ドル','890億ドル'],['1,158億ドル','1,076億ドル']]
    for cx,name,vals,vl in zip(centers,[g[0] for g in groups],vals_q,vlabs):
        xs=[]
        for i,(v,c,lab) in enumerate(zip(vals,cols,vl)):
            xx=cx-gap/2-bw+i*(bw+gap)
            y=z-v*s
            f.rect(xx,y,xx+bw,z,fill=c)
            xs.append((xx,y,lab,i))
        # stagger close labels in Q3
        if name=='第3四半期':
            xx,y,lab,i=xs[0]
            f.text(xx+bw/2,y-10,lab,28,T['ink'],'mb',bold=True)
            xx,y,lab,i=xs[1]
            f.text(xx+bw+8,y+8,lab,28,T['ink'],'lm',bold=True)
        else:
            for xx,y,lab,i in xs:
                f.text(xx+bw/2,y-10,lab,28,T['ink'],'mb',bold=True)
        f.text(cx,z+16,name,28,T['ink'],'mt',bold=True)
    # legend
    f.rect(200,155,230,185,fill=T['co'])
    f.text(240,170,'全社売上',28,T['ink'],'lm',bold=True)
    f.rect(430,155,460,185,fill=T['dc'])
    f.text(470,170,'データセンター売上',28,T['ink'],'lm',bold=True)
    # increment panel
    f.rect(1340,200,1920,760,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1370,230,'前四半期からの増加',28,T['ink'],'lt',bold=True)
    f.text(1370,300,'全社',28,T['ink'],'lt')
    f.text(1370,340,'196億ドル',34,T['ink'],'lt',bold=True)
    f.text(1370,420,'データセンター',28,T['ink'],'lt')
    f.text(1370,460,'186億ドル',34,T['ink'],'lt',bold=True)
    f.text(1370,540,'増収額に占める割合',28,T['ink'],'lt')
    f.text(1370,580,'94.9％',34,T['ink'],'lt',bold=True)
    chip(f,1370,660,'筆者計算',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    y=260
    x0,x1=160,1200
    # three points
    xs=[280,680,1180]
    f.dash(xs[0],y,xs[1],y,T['acc'],5,14,10)
    f.line(xs[1],y,xs[1]+20,y,T['ink'],5)  # just a tick at pub
    # 予定 then 公表 then 予定
    f.dash(xs[0],y,xs[1]-30,y,T['acc'],5,14,10)
    f.circle(xs[0],y,16,fill=T['panel'],outline=T['acc'],width=4)
    f.circle(xs[1],y,16,fill=T['ink'])
    f.dash(xs[1]+30,y,xs[2],y,T['acc'],5,14,10)
    f.circle(xs[2],y,16,fill=T['panel'],outline=T['acc'],width=4)
    f.text(xs[0],y-36,'2026年下半期',28,T['ink'],'mb',bold=True)
    f.text(xs[0],y+36,'予定',28,T['acc'],'mt',bold=True)
    for j,l in enumerate(f.wrap('Vera Rubin搭載製品をパートナー経由で提供',28,400)):
        f.text(xs[0],y+76+j*34,l,28,T['ink'],'mt')
    f.text(xs[1],y-36,'2026年11月17日',28,T['ink'],'mb',bold=True)
    f.text(xs[1],y+36,'公表日',28,T['ink'],'mt',bold=True)
    for j,l in enumerate(f.wrap('Vera Rubin NVL72の出荷開始を公表',28,360)):
        f.text(xs[1],y+76+j*34,l,28,T['ink'],'mt')
    f.text(xs[2],y-36,'2027年下半期',28,T['ink'],'mb',bold=True)
    f.text(xs[2],y+36,'予定',28,T['acc'],'mt',bold=True)
    for j,l in enumerate(f.wrap('Rubin Ultra搭載システムの投入',28,340)):
        f.text(xs[2],y+76+j*34,l,28,T['ink'],'mt')
    # branches from last point
    hatchbar(f,1280,430,1920,640,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1310,450,'設備が間に合い利用が進むなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('大きな計算能力を必要とする顧客から利用が進みそうだ。',28,580)):
        f.text(1310,510+j*34,l,28,T['ink'],'lt')
    chip(f,1310,590,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1280,660,1920,870,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1310,680,'受け入れが遅れるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('本番で使える範囲は年内には限られ得る。',28,580)):
        f.text(1310,740+j*34,l,28,T['ink'],'lt')
    chip(f,1310,820,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.arrow(1200,280,1260,520,T['ink'],3,14)
    f.arrow(1200,280,1260,750,T['ink'],3,14)
    foot(f,T,D['notes'],y=900)
    return f
