from sk import *
SL='P19-colowide'
T=dict(bg='#F3EEE8',panel='#FBF7F3',ttl='#3A2418',ink='#3A2418',acc='#2A6A5E',hatch='#D6CFC4',r=12,edge='#D8D0C6')
def deco(f):
    # chopstick-sleeve hash marks (not merlot wood / noren)
    f.rect(0,0,2000,14,fill='#3A2418')
    for x in range(30,1970,28):
        f.line(x,18,x+14,40,'#2A6A5E',2)
    for x in range(40,1960,90):
        f.line(x,1110,x+30,1110,'#3A2418',3)
def fig1(D):
    f=new(SL,D,T,deco)
    # four bars, length = progress / 100 of a common 100% scale
    rows=[
        (200,'連結・売上収益','通期予想','173,623','351,642',49.4,'#3A2418'),
        (340,'連結・事業利益','通期予想','5,246','16,038',32.7,'#2A6A5E'),
        (520,'C-United・売上収益','通期計画','19,079','39,388',48.4,'#3A2418'),
        (660,'C-United・事業利益','通期計画','1,052','3,313',31.8,'#2A6A5E'),
    ]
    f.text(80,150,'棒の全長は通期予想または通期計画（＝100％）。塗りは中間期実績。進捗率は筆者計算。',28,T['ink'],'lt')
    f.text(80,185,'単位：百万円',28,T['ink'],'lt')
    x0,x1=620,1500
    def X(p): return x0+(x1-x0)*p/100.0
    f.line(x0,200,x0,760,T['ink'],3)
    for y,name,planlab,act,plan,pct,col in rows:
        f.text(x0-16,y+30,name,28,T['ink'],'rm',bold=True)
        hatchbar(f,x0,y,x1,y+70,T['panel'],T['hatch'],edge=T['acc'])
        f.rect(x0,y,X(pct),y+70,fill=col)
        f.text(X(pct)+12,y+22,f'中間期 {act}',28,T['ink'],'lm',bold=True)
        f.text(X(pct)+12,y+52,f'進捗 {pct}％（筆者計算）',28,T['ink'],'lm')
        f.text(x1+12,y+35,f'{planlab} {plan}',28,T['ink'],'lm')
    f.text(80,780,'連結とC-United。C-Unitedの通期は計画。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=840)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    hatchbar(f,80,145,1920,300,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,175,'共通の前提（筆者計算）',28,T['ink'],'lt',bold=True)
    f.text(110,225,'C-Unitedの下期売上収益を、通期計画から中間期実績を引いた必要額に置く',28,T['ink'],'lt')
    f.text(110,265,'下期売上収益の必要額 20,309百万円',32,T['ink'],'lt',bold=True)
    chip(f,80,325,'分岐は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,380,960,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,415,'事業利益率が中間期並みなら',28,T['ink'],'lt',bold=True)
    f.text(110,470,'中間期事業利益率 5.5％',28,T['ink'],'lt')
    f.text(110,530,'通期計画に届きにくい',32,T['ink'],'lt',bold=True)
    f.text(110,580,'通期事業利益計画 3,313百万円',28,T['ink'],'lt')
    chip(f,110,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,380,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,415,'下期に必要な利益率まで改善するなら',28,T['ink'],'lt',bold=True)
    f.text(1070,470,'下期に必要な事業利益 2,261百万円',28,T['ink'],'lt')
    f.text(1070,510,'下期事業利益率 約11.1％（筆者計算・丸め）',28,T['ink'],'lt')
    f.text(1070,570,'計画に届く余地',32,T['ink'],'lt',bold=True)
    chip(f,1070,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
