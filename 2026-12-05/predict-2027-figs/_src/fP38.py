from sk import *
SL='P38-japan-power-dc'
T=dict(bg='#F0F2F0',panel='#F6F8F6',ttl='#1A2E30',ink='#1A2E30',dem='#2A5E6A',sup='#3A6A4A',hatch='#C8D4D0',r=12,edge='#C8D0C8')
def deco(f):
    # switchgear panel screw bosses + insulator shed rings
    for y in range(70,1060,80):
        f.circle(18,y,10,outline='#1A2E30',width=2)
        f.circle(18,y,3,fill='#1A2E30')
    for cx,cy in ((1960,80),(1960,1040)):
        for r in (28,18,8):
            f.circle(cx,cy,r,outline='#2A5E6A',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'OCCTOの想定　データセンターと半導体工場の合計',28,T['dem'],'#fff',padx=12,pady=5)
    # two independent zero-baseline charts
    def chart(x0,x1,title,unit,vals,vlabs,col):
        z,top=800,240
        vmax=max(vals)*1.25
        s=(z-top)/vmax
        f.text((x0+x1)/2,200,title,28,T['ink'],'mt',bold=True)
        f.line(x0,z,x1,z,T['ink'],3)
        f.line(x0,z,x0,top,T['ink'],3)
        f.text(x0-8,top-8,unit,28,T['ink'],'rb')
        n=len(vals); step=(x1-x0)/n; bw=step*0.45
        for i,(v,lab,yr) in enumerate(zip(vals,vlabs,('2026年度','2027年度'))):
            cx=x0+step*(i+.5)
            y=z-v*s
            hatchbar(f,cx-bw/2,y,cx+bw/2,z,col,T['hatch'],edge=T['ink'],ew=2,r=0)
            f.text(cx,y-10,lab,30,T['ink'],'mb',bold=True)
            f.text(cx,z+16,yr,28,T['ink'],'mt',bold=True)
    chart(120,920,'最大需要電力','万kW',[83,140],['83万kW','140万kW'],T['dem'])
    chart(1080,1880,'需要電力量','億kWh',[67,102],['67億kWh','102億kWh'],T['sup'])
    foot(f,T,D['notes'],y=890)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # left demand, right supply
    f.text(80,150,'新増設の需要（2027年度）',28,T['ink'],'lt',bold=True)
    f.rect(80,195,520,330,fill=T['panel'],outline=T['ink'],width=3,r=10)
    for j,l in enumerate(f.wrap('個別計上された新増設需要',28,400,bold=True)):
        f.text(300,230+j*34,l,28,T['ink'],'ma',bold=True)
    hatchbar(f,80,380,940,580,T['panel'],T['hatch'],edge=T['dem'],r=12)
    f.text(110,400,'受電・稼働が想定どおりなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('年度内の需要を押し上げる。',28,780)):
        f.text(110,455+j*34,l,28,T['ink'],'lt')
    chip(f,110,520,'筆者予想',28,T['dem'],'#fff',padx=10,pady=4)
    hatchbar(f,80,600,940,800,T['panel'],T['hatch'],edge=T['dem'],r=12)
    f.text(110,620,'受電・稼働が後ずれするなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('上積みの一部が後年度へ移る。',28,780)):
        f.text(110,675+j*34,l,28,T['ink'],'lt')
    chip(f,110,740,'筆者予想',28,T['dem'],'#fff',padx=10,pady=4)
    f.arrow(300,330,300,380,T['ink'],3,12)
    f.arrow(300,330,300,600,T['ink'],3,12)
    f.text(1020,150,'冬季の供給力',28,T['ink'],'lt',bold=True)
    f.rect(1020,195,1920,400,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(1050,220,'最新の計画で需給を再評価',28,T['ink'],'lt',bold=True)
    f.text(1050,270,'補完オークション募集プロセスの開始',28,T['ink'],'lt')
    f.text(1050,314,'遅くとも2027年度頭',30,T['ink'],'lt',bold=True)
    chip(f,1050,350,'OCCTOの目標',28,T['sup'],'#fff',padx=10,pady=4)
    hatchbar(f,1020,440,1920,800,T['panel'],T['hatch'],edge=T['sup'],r=12)
    f.text(1050,470,'供給力の確保が必要と評価されるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('調達が具体化する可能性がある。',28,820)):
        f.text(1050,540+j*36,l,28,T['ink'],'lt')
    chip(f,1050,700,'筆者予想',28,T['sup'],'#fff',padx=10,pady=4)
    f.arrow(1470,400,1470,440,T['ink'],3,12)
    foot(f,T,D['notes'],y=840)
    return f
