from sk import *
SL='P13-grocery-outlet'
T=dict(bg='#F3EEE4',panel='#FBF8F2',ttl='#1C3340',ink='#1C3340',acc='#5A7048',hatch='#D5DCC8',r=12,edge='#D4CBBC')
def deco(f):
    # bargain-bin price-tag clips (not Walmart shelf labels)
    f.rect(0,0,2000,16,fill='#1C3340')
    for x in range(60,1960,140):
        f.rect(x,16,x+36,34,fill='#8B3A4A')
        f.circle(x+18,25,3,fill='#F3EEE4')
    for x in range(40,1960,80):
        f.line(x,1110,x+20,1125,'#5A7048',2)
def fig1(D):
    f=new(SL,D,T,deco)
    # grouped bars, zero line, 4 quarters, 3 series
    qs=['2025年度\n第4四半期','2026年度\n第1四半期','2026年度\n第2四半期','2026年度\n第3四半期']
    # 件数, 平均額, 売上
    data=[
        (0.9,-1.7,-0.8),
        (2.1,-3.1,-1.0),
        (1.8,-2.1,-0.3),
        (2.4,-1.9,0.5),
    ]
    cols=['#3A6A80','#8B3A4A','#5A7048']
    names=['取引件数','平均取引額','既存店売上']
    f.rect(80,145,140,185,fill=cols[0]); f.text(155,165,names[0],28,T['ink'],'lm',bold=True)
    f.rect(420,145,480,185,fill=cols[1]); f.text(495,165,names[1],28,T['ink'],'lm',bold=True)
    f.rect(760,145,820,185,fill=cols[2]); f.text(835,165,names[2],28,T['ink'],'lm',bold=True)
    z=430
    s=55  # 3.1% * 55 ≈ 170px
    x0,x1=200,1900
    step=(x1-x0)/4
    f.line(x0,z,x1,z,T['ink'],3)
    f.text(x0-14,z,'0',28,T['ink'],'rm')
    for tick in (2,-2):
        yy=z-tick*s
        f.dash(x0,yy,x1,yy,'#C8C0B0',1,8,6)
        f.text(x0-14,yy,f'{tick:+d}％',28,T['ink'],'rm')
    bw=58
    gap=8
    for i,(q,vals) in enumerate(zip(qs,data)):
        cx=x0+step*(i+.5)
        for k,v in enumerate(vals):
            xx=cx+(k-1)*(bw+gap)
            y1=z-v*s
            f.rect(xx-bw/2,min(z,y1),xx+bw/2,max(z,y1),fill=cols[k])
            lab=('＋' if v>0 else '−')+f'{abs(v)}％'
            if v>=0: f.text(xx,y1-8,lab,28,T['ink'],'mb',bold=True)
            else: f.text(xx,y1+8,lab,28,T['ink'],'mt',bold=True)
        # labels well below deepest bar (-3.1% → z+170) plus value label
        for j,l in enumerate(q.split('\n')):
            f.text(cx,z+230+j*34,l,28,T['ink'],'mt',bold=True)
    f.text(x0,780,'2025年度第4四半期の既存店売上は13週ベース。閉鎖店は2026年度の集計から順次外れた。すべて実績値。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,140,960,320,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,165,'会社開示（実績）',28,T['ink'],'lt',bold=True)
    f.text(110,205,'対象36店は2026年3〜4月に閉店済み',28,T['ink'],'lt')
    f.text(110,245,'2026年度第3四半期（前年同期比）',28,T['ink'],'lt')
    f.text(110,280,'取引件数＋2.4％　平均取引額−1.9％　既存店売上＋0.5％',28,T['ink'],'lt')
    hatchbar(f,1040,140,1920,320,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,1070,155,'会社見込み',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(1070,220,'2027年度第4四半期までにほぼ完了',28,T['ink'],'lt',bold=True)
    f.text(1070,270,'再編費用 純額 22〜29百万ドル',28,T['ink'],'lt',bold=True)
    chip(f,80,345,'条件分岐後の見立ては筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,400,960,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,430,'契約整理',30,T['ink'],'lt',bold=True)
    f.text(110,480,'引き渡しが想定に沿う場合',28,T['ink'],'lt',bold=True)
    f.text(110,520,'費用・支払いが見込みの範囲か確認',28,T['ink'],'lt')
    f.text(110,590,'引き渡しが長引く場合',28,T['ink'],'lt',bold=True)
    f.text(110,630,'完了時期と純額の着地を見直す',28,T['ink'],'lt')
    chip(f,110,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,400,1920,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,430,'既存店売上',30,T['ink'],'lt',bold=True)
    f.text(1070,480,'件数増と平均取引額の下落縮小が続く場合',28,T['ink'],'lt',bold=True)
    f.text(1070,520,'プラス転換の持続を確認',28,T['ink'],'lt')
    f.text(1070,590,'件数の伸びが鈍り平均取引額の下落が続く場合',28,T['ink'],'lt',bold=True)
    f.text(1070,630,'売上の伸びは再び弱まる',28,T['ink'],'lt')
    chip(f,1070,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
