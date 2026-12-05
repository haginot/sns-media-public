from sk import *
SL='P47-food-tax-1pct'
T=dict(bg='#F6F1E8',panel='#F9F6EE',ttl='#1A2A28',ink='#1A2A28',acc='#C45A1A',inshop='#1A2A28',take='#C45A1A',hatch='#D8D0C4',r=12,edge='#D0CBBE')
def deco(f):
    # tax-inclusive price-card corners + register-key wells (not price-tag clips / wage posters)
    for cx,cy in ((40,40),(1960,40),(40,1085),(1960,1085)):
        f.rect(cx-26,cy-18,cx+26,cy+18,outline='#1A2A28',width=2,r=3)
        f.line(cx-16,cy,cx+16,cy,T['acc'],2)
    for i,x in enumerate(range(80,1920,48)):
        f.rect(x,1104,x+32,1122,outline='#1A2A28',width=2,r=3)
def tag(f,x,y,w,h,head,price,rate,col):
    f.rect(x,y,x+w,y+h,fill=T['panel'],outline=col,width=4,r=10)
    f.text(x+w/2,y+28,head,28,T['ink'],'mt',bold=True)
    f.text(x+w/2,y+h/2+6,price,40,col,'mm',bold=True)
    f.text(x+w/2,y+h-36,rate,28,T['ink'],'mt')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'筆者計算　本体価格が同じ場合（税抜500円）',28,T['ink'],'lt',bold=True)
    # left current, right bill
    f.rect(80,200,960,780,fill=T['panel'],outline=T['ink'],width=2,r=12)
    f.text(520,230,'現行',30,T['ink'],'mt',bold=True)
    tag(f,130,290,360,260,'店内飲食','550円','税率10％',T['inshop'])
    tag(f,550,290,360,260,'持ち帰り','540円','税率8％',T['take'])
    # bracket
    f.line(310,580,730,580,T['ink'],3)
    f.line(310,570,310,580,T['ink'],3)
    f.line(730,570,730,580,T['ink'],3)
    f.text(520,600,'支払額の差 10円',28,T['ink'],'mt',bold=True)
    f.text(520,650,'税率差 2ポイント',28,T['ink'],'mt')
    f.rect(1040,200,1920,780,fill=T['panel'],outline=T['acc'],width=2,r=12)
    f.text(1480,230,'法案どおり実施した場合',30,T['ink'],'mt',bold=True)
    tag(f,1090,290,360,260,'店内飲食','550円','税率10％',T['inshop'])
    tag(f,1510,290,360,260,'持ち帰り','505円','税率1％',T['take'])
    f.line(1270,580,1690,580,T['acc'],3)
    f.line(1270,570,1270,580,T['acc'],3)
    f.line(1690,570,1690,580,T['acc'],3)
    f.text(1480,600,'支払額の差 45円',28,T['acc'],'mt',bold=True)
    f.text(1480,650,'税率差 9ポイント',28,T['ink'],'mt')
    chip(f,80,800,'筆者計算',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,600,340,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(340,185,'起点：法案どおり施行',28,T['ink'],'ma',bold=True)
    for j,l in enumerate(f.wrap('対象飲食料品 8％から1％。店内飲食は10％。',28,500)):
        f.text(340,240+j*32,l,28,T['ink'],'ma')
    chip(f,80,360,'各分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,430,980,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,455,'値下げが見えるなら',28,T['ink'],'lt',bold=True)
    for i,s in enumerate(('スーパーの買い回り','コンビニの持ち帰り比率','外食の店内件数')):
        f.text(110,515+i*50,'・ '+s,28,T['ink'],'lt')
    chip(f,110,745,'筆者予想',28,T['acc'],'#fff',padx=8,pady=3)
    hatchbar(f,1020,430,1920,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1050,455,'税込価格差が広がらないなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('価格を理由とする客の移動は弱まりうる。',28,820)):
        f.text(1050,530+j*34,l,28,T['ink'],'lt')
    chip(f,1050,745,'筆者予想',28,T['acc'],'#fff',padx=8,pady=3)
    f.arrow(340,340,340,430,T['ink'],3,12)
    f.arrow(340,340,1470,430,T['ink'],3,12)
    foot(f,T,D['notes'],y=860)
    return f
