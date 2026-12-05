from sk import *
SL='P46-us-tariff-refunds'
T=dict(bg='#EEF2F1',panel='#F5F8F7',ttl='#16302E',ink='#16302E',ref='#1E5E58',rest='#5A6A4A',hatch='#C8D4D0',r=12,edge='#C5D0CC')
def deco(f):
    # customs-form checkbox ticks + broker-file fastener prongs
    for y in range(80,1040,70):
        f.rect(8,y,28,y+20,outline='#16302E',width=2)
        f.line(12,y+10,18,y+16,T['ref'],3)
        f.line(18,y+16,26,y+4,T['ref'],3)
    for y in (40,80,120):
        f.rect(1970,y,1992,y+28,outline='#16302E',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,150,'2026年10月31日終了の第3四半期　粗利率の前年同期比改善',28,T['ink'],'lt',bold=True)
    # one stacked bar 145 = 130 + 15, horizontal
    x0,x1=200,1700
    y=380
    h=140
    w=x1-x0
    w130=w*130/145
    w15=w*15/145
    f.rect(x0,y,x0+w130,y+h,fill=T['ref'])
    f.rect(x0+w130,y,x1,y+h,fill=T['rest'])
    f.text(x0+w130/2,y+h/2,'関税還付の寄与　約130ベーシスポイント（会社説明）',28,'#fff','mm',bold=True)
    # callout for 15: keep label on-canvas, left of the right edge
    mx=x0+w130+w15/2
    f.line(mx,y,mx,y-36,T['ink'],2)
    f.text(mx,y-44,'約15ベーシスポイント',28,T['ink'],'mb',bold=True)
    # chip to the right of the label if it fits, else below-left
    tw=f.tw('約15ベーシスポイント',28,True)
    chip(f,mx+tw/2+8,y-92,'筆者計算',28,T['rest'],'#fff',padx=8,pady=3)
    f.line(x0,y+h,x1,y+h,T['ink'],3)
    f.text((x0+x1)/2,y+h+24,'改善幅全体　145ベーシスポイント',30,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=720)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'分岐は筆者予想。脇の数字は根拠で、同じ軸には並べていない',28,T['ref'],'#fff',padx=12,pady=5)
    # evidence side
    f.rect(80,210,560,800,fill=T['panel'],outline=T['ink'],width=2,r=10)
    f.text(110,235,'根拠（実績・手続き）',28,T['ink'],'lt',bold=True)
    ev=[
        '約50億ドルは次段階の対象区分のIEEPA関税額（企業の還付見込みではない）',
        '約45百万ドルはKohl’sの第3四半期に粗利へ反映された還付',
        '55百万ドルはTJXの当四半期の関連報酬・賞与の追加引当',
    ]
    yy=300
    for e in ev:
        for j,l in enumerate(f.wrap(e,28,420)):
            f.text(110,yy+j*32,l,28,T['ink'],'lt')
        yy+=32*len(f.wrap(e,28,420))+24
    items=[
        (600,'追加分を利益に認識できるなら','利益の上乗せが残りうる'),
        (1040,'前年の還付を埋める利益がないなら','前年同期比へ反動が出うる'),
        (1480,'還付と関連費用がともに縮小するなら','反動が和らぎうる'),
    ]
    for x,cond,out in items:
        hatchbar(f,x,210,x+420,800,T['panel'],T['hatch'],edge=T['ref'],r=10)
        for j,l in enumerate(f.wrap(cond,28,388)):
            f.text(x+16,240+j*32,l,28,T['ink'],'lt',bold=True)
        f.arrow(x+210,420,x+210,460,T['ink'],3,12)
        for j,l in enumerate(f.wrap(out,28,388)):
            f.text(x+16,480+j*34,l,28,T['ink'],'lt')
        chip(f,x+16,700,'筆者予想',28,T['ref'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=840)
    return f
