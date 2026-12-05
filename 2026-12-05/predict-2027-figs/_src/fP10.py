from sk import *
SL='P10-mcdonalds-next'
T=dict(bg='#F5F3EE',panel='#FBF9F5',ttl='#1A2E3B',ink='#1A2E3B',acc='#B8923A',hatch='#E4D6B0',r=12,edge='#D8D2C6')
def deco(f):
    # drive-thru canopy bolt row + speaker-post rings (not diner hex / carnival tickets)
    f.rect(0,0,2000,20,fill='#1A2E3B')
    for x in range(40,1980,70):
        f.circle(x,10,5,fill='#B8923A')
    for cx,cy in ((40,90),(1960,90),(40,1060),(1960,1060)):
        f.circle(cx,cy,20,outline='#1A2E3B',width=3)
        f.circle(cx,cy,10,outline='#B8923A',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    panel(f,T,60,140,960,820)
    f.text(90,175,'店舗効率（期限は置かない）',30,T['ink'],'lt',bold=True)
    f.rect(90,220,930,490,fill='#EEF2F4',outline=T['ink'],width=3,r=12)
    chip(f,110,250,'会社目標',28,T['ink'],'#fff',padx=10,pady=4)
    f.text(110,330,'約250bp',48,T['ink'],'lt',bold=True)
    f.text(110,400,'店舗レベルの総効率改善目標',28,T['ink'],'lt')
    f.text(110,450,'米国・国際運営市場での全面展開に伴う目標',28,T['ink'],'lt')
    f.rect(90,520,930,780,fill='#F7F0DC',outline=T['acc'],width=3,r=12)
    chip(f,110,540,'会社換算',28,'#7A5A18','#fff',padx=10,pady=4)
    f.text(110,610,'年約10万ドル',48,T['ink'],'lt',bold=True)
    f.text(110,680,'米国平均店のキャッシュフロー改善相当額',28,T['ink'],'lt')
    # right bars 会社計画
    panel(f,T,1000,140,1940,820)
    f.text(1040,175,'加盟店支援の累計（会社計画）',30,T['ink'],'lt',bold=True)
    x0,x1=1180,1680
    def X(v): return x0+(x1-x0)*v/85.0
    rows=[(250,'2030年末まで',50,'約50億ドル','累計'),
          (430,'2036年末まで',85,'約85億ドル','総額')]
    f.line(x0,200,x0,620,T['ink'],3)
    for y,lab,v,txt,sub in rows:
        f.text(x0-16,y+50,lab,28,T['ink'],'rm',bold=True)
        hatchbar(f,x0,y,X(v),y+100,T['panel'],T['hatch'],edge=T['acc'])
        f.text(X(v)+16,y+36,txt,32,T['ink'],'lm',bold=True)
        f.text(X(v)+16,y+74,sub+'・会社計画',28,T['ink'],'lm')
    f.text(x0,660,'起点をそろえた。年次配分や実績の塗り分けはしていない。',28,T['ink'],'lt')
    f.text(x0,710,'単位：億ドル',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(720,145,1280,250,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1000,197,'2027年の開示',36,T['ink'],'mm',bold=True)
    f.line(1000,250,1000,295,T['ink'],3)
    f.line(200,295,1800,295,T['ink'],3)
    cols=[
        (80,'複数地域に展開','導入店舗数・対象市場'),
        (540,'比較可能な先行店データ','作業・提供時間'),
        (1000,'支援実行と内訳開示','NEXT向け資本支援額・当年見通し'),
        (1460,'既存店の内訳と展開状況を開示','客数・客単価と導入状況'),
    ]
    chip(f,1320,175,'条件と指標の組み合わせは筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    f.text(1320,230,'導入数・支援額の予想値は置かない',28,T['ink'],'lt')
    for x,cond,ind in cols:
        f.line(x+200,295,x+200,340,T['ink'],3)
        hatchbar(f,x,350,x+400,770,T['panel'],T['hatch'],edge=T['acc'],r=12)
        f.text(x+20,370,'条件',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(cond,28,360)):
            f.text(x+20,410+j*36,l,28,T['ink'],'lt',bold=True)
        f.text(x+20,530,'確認する指標',28,T['acc'],'lt',bold=True)
        for j,l in enumerate(f.wrap(ind,28,360)):
            f.text(x+20,570+j*36,l,28,T['ink'],'lt',bold=True)
        chip(f,x+20,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=800)
    return f
