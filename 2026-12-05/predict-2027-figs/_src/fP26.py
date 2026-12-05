from sk import *
SL='P26-ikusei-shuro'
T=dict(bg='#F4F1EA',panel='#FBF8F2',ttl='#1A2F28',ink='#1A2F28',acc='#2F5E46',hatch='#D2DDD0',r=12,edge='#D4D0C6')
def deco(f):
    # visa-page corner staples + rule-book binding thread (not passport stamps)
    f.rect(0,0,22,1125,fill='#2F5E46')
    for y in range(60,1080,70):
        f.line(6,y,16,y+20,'#F4F1EA',2)
    for x in range(40,1960,90):
        f.rect(x,8,x+16,28,fill='#1A2F28')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,150,'都市と地方の区分は配属先の店舗所在地ではなく、事業者の本店所在地。数字は協議会の自主ルールによる枠。',28,T['ink'],'lt')
    f.rect(80,200,1920,340,fill='#1A2F28')
    f.text(1000,240,'2027年度〜2028年度の上限',28,'#fff','mm')
    f.text(1000,300,'5,300人',40,'#fff','mm',bold=True)
    f.line(600,340,600,370,T['ink'],3)
    f.line(1400,340,1400,370,T['ink'],3)
    f.line(600,370,1400,370,T['ink'],3)
    f.rect(80,390,960,560,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(520,430,'2027年度の枠',28,T['ink'],'mm')
    f.text(520,500,'2,650人',36,T['ink'],'mm',bold=True)
    f.rect(1040,390,1920,560,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1480,430,'2028年度の枠',28,T['ink'],'mm')
    f.text(1480,500,'2,650人',36,T['ink'],'mm',bold=True)
    f.text(1000,590,'各年度とも、本店所在地により都市枠と地方枠へ二分（協議会の自主ルール）',28,T['ink'],'mm')
    f.rect(80,630,960,820,fill=T['panel'],outline=T['acc'],width=3,r=12)
    f.text(520,680,'都市枠',28,T['ink'],'mm')
    f.text(520,740,'1,325人／年',36,T['ink'],'mm',bold=True)
    f.rect(1040,630,1920,820,fill=T['panel'],outline=T['acc'],width=3,r=12)
    f.text(1480,680,'地方枠',28,T['ink'],'mm')
    f.text(1480,740,'1,325人／年',36,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=870)
    return f

def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,1920,250,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'都市枠・地方枠 それぞれ 1,325人／年（協議会の自主ルール）',28,T['ink'],'lt',bold=True)
    f.text(110,215,'判定は「申請事業者数」、次いで「希望人数の合計」。抽選で選定、または按分に先立つ配分は 1人分／事業者。',28,T['ink'],'lt')
    # three official allocation boxes, then forecast
    f.rect(80,280,680,520,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,310,'事業者数が枠を超過',28,T['ink'],'lt',bold=True)
    f.text(110,370,'抽選',32,T['ink'],'lt',bold=True)
    f.text(110,420,'選定された場合は 1人分／事業者',28,T['ink'],'lt')
    f.rect(710,280,1310,520,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(740,310,'事業者数は枠内で',28,T['ink'],'lt',bold=True)
    f.text(740,350,'希望人数の合計が超過',28,T['ink'],'lt',bold=True)
    f.text(740,410,'各事業者に1人分を配分したあと',28,T['ink'],'lt')
    f.text(740,450,'残りを按分',28,T['ink'],'lt')
    f.rect(1340,280,1920,520,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1370,310,'事業者数も希望人数も枠内',28,T['ink'],'lt',bold=True)
    f.text(1370,390,'申請に応じて配分',32,T['ink'],'lt',bold=True)
    hatchbar(f,80,560,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,595,'抽選や按分で希望を下回る場合',28,T['ink'],'lt',bold=True)
    f.text(110,655,'出店や営業時間の計画を見直す可能性',32,T['ink'],'lt',bold=True)
    chip(f,110,730,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
