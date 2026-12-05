from sk import *
SL='P36-agentic-commerce'
T=dict(bg='#F3F0E8',panel='#F8F6EF',ttl='#1E2A28',ink='#1E2A28',entry='#3A5E6E',ful='#5A6B3A',hatch='#D4D0C4',r=12,edge='#D0CBBE')
def deco(f):
    # curbside pickup stall stencils + tote-bin rim notches (not Target hooks / Walmart shelf / P16 stall T)
    for i,n in enumerate(('A','B','C')):
        x=80+i*70
        f.rect(x,16,x+44,52,outline='#1E2A28',width=3,r=2)
        f.text(x+22,34,n,28,'#1E2A28','mm',bold=True)
    for x in range(60,1940,36):
        f.rect(x,1104,x+18,1120,fill='#1E2A28')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'分母：Targetの2026年第3四半期の商品売上',28,T['ink'],'lt',bold=True)
    # two stacked bars full width
    x0,x1=280,1680
    w=x1-x0
    rows=[
        (230,'注文の入口',[(0.802,'80.2％','店舗起点',T['entry']),(0.198,'19.8％','デジタル起点',T['ful'])]),
        (430,'履行場所',[(0.974,'97.4％','店舗履行',T['entry']),(0.026,'2.6％','店舗外履行',T['ful'])]),
    ]
    for y,name,segs in rows:
        f.text(80,y+40,name,30,T['ink'],'lm',bold=True)
        x=x0
        for i,(p,lab,nm,c) in enumerate(segs):
            xx=x+w*p
            f.rect(x,y,xx,y+80,fill=c)
            if p>0.15:
                f.text((x+xx)/2,y+40,f'{nm}  {lab}',28,'#fff','mm',bold=True)
            else:
                # callout
                f.line(xx-2,y,xx-2+40,y-36,T['ink'],2)
                f.text(xx+48,y-48,f'{nm}  {lab}',28,T['ink'],'lm',bold=True)
            x=xx
        f.line(x0,y+80,x1,y+80,T['ink'],2)
    f.rect(80,560,1920,740,fill=T['panel'],outline=T['ink'],width=2,r=10)
    f.text(110,585,'店舗履行には、店頭、店舗発送、店内・車での受取、即日配送が含まれる。',28,T['ink'],'lt')
    f.text(110,635,'デジタル起点の商品売上に占める店舗履行  約86.9％',30,T['ink'],'lt',bold=True)
    chip(f,110,680,'筆者計算（分母はデジタル起点の商品売上）',28,T['ful'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=770)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'各枝の見立ては筆者予想（対象年は2027年）',28,T['entry'],'#fff',padx=12,pady=5)
    items=[
        (80,'2026年3月24日','OpenAI／Walmartアプリ提供発表','会話の候補から小売の決済へ引き継げるなら','外部AIから小売の決済へ'),
        (545,'2026年3月19日','GoogleのUCP機能更新','店舗在庫や受取枠まで返せるなら','受取時刻で候補を比較'),
        (1010,'2026年11月25日','Target四半期報告書の提出日','受取注文が移し替えを超えて増えるなら','受取作業の時間帯が変化'),
        (1475,'2026年11月24日','WalmartのMuse対応発表','承認と支出上限を把握できるなら','定番品の再注文を委任'),
    ]
    for x,d,src,cond,out in items:
        f.rect(x,210,x+430,860,fill=T['panel'],outline=T['ink'],width=2,r=12)
        f.text(x+16,230,d,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(src,28,398)):
            f.text(x+16,270+j*32,l,28,T['ink'],'lt')
        f.arrow(x+215,360,x+215,400,T['ink'],3,12)
        for j,l in enumerate(f.wrap(cond,28,398)):
            f.text(x+16,410+j*34,l,28,T['ink'],'lt')
        hatchbar(f,x+16,620,x+414,800,T['panel'],T['hatch'],edge=T['entry'],r=8)
        for j,l in enumerate(f.wrap(out,28,370,bold=True)):
            f.text(x+223,650+j*34,l,28,T['ink'],'ma',bold=True)
        chip(f,x+16,812,'筆者予想',28,T['entry'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=900)
    return f
