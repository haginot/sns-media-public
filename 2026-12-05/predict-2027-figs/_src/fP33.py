from sk import *
SL='P33-agi-timelines'
T=dict(bg='#EEF1F4',panel='#F6F8FA',ttl='#1A2A44',ink='#1A2A44',acc='#2C4A6E',hatch='#C5D0DC',r=12,edge='#C5CED6')
def deco(f):
    # lab-timer bezel notches + clipboard clip rail (not graph paper / monitor bezels)
    f.rect(0,0,2000,16,fill='#1A2A44')
    f.rect(940,16,1060,44,fill='#1A2A44',r=4)
    f.rect(970,28,1030,52,fill='#2C4A6E',r=3)
    for x in range(40,1960,28):
        h=16 if (x//28)%5==0 else 9
        f.line(x,1110,x,1110+h,T['ink'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    # axis 1.0 to 3.5
    x0,x1,ylo,yhi=220,1780,0.95,3.55
    def X(v): return x0+(x1-x0)*(v-ylo)/(yhi-ylo)
    f.line(X(1.0),740,X(3.5),740,T['ink'],3)
    ticks=[1.0,1.5,2.0,2.5,3.0,3.5]
    for t in ticks:
        x=X(t)
        f.line(x,740,x,752,T['ink'],2)
        lab='1' if t==1.0 else (str(t) if t!=int(t) else f'{int(t)}')
        if t in (1.0,1.5,2.0,2.5,3.0,3.5):
            f.text(x,766, f'{t:g}',28,T['ink'],'mt')
    f.text(1000,810,'従来の能力向上ペースに対する倍率（ペース）',28,T['ink'],'mt',bold=True)
    # upper: ~2x point + dashed band 1.3-3
    y1=280
    f.dash(X(1.3),y1,X(3.0),y1,T['acc'],4,12,8)
    f.line(X(1.3),y1-12,X(1.3),y1+12,T['acc'],3)
    f.line(X(3.0),y1-12,X(3.0),y1+12,T['acc'],3)
    f.circle(X(2.0),y1,14,fill=T['acc'])
    f.text(X(2.0),y1-28,'約2倍',32,T['ink'],'mb',bold=True)
    f.text(X(1.3),y1+28,'1.3倍',28,T['ink'],'mt')
    f.text(X(3.0),y1+28,'3倍',28,T['ink'],'mt')
    f.text(80,210,'METRの総合判断（仕様が明確な課題）',28,T['ink'],'lt',bold=True)
    f.text(80,360,'評価者が驚かない幅',28,T['acc'],'lt',bold=True)
    # lower: 1.9 with solid CI 1.5-2.8
    y2=520
    f.line(X(1.5),y2,X(2.8),y2,T['ink'],5)
    f.line(X(1.5),y2-14,X(1.5),y2+14,T['ink'],4)
    f.line(X(2.8),y2-14,X(2.8),y2+14,T['ink'],4)
    f.circle(X(1.9),y2,14,fill=T['ink'])
    f.text(X(1.9),y2-28,'1.9倍',32,T['ink'],'mb',bold=True)
    f.text(X(1.5),y2+28,'1.5倍',28,T['ink'],'mt')
    f.text(X(2.8),y2+28,'2.8倍',28,T['ink'],'mt')
    f.text(80,450,'AECIの傾きの推定',28,T['ink'],'lt',bold=True)
    f.text(80,600,'95%信頼区間',28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,150,420,330,fill=T['panel'],outline=T['ink'],width=3,r=12)
    for j,l in enumerate(f.wrap('社内での成果',30,300,bold=True)):
        f.text(250,200+j*36,l,30,T['ink'],'ma',bold=True)
    # two hatched branches
    hatchbar(f,620,150,1920,430,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(650,175,'第三者が費用・人の介入を確認し、購入できる製品で再現するなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('検収済み成果あたりの価格で比較する動きが出てきそうだ。',28,1200)):
        f.text(650,260+j*36,l,28,T['ink'],'lt')
    chip(f,650,360,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,620,460,1920,700,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(650,485,'提供範囲が制限されるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('導入時期は利用条件の開示次第。',28,1200)):
        f.text(650,555+j*36,l,28,T['ink'],'lt')
    chip(f,650,630,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.arrow(430,240,600,280,T['ink'],3,16)
    f.arrow(430,240,600,560,T['ink'],3,16)
    # dated sources
    f.text(80,730,'一次資料',28,T['ink'],'lt',bold=True)
    boxes=[
        (80,770,680,880,'2026年11月5日','METR 社内モデルを含む独立評価'),
        (700,770,1300,880,'2026年11月20日','METR 公開モデルの能力評価'),
        (1320,770,1920,880,'2026年12月4日','Anthropic 開発ペース指標の解説'),
    ]
    for x0,y0,x1,y1,d,lab in boxes:
        f.rect(x0,y0,x1,y1,fill=T['panel'],outline=T['ink'],width=2,r=10)
        f.text(x0+16,y0+18,d,28,T['ink'],'lt',bold=True)
        f.text(x0+16,y0+58,lab,28,T['ink'],'lt')
    foot(f,T,D['notes'],y=910)
    return f
