from sk import *
SL='P30-eu-ai-act-hr'
T=dict(bg='#EEF0F2',panel='#F6F7F8',ttl='#1A2C3A',ink='#1A2C3A',acc='#2A5E6A',hatch='#C9D4D8',r=12,edge='#C8D0D4')
def deco(f):
    # gazette column rules + article-number ticks (not EU stars / logos)
    f.rect(0,0,2000,14,fill='#1A2C3A')
    for x in (80,100,1880,1900):
        f.line(x,20,x,1100,'#C8D0D4',1)
    for x in range(40,1960,60):
        f.line(x,1110,x+20,1110,T['ink'],3)
def fig1(D):
    f=new(SL,D,T,deco)
    items=[
        ('2025年11月19日','欧州委員会の延期提案',True),
        ('2026年7月27日','改正規則の発効',True),
        ('2026年8月2日','旧適用日（当時の予定）',False),
        ('2027年12月2日','新適用日（附属書IIIの主要規定）',True),
    ]
    x0,x1,y=180,1820,280
    xs=[x0,x0+400,x0+800,x1]
    # even spacing
    n=4
    xs=[x0+i*(x1-x0)/(n-1) for i in range(n)]
    f.line(xs[0],y,xs[1],y,T['ink'],5)
    f.dash(xs[1],y,xs[2],y,T['acc'],4,12,8)
    f.line(xs[1],y,xs[3],y,T['ink'],5)  # this overwrites the dash - draw dash after? 
    # Better: solid from start to 発効, solid 発効 to 新適用, old date as open point off the main solid or on it.
    # I'll redraw properly in a cleaner way below after first build if needed.
    f.line(xs[0],y,xs[1],y,T['ink'],6)
    f.line(xs[1],y,xs[3],y,T['ink'],6)
    for i,(d,lab,solid) in enumerate(items):
        x=xs[i]
        if solid:
            f.circle(x,y,16,fill=T['acc'] if i else T['ink'])
        else:
            f.circle(x,y,18,fill=T['bg'])
            f.circle(x,y,16,outline=T['ink'],width=4)
        f.text(x,y-40,d,28,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,360)):
            f.text(x,y+40+j*36,l,28,T['ink'],'mt')
    # bracket 16 months between old and new
    f.line(xs[2],y+200,xs[3],y+200,T['acc'],3)
    f.line(xs[2],y+190,xs[2],y+200,T['acc'],3)
    f.line(xs[3],y+190,xs[3],y+200,T['acc'],3)
    f.text((xs[2]+xs[3])/2,y+220,'暦月差 16か月（筆者計算）',28,T['ink'],'mt',bold=True)
    f.text(80,680,'旧適用日は白抜きの点。発効と新適用は実線で結ぶ。点の間隔は見やすさのため均等で、発効と旧適用日の実日数は6日。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=760)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,1920,260,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'法令：附属書IIIの主要規定の適用日',28,T['ink'],'lt',bold=True)
    f.text(110,225,'2027年12月2日',36,T['ink'],'lt',bold=True)
    chip(f,80,285,'下段の企業対応は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,340,960,860,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,375,'民間企業で新たに導入する場合',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('監督・ログ・文書を調達時に確認する。',28,800)):
        f.text(110,440+j*36,l,28,T['ink'],'lt')
    chip(f,110,760,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,340,1920,860,T['panel'],T['hatch'],edge=T['acc'],r=12)
    lines=f.wrap('適用日前に市場投入済みまたは運用開始済みの高リスクAI',28,800)
    for j,l in enumerate(lines):
        f.text(1070,370+j*34,l,28,T['ink'],'lt',bold=True)
    f.text(1070,470,'適用日以降の設計上の重大な変更を確認',28,T['ink'],'lt',bold=True)
    f.text(1070,540,'変更なしなら、既存版を維持するケース',28,T['ink'],'lt')
    f.text(1070,590,'機能を追加するなら、適用関係を確認するケース',28,T['ink'],'lt')
    chip(f,1070,760,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=900)
    return f
