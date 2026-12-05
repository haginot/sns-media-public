from sk import *
SL='P28-shunto-2027'
T=dict(bg='#EEF2F0',panel='#F6F9F7',ttl='#1A3040',ink='#1A3040',acc='#2A7A6E',hatch='#C9D8D2',r=12,edge='#C8D4CE')
def deco(f):
    # bargaining-table mic stand rings + nameplate clips
    f.rect(0,0,2000,14,fill='#1A3040')
    for x in range(50,1960,90):
        f.circle(x,32,8,outline='#2A7A6E',width=2)
        f.line(x,40,x,52,'#2A7A6E',2)
    for x in range(40,1960,70):
        f.rect(x,1110,x+36,1122,outline='#1A3040',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,145,'共通の百分率軸。全系列は加重平均。時給と月例賃金で対象・単位が異なる。連合とUAゼンセンの対象は重なり得る。',28,T['ink'],'lt')
    rows=[
        (210,'連合 有期・短時間・契約等の時給','6.18％（概算）',6.18,'75.01円／時間','#1A3040'),
        (340,'連合 一般組合員・平均賃金方式','5.01％',5.01,'16,400円／月（定昇相当分込み）','#2A7A6E'),
        (470,'連合 300人未満の中小組合','4.69％',4.69,'定昇相当分込み','#3A6A80'),
    ]
    x0,x1=820,1550
    def X(v): return x0+(x1-x0)*v/7.5
    f.line(x0,200,x0,600,T['ink'],3)
    for y,name,lab,v,amt,c in rows:
        f.text(x0-16,y+30,name,28,T['ink'],'rm',bold=True)
        f.rect(x0,y,X(v),y+70,fill=c)
        f.text(X(v)+12,y+22,lab,28,T['ink'],'lm',bold=True)
        f.text(X(v)+12,y+52,amt,28,T['ink'],'lm')
    f.line(80,620,1920,620,'#C8D4CE',3)
    y=650
    f.text(x0-16,y+30,'UAゼンセン 短時間組合員',28,T['ink'],'rm',bold=True)
    f.rect(x0,y,X(6.14),y+70,fill='#5A4A30')
    f.text(X(6.14)+12,y+22,'6.14％',28,T['ink'],'lm',bold=True)
    f.text(X(6.14)+12,y+52,'72.9円／時間（制度昇給・ベア等込み）',28,T['ink'],'lm')
    f.text(80,760,'連合は2026年7月3日公表の最終回答集計。UAゼンセンは2026年7月末時点。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,700,360,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,170,'連合の目安',28,T['ink'],'lt',bold=True)
    f.text(110,220,'有期・短時間・契約等',28,T['ink'],'lt')
    f.text(110,265,'引き上げの目安 7％',28,T['ink'],'lt',bold=True)
    f.rect(740,145,1360,360,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(770,170,'UAゼンセン素案',28,T['ink'],'lt',bold=True)
    f.text(770,215,'上乗せ 70円／時間・5％',28,T['ink'],'lt')
    f.text(770,255,'制度昇給分が明確でない場合',28,T['ink'],'lt')
    f.text(770,295,'込み 90円／時間・7％',28,T['ink'],'lt')
    f.rect(1400,145,1920,360,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1430,170,'最低賃金の答申',28,T['ink'],'lt',bold=True)
    f.text(1430,220,'全国加重平均 1,177円／時間',28,T['ink'],'lt')
    f.text(1430,265,'引き上げ額 56円／時間',28,T['ink'],'lt')
    f.text(80,385,'出典ごとの事実。店舗の予想回答率としては描いていない。',28,T['ink'],'lt')
    chip(f,80,420,'条件と着地点は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,470,700,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,500,'時給表の複数等級を改定するか',28,T['ink'],'lt',bold=True)
    f.text(110,560,'着地点：募集時給',28,T['ink'],'lt')
    chip(f,110,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,740,470,1360,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(770,500,'法定下限が現在の採用時給を超えるか',28,T['ink'],'lt',bold=True)
    f.text(770,560,'着地点：既存者の時給',28,T['ink'],'lt')
    chip(f,770,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1400,470,1920,820,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1430,500,'周辺の同じ時間帯の',28,T['ink'],'lt',bold=True)
    f.text(1430,540,'募集時給が上がるか',28,T['ink'],'lt',bold=True)
    f.text(1430,600,'着地点：月の給与',28,T['ink'],'lt')
    f.text(1430,645,'（勤務時間による）',28,T['ink'],'lt')
    chip(f,1430,740,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
