from sk import *
SL='P48-calendar-2027'
T=dict(bg='#F4F2EC',panel='#F8F6F1',ttl='#1A2A28',ink='#1A2A28',acc='#3A5A4A',bill='#8A4A1A',hatch='#D4D0C4',r=12,edge='#D0CCC4')
def deco(f):
    # desk-calendar coil rings + weekday-column rules (not P39 punch holes)
    for x in range(80,1920,36):
        f.circle(x,22,7,outline='#1A2A28',width=2)
        f.circle(x,22,3,fill='#3A5A4A')
    for x in range(80,1960,160):
        f.line(x,1100,x,1125,'#C8C4BC',2)
def fig1(D):
    f=new(SL,D,T,deco)
    # spring left, autumn right, connected
    f.rect(80,160,420,280,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(250,190,'春',30,T['ink'],'ma',bold=True)
    f.text(250,235,'2027年4月1日',32,T['ink'],'ma',bold=True)
    items=[
        (320,'リース会計','該当する事業年度等の期首','原則適用',False),
        (500,'育成就労制度','運用開始','',False),
        (680,'食品の消費税引下げ案','開始日（案）','参議院審議中の法案',True),
    ]
    for y,head,sub,note,bill in items:
        if bill:
            f.dashrect(80,y,980,y+150,T['bill'],3,12,8)
            f.rect(80,y,980,y+150,fill=T['panel'],r=10)
            f.dashrect(80,y,980,y+150,T['bill'],3,12,8)
        else:
            f.rect(80,y,980,y+150,fill=T['panel'],outline=T['ink'],width=3,r=10)
        f.text(110,y+20,head,28,T['ink'],'lt',bold=True)
        f.text(110,y+60,sub,28,T['ink'],'lt')
        if note:
            col=T['bill'] if bill else T['ink']
            f.text(110,y+100,note,28,col,'lt',bold=bill)
        if bill:
            chip(f,700,y+95,'法案',28,T['bill'],'#fff',padx=10,pady=3)
    # autumn
    f.line(980,220,1180,220,T['ink'],4)
    f.rect(1180,160,1920,280,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1550,190,'秋',30,T['ink'],'ma',bold=True)
    f.text(1550,235,'2027年10月1日',32,T['ink'],'ma',bold=True)
    f.rect(1180,320,1920,830,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1220,360,'短時間労働者の社会保険適用拡大',28,T['ink'],'lt',bold=True)
    f.text(1220,430,'企業規模要件',28,T['ink'],'lt')
    f.text(1220,480,'（厚生年金の被保険者数）',28,T['ink'],'lt')
    f.text(1220,560,'51人以上  →  36人以上',34,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=870)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'条件から先の店舗対応は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    rows=[
        ('食品の税率案','2027年4月1日　対象飲食料品 8％ → 1％（案）',
         '開始日を維持して成立し、対象を早期に特定できるなら','値札・レジ・会計の設定を同時に点検する店舗が増えそうだ'),
        ('園芸博覧会','2027年3月19日〜9月26日（公表会期）',
         '周辺店で実際に来店が増え、時間帯の偏りを確認できるなら','人員・発注を混雑時間帯に絞る店が出てきそうだ'),
        ('社会保険の適用拡大','2027年10月1日',
         '新たな適用法人に、加入要件を満たす人がいるなら','人件費予算の見直しが起きうる'),
    ]
    y=210
    for head,date,cond,out in rows:
        f.rect(80,y,480,y+200,fill=T['panel'],outline=T['ink'],width=2,r=8)
        f.text(100,y+16,head,28,T['ink'],'lt',bold=True)
        for j,l in enumerate(f.wrap(date,28,360)):
            f.text(100,y+60+j*32,l,28,T['ink'],'lt')
        hatchbar(f,510,y,1180,y+200,T['panel'],T['hatch'],edge=T['acc'],r=8)
        for j,l in enumerate(f.wrap(cond,28,640)):
            f.text(530,y+30+j*32,l,28,T['ink'],'lt')
        hatchbar(f,1210,y,1920,y+200,T['panel'],T['hatch'],edge=T['acc'],r=8)
        for j,l in enumerate(f.wrap(out,28,680)):
            f.text(1230,y+24+j*32,l,28,T['ink'],'lt')
        chip(f,1230,y+150,'筆者予想',28,T['acc'],'#fff',padx=8,pady=3)
        f.arrow(480,y+100,502,y+100,T['ink'],2,10)
        f.arrow(1180,y+100,1202,y+100,T['ink'],2,10)
        y+=220
    foot(f,T,D['notes'],y=900)
    return f
