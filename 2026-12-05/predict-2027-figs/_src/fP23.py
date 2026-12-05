from sk import *
SL='P23-delivery-platforms'
T=dict(bg='#F2F0EB',panel='#F8F6F1',ttl='#1A3040',ink='#1A3040',acc='#2A6B6A',hatch='#D0D8D4',r=12,edge='#D4D0C8')
def deco(f):
    # thermal-bag zipper teeth + receipt tear-off (not annual #40 delivery world)
    f.rect(0,0,2000,16,fill='#1A3040')
    for x in range(10,1990,14):
        f.line(x,16,x+7,28,'#2A6B6A',2)
    for x in range(0,2000,20):
        f.line(x,1110,x+10,1125,T['ink'],1)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(80,150,'共通軸はドル／件。指標の集計範囲は各社で異なる。外食の客単価としては表示していない。',28,T['ink'],'lt')
    x0,x1=500,1550
    def X(v): return x0+(x1-x0)*v/130.0
    f.line(x0,220,x0,700,T['ink'],3)
    # DoorDash 34
    f.text(x0-16,300,'DoorDash',30,T['ink'],'rm',bold=True)
    f.rect(x0,260,X(34),360,fill='#1A3040')
    f.text(X(34)+16,310,'約34ドル／件（筆者計算）',32,T['ink'],'lm',bold=True)
    f.text(x0,385,'GOV 339億ドル ／ 注文数 9億9,300万件',28,T['ink'],'lt')
    # wait that last text starts at x0-16 with lm, will sit on the axis. Put below the bar, left of bar start? Put at x0, 380
    # Instacart 115
    f.text(x0-16,560,'Instacart',30,T['ink'],'rm',bold=True)
    f.rect(x0,520,X(115),620,fill='#2A6B6A')
    f.text(X(115)+16,555,'約115ドル／件（筆者計算）',32,T['ink'],'lm',bold=True)
    f.text(x0,640,'GTV 105億2,800万ドル ／ 注文数 9,140万件',28,T['ink'],'lt')
    f.line(x0,700,x1,700,T['ink'],3)
    for t,lab in ((0,'0'),(50,'50'),(100,'100'),(130,'130')):
        f.line(X(t),700,X(t),712,T['ink'],2)
        f.text(X(t),728,lab,28,T['ink'],'mt')
    f.text(x1+40,728,'ドル／件',28,T['ink'],'lm')
    # captions under bars - I'll add properly in a patch if the GOV line is wrong
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    hatchbar(f,80,145,960,280,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,110,160,'会社の説明',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(110,215,'Uberの完了見込み 2027年後半',28,T['ink'],'lt',bold=True)
    hatchbar(f,1040,145,1920,280,T['panel'],T['hatch'],edge=T['acc'],r=12)
    chip(f,1070,160,'会社の説明',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(1070,215,'DoorDash案件の完了見込み',28,T['ink'],'lt',bold=True)
    f.text(1070,250,'2027年末〜2028年上半期',28,T['ink'],'lt')
    f.rect(700,310,1300,400,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1000,355,'2027年の注文経路',30,T['ink'],'mm',bold=True)
    chip(f,80,310,'分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,430,960,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,460,'承認・機能の実装が進む場合',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('配車の画面や店のサイトから、店舗の調理と配達へつながる。',28,800)):
        f.text(110,515+j*36,l,28,T['ink'],'lt')
    f.text(110,620,'審査が長引く場合は、買収の枝をここで点線で止める。',28,T['ink'],'lt')
    f.dash(110,680,880,680,T['acc'],4,12,8)
    f.text(110,710,'買収の進行は未確定',28,T['ink'],'lt')
    chip(f,110,750,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,430,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,460,'提携で注文画面と配達を分ける場合',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('買い物アプリや飲食チェーンの自社アプリから、店舗の調理と配達へつながる。',28,800)):
        f.text(1070,515+j*36,l,28,T['ink'],'lt')
    chip(f,1070,750,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
