from sk import *
SL='S40-tsuruha-singapore'
T=dict(bg='#E6EAE8',panel='#F7FAF8',ink='#1C2A26',ttl='#1C2A26',acc='#2F4A42',edge='#C8D2CE',ew=2)
GR='#2F4A42'; TN='#6A8A7A'; DN='#8A3A3A'; NV='#3A4A5A'
def deco(f):
    # waybill perforation along the top and bottom edges
    for y in (16,1108):
        for x in range(40,1960,22):
            f.circle(x,y,3,outline='#6A7A74',width=2)
    # open stamp box (not marked 完了)
    f.dashrect(1868,1040,1984,1108,GR,2,8,6)
    f.text(1926,1074,'予定',28,GR,'mm',bold=True)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,165,D['badge'],28,GR,fg=T['panel'],anchor='m')
    # two store-count waterfalls side by side? or a table plus bars
    # before/after grouped bars
    f.text(80,220,D['total'],28,T['ink'],'lm')
    heads=['']+D['heads']
    # table-like layout
    labs=['2026年3月','出店','閉店','2026年8月']
    # two rows of before/after with open/close
    y0=280
    # header
    xs=[700,1000,1280,1600]
    for x,h in zip(xs,D['heads']):
        f.text(x,y0,h,28,T['ink'],'mm',bold=True)
    for i,row in enumerate(D['rows']):
        name,a,opn,cls,b=row
        y=y0+90+i*160
        f.text(80,y+30,name,32,T['ink'],'lm',bold=True)
        # 3月 bar and 8月 bar
        f.rect(620,y,780,y+70,fill=GR if i==0 else TN)
        f.text(700,y+35,f'{a}店',32,T['panel'],'mm',bold=True)
        f.text(1000,y+35,f'＋{opn}' if opn else '0',32,T['ink'],'mm',bold=True)
        f.text(1280,y+35,f'−{cls}' if cls else '0',32,T['ink'] if not cls else DN,'mm',bold=True)
        f.rect(1520,y,1680,y+70,fill=GR if i==0 else TN)
        f.text(1600,y+35,f'{b}店',32,T['panel'],'mm',bold=True)
    # timeline of the transfer (open last)
    items=[('2026年11月20日','取締役会決議'),('2026年11月30日','契約締結日'),('2027年2月26日','実行予定（未完了）')]
    timeline(f,T,200,1800,720,items,lw=300,color=GR,open_last=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,165,'譲渡へ（実行予定日 2027年2月26日、未完了）',28,GR,fg=T['panel'],anchor='m')
    f.rect(80,210,106,234,fill=GR); f.text(116,222,'売上高',28,T['ink'],'lm')
    f.rect(280,210,306,234,fill=DN); f.text(316,222,'営業損益',28,T['ink'],'lm')
    lo,hi=-700,3800
    z,top=760,260
    Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
    f.line(120,Y(0),1500,Y(0),T['ink'],3)
    for t in (0,1000,2000,3000):
        if t: f.dash(120,Y(t),1500,Y(t),'#D8E0DC',2,8,6)
        f.text(110,Y(t),f'{t:,}',28,T['ink'],'rm')
    f.text(110,Y(-500),'−500',28,T['ink'],'rm')
    n=3; step=1380/n; bw=70
    for i,yr in enumerate(D['yrs']):
        cx=120+step*(i+.5)
        s,p=D['sales'][i],D['op'][i]
        f.rect(cx-80,Y(s),cx-10,Y(0),fill=GR)
        f.text(cx-45,Y(s)-8,f'{s:,}',28,T['ink'],'mb',bold=True)
        f.rect(cx+10,Y(0),cx+80,Y(p),fill=DN)
        f.text(cx+45,Y(p)+8,f'△{abs(p)}',28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(yr,28,200)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    # reference: net income and equity — disclosed, not newly computed
    f.text(1560,250,'参考（百万円）',30,T['ink'],'lm',bold=True)
    f.text(1560,300,'純利益',28,T['ink'],'lm',bold=True)
    for i,yr in enumerate(D['yrs']):
        f.text(1560,340+i*32,f"{yr}　△{abs(D['ni'][i]):,}",28,T['ink'],'lm')
    f.text(1560,460,'純資産',28,T['ink'],'lm',bold=True)
    for i,yr in enumerate(D['yrs']):
        f.text(1560,500+i*32,f"{yr}　{D['eq'][i]:,}",28,T['ink'],'lm')
    for j,l in enumerate(['譲渡価額は2,500,000','シンガポールドル。','取引は未完了','（実行予定日','2027年2月26日）。']):
        f.text(1560,640+j*34,l,28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
