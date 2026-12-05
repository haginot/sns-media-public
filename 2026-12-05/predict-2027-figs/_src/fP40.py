from sk import *
SL='P40-japan-jobs-ai'
T=dict(bg='#F3F4F0',panel='#F7F8F4',ttl='#1A2C28',ink='#1A2C28',acc='#2A5E4A',hatch='#CDD8D0',r=12,edge='#C8D0C8')
def deco(f):
    # pay-envelope window corners + attendance-card slot lips (not time-clock / pinboard)
    for cx,cy in ((50,40),(1950,40),(50,1085),(1950,1085)):
        f.rect(cx-28,cy-16,cx+28,cy+16,outline='#1A2C28',width=2,r=3)
        f.rect(cx-20,cy-10,cx+20,cy+10,outline='#2A5E4A',width=1,r=2)
    for x in range(80,1920,80):
        f.rect(x,1106,x+40,1120,outline='#1A2C28',width=2)
        f.line(x+8,1106,x+32,1106,T['bg'],3)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'2026年10月　パートタイムを含む常用・原数値',28,T['ink'],'lt',bold=True)
    rows=[
        ('一般事務従事者',0.30,'0.30倍'),
        ('販売従事者',1.85,'1.85倍'),
        ('接客・給仕職業従事者',2.31,'2.31倍'),
        ('介護サービス職業従事者',3.96,'3.96倍'),
    ]
    x0,x1,y0=620,1700,220
    vmax=4.4
    # axis
    f.line(x0,y0,x0,820,T['ink'],3)
    f.line(x0,820,x1,820,T['ink'],3)
    for t in (0,1,2,3,4):
        x=x0+(x1-x0)*t/vmax
        f.line(x,820,x,832,T['ink'],2)
        f.text(x,844,f'{t}',28,T['ink'],'mt')
    # ref line 1.09
    xr=x0+(x1-x0)*1.09/vmax
    f.dash(xr,y0,xr,820,T['acc'],3,10,8)
    f.text(xr,y0-8,'職業計 1.09倍',28,T['acc'],'mb',bold=True)
    ys=[260,400,540,680]
    h=70
    for y,(name,v,lab) in zip(ys,rows):
        f.text(x0-16,y+h/2,name,28,T['ink'],'rm',bold=True)
        x=x0+(x1-x0)*v/vmax
        f.rect(x0,y,x,y+h,fill=T['acc'])
        f.text(x+14,y+h/2,lab,30,T['ink'],'lm',bold=True)
    f.text(1160,880,'有効求人倍率（倍）',28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=920)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'分岐は筆者予想。複数の枝が同時に生じる場合もある',28,T['acc'],'#fff',padx=12,pady=5)
    f.rect(80,200,600,400,fill=T['panel'],outline=T['ink'],width=3,r=12)
    for j,l in enumerate(f.wrap('確認・修正込みで総工数が減る',28,480,bold=True)):
        f.text(340,260+j*36,l,28,T['ink'],'ma',bold=True)
    branches=[
        (80,'必要な時間帯の採用が難しいなら','品出し・接客に振り向ける','販売 1.85倍　接客・給仕 2.31倍'),
        (700,'本部の処理件数が横ばいなら','補充枠や求人要件を見直す','一般事務 0.30倍'),
        (1320,'閉店後の仕事がまとまって減り、客数・営業時間は大きく変わらないなら','残業やシフト時間が先に減る','非正規 前年同月差 41万人増'),
    ]
    for x,cond,out,ev in branches:
        hatchbar(f,x,500,x+600,880,T['panel'],T['hatch'],edge=T['acc'],r=12)
        for j,l in enumerate(f.wrap(cond,28,560)):
            f.text(x+20,520+j*32,l,28,T['ink'],'lt',bold=True)
        f.arrow(x+300,620,x+300,655,T['ink'],3,12)
        for j,l in enumerate(f.wrap(out,28,560,bold=True)):
            f.text(x+20,665+j*32,l,28,T['ink'],'lt',bold=True)
        f.text(x+20,760,ev,28,T['ink'],'lt')
        f.text(x+20,796,'2026年10月の公表統計',28,T['ink'],'lt')
        chip(f,x+20,830,'筆者予想',28,T['acc'],'#fff',padx=8,pady=3)
        f.arrow(340,400,x+300,500,T['ink'],3,12)
    foot(f,T,D['notes'],y=910)
    return f
