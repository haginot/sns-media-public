from sk import *
SL='P43-fed-2027'
T=dict(bg='#EEF3F2',panel='#F5F9F8',ttl='#16323A',ink='#16323A',y1='#1A3A48',y2='#1E6B68',hatch='#C5D8D4',r=12,edge='#C5D0CE')
def deco(f):
    # statement-paper staple holes + projection-table row rules (not deposition screws / calendar punches)
    for y in (70,130):
        f.circle(24,y,6,outline='#16323A',width=2)
        f.circle(24,y,2,fill='#16323A')
    for y in range(200,1080,28):
        f.line(1976,y,1994,y,'#C5D0CE',2)
def fig1(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'指標ごとの中央値（2026年9月SEP）',28,T['y2'],'#fff',padx=12,pady=5)
    f.rect(80,200,112,230,fill=T['y1']); f.text(122,215,'2026年',28,T['ink'],'lm',bold=True)
    f.rect(280,200,312,230,fill=T['y2']); f.text(322,215,'2027年',28,T['ink'],'lm',bold=True)
    groups=[
        ('政策金利（年末）',4.1,4.1,'4.1％','4.1％'),
        ('実質GDP成長率（前年第4四半期比）',2.3,2.4,'2.3％','2.4％'),
        ('PCE物価上昇率（前年第4四半期比）',3.7,2.3,'3.7％','2.3％'),
    ]
    x0,x1=820,1750
    vmax=5.0
    ys=[280,480,680]
    h=50
    f.line(x0,260,x0,830,T['ink'],3)
    f.line(x0,830,x1,830,T['ink'],3)
    for t in (0,1,2,3,4,5):
        x=x0+(x1-x0)*t/vmax
        f.line(x,830,x,842,T['ink'],2)
        f.text(x,856,f'{t}',28,T['ink'],'mt')
    f.text(1285,890,'％',28,T['ink'],'mt',bold=True)
    for y,(name,a,b,la,lb) in zip(ys,groups):
        for j,l in enumerate(f.wrap(name,28,480,bold=True)):
            f.text(x0-20,y+h+j*32,l,28,T['ink'],'rm',bold=True)
        xa=x0+(x1-x0)*a/vmax
        xb=x0+(x1-x0)*b/vmax
        hatchbar(f,x0,y,xa,y+h,T['y1'],T['hatch'],edge=T['ink'],ew=2)
        hatchbar(f,x0,y+h+12,xb,y+h+12+h,T['y2'],T['hatch'],edge=T['ink'],ew=2)
        f.text(xa+12,y+h/2,la,28,T['ink'],'lm',bold=True)
        f.text(xb+12,y+h+12+h/2,lb,28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=930)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'結果側は筆者予想（対象年は2027年）。分岐に確率は付けていない',28,T['y2'],'#fff',padx=12,pady=5)
    f.text(80,205,'出発点の注記：2026年10月28日のFF金利誘導目標レンジ 3.75〜4％',28,T['ink'],'lt')
    items=[
        (80,'物価上昇が鈍り、実質所得が底堅いなら','日用品の買上点数が持ち直す店舗が出てきそうだ'),
        (545,'分割払いの負担が和らがないなら','高額品の購入延期や低価格帯への移行が続きうる'),
        (1010,'ローンの提示金利が下がり、雇用が安定するなら','高額品の成約率が改善する売り場が出てきそうだ'),
        (1475,'雇用環境が崩れ、所得の先行きに慎重になるなら','購入時期をずらせる商品の回復は遅れうる'),
    ]
    for x,cond,out in items:
        f.rect(x,250,x+430,500,fill=T['panel'],outline=T['ink'],width=2,r=10)
        for j,l in enumerate(f.wrap(cond,28,398)):
            f.text(x+16,270+j*32,l,28,T['ink'],'lt')
        f.arrow(x+215,430,x+215,500,T['ink'],3,12)
        hatchbar(f,x,510,x+430,820,T['panel'],T['hatch'],edge=T['y2'],r=10)
        for j,l in enumerate(f.wrap(out,28,398)):
            f.text(x+16,535+j*32,l,28,T['ink'],'lt')
        chip(f,x+16,740,'筆者予想',28,T['y2'],'#fff',padx=8,pady=3)
    foot(f,T,D['notes'],y=860)
    return f
