from sk import *
SL='P44-inbound-2027'
T=dict(bg='#F0F4F3',panel='#F6F9F8',ttl='#16302E',ink='#16302E',acc='#2A6B62',hatch='#C8D8D4',r=12,edge='#C5D0CE')
def deco(f):
    # boarding-pass perforation + luggage-tag eyelets (not passport stamps / visa staples)
    for x in range(40,1960,18):
        f.circle(x,18,3,fill='#16302E')
    for cx,cy in ((40,1085),(1960,1085),(40,80),(1960,80)):
        f.circle(cx,cy,10,outline='#2A6B62',width=3)
        f.circle(cx,cy,4,fill='#16302E')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'2026年7〜9月期（1次速報）　主な費目',28,T['ink'],'lt',bold=True)
    rows=[('宿泊費',35.2,'35.2％'),('買物代',27.7,'27.7％'),('飲食費',22.9,'22.9％')]
    x0,x1=480,1600
    vmax=40
    ys=[260,430,600]
    h=80
    f.line(x0,240,x0,720,T['ink'],3)
    f.line(x0,720,x1,720,T['ink'],3)
    for t in (0,10,20,30,40):
        x=x0+(x1-x0)*t/vmax
        f.line(x,720,x,732,T['ink'],2)
        f.text(x,746,f'{t}',28,T['ink'],'mt')
    f.text(1040,790,'構成比（％）',28,T['ink'],'mt',bold=True)
    for y,(name,v,lab) in zip(ys,rows):
        f.text(x0-20,y+h/2,name,30,T['ink'],'rm',bold=True)
        x=x0+(x1-x0)*v/vmax
        f.rect(x0,y,x,y+h,fill=T['acc'])
        f.text(x+16,y+h/2,lab,32,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=850)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,700,520,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'2026年通年の仮値',28,T['ink'],'lt',bold=True)
    f.text(110,230,'41,778,450人',36,T['ink'],'lt',bold=True)
    chip(f,110,290,'筆者計算',28,T['acc'],'#fff',padx=10,pady=4)
    for j,l in enumerate(f.wrap('11・12月が前年同月と同人数と仮定（1〜10月34,643,000人＋11月3,517,659人＋12月3,617,791人）',28,560)):
        f.text(110,360+j*34,l,28,T['ink'],'lt')
    hatchbar(f,820,150,1920,420,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(850,175,'2027年　横ばいの場合',28,T['ink'],'lt',bold=True)
    f.text(850,235,'約4,178万人',36,T['ink'],'lt',bold=True)
    chip(f,850,300,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,820,450,1600,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(850,475,'2027年　2030年目標に沿う場合',28,T['ink'],'lt',bold=True)
    f.text(850,535,'約4,574万人',36,T['ink'],'lt',bold=True)
    f.text(850,600,'必要な年率 約9.5％',28,T['ink'],'lt',bold=True)
    chip(f,850,650,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    chip(f,1040,650,'年率は筆者計算',28,T['ink'],T['panel'],padx=10,pady=4,outline=T['ink'],width=2)
    # 2030 goal to the right
    f.rect(1640,450,1920,800,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1660,480,'2030年',28,T['ink'],'lt',bold=True)
    f.text(1660,530,'6,000万人',32,T['ink'],'lt',bold=True)
    chip(f,1660,700,'政府目標',28,T['ink'],T['panel'],padx=10,pady=4,outline=T['ink'],width=2)
    f.arrow(700,300,800,270,T['ink'],3,14)
    f.arrow(700,300,800,600,T['ink'],3,14)
    f.arrow(1600,625,1630,625,T['ink'],3,12)
    foot(f,T,D['notes'],y=840)
    return f
