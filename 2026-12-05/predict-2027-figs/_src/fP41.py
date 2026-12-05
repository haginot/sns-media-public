from sk import *
SL='P41-boj-outlook'
T=dict(bg='#EEF1F3',panel='#F6F8F9',ttl='#1A2A40',ink='#1A2A40',gdp='#1A2A40',cpi='#B45A20',hatch='#D4D0C8',r=12,edge='#C8D0D4')
def deco(f):
    # policy-board nameplate screws + briefing-folder spine ribs (not gazette / calendar punches / yen reeds)
    for y in range(70,1060,90):
        f.circle(16,y,7,outline='#1A2A40',width=2)
        f.circle(16,y,2,fill='#1A2A40')
    for x in (1968,1980,1992):
        f.line(x,80,x,1040,'#C8D0D4',2)
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'日銀の政策委員見通し（中央値）　対前年度比',28,T['cpi'],'#fff',padx=12,pady=5)
    years=['2026年度','2027年度','2028年度']
    gdp=[0.7,0.7,0.8]
    cpi=[2.5,2.6,2.0]
    gl=['＋0.7％','＋0.7％','＋0.8％']
    cl=['＋2.5％','＋2.6％','＋2.0％']
    x0,x1,z,top=220,1500,800,220
    vmax=3.2
    s=(z-top)/vmax
    f.line(x0,z,x1,z,T['ink'],3)
    f.line(x0,z,x0,top,T['ink'],3)
    for t in (0,1,2,3):
        y=z-t*s
        f.line(x0,y,x1,y,'#D5DCE0',1)
        f.text(x0-12,y,f'{t}',28,T['ink'],'rm')
    f.text(x0-12,top-8,'％',28,T['ink'],'rb',bold=True)
    xs=[x0+220,x0+640,x0+1060]
    # dashed outlook lines
    def Y(v): return z-v*s
    for i in range(2):
        f.dash(xs[i],Y(gdp[i]),xs[i+1],Y(gdp[i+1]),T['gdp'],4,12,8)
        f.dash(xs[i],Y(cpi[i]),xs[i+1],Y(cpi[i+1]),T['cpi'],4,12,8)
    for i,x in enumerate(xs):
        f.circle(x,Y(gdp[i]),11,fill=T['panel'],outline=T['gdp'],width=4)
        f.circle(x,Y(cpi[i]),11,fill=T['panel'],outline=T['cpi'],width=4)
        # stagger labels: GDP left/above, CPI right
        f.text(x-16,Y(gdp[i])-16,gl[i],28,T['gdp'],'rb',bold=True)
        f.text(x+16,Y(cpi[i])-16,cl[i],28,T['cpi'],'lb',bold=True)
        f.text(x,z+16,years[i],28,T['ink'],'mt',bold=True)
    f.text(xs[-1]+40,Y(gdp[-1]),'実質GDP',28,T['gdp'],'lm',bold=True)
    f.text(xs[-1]+40,Y(cpi[-1]),'コアCPI',28,T['cpi'],'lm',bold=True)
    foot(f,T,D['notes'],y=880)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,1920,280,fill=T['panel'],outline=T['cpi'],width=3,r=12)
    f.text(110,170,'日銀の政策委員見通し（中央値）',28,T['ink'],'lt',bold=True)
    f.text(110,220,'2027年度　コアCPI ＋2.6％（対前年度比）',32,T['cpi'],'lt',bold=True)
    chip(f,80,300,'下段の分岐は筆者予想。コアCPIの数値は分岐条件や店頭の価格改定率には使っていない',28,T['cpi'],'#fff',padx=12,pady=5)
    items=[
        (80,'採算が悪化するなら','対象品を見直す'),
        (545,'単価上昇が止まり採算を維持できるなら','追加改定を見送る'),
        (1010,'購買力が改善し数量を維持できるなら','上位品を試す'),
        (1475,'費用増と数量減が重なるなら','定番の売価を抑え、発注を調整する'),
    ]
    for x,cond,out in items:
        hatchbar(f,x,370,x+430,820,T['panel'],T['hatch'],edge=T['cpi'],r=12)
        for j,l in enumerate(f.wrap(cond,28,398)):
            f.text(x+16,395+j*32,l,28,T['ink'],'lt')
        f.arrow(x+215,520,x+215,555,T['ink'],3,12)
        for j,l in enumerate(f.wrap(out,28,398,bold=True)):
            f.text(x+16,570+j*34,l,28,T['ink'],'lt',bold=True)
        chip(f,x+16,740,'筆者予想',28,T['cpi'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=860)
    return f
