from sk import *
SL='P25-shakaihoken-2027'
T=dict(bg='#F0F2F3',panel='#F7F8F9',ttl='#1A3040',ink='#1A3040',acc='#2A6A7A',hatch='#C9D6DC',r=12,edge='#C8D0D4')
def deco(f):
    # time-clock punch holes + shift-slot rails (not ledger holes)
    f.rect(0,0,2000,14,fill='#1A3040')
    for x in range(40,1960,55):
        f.circle(x,32,5,fill='#2A6A7A')
    for y in (1108,1118):
        f.line(0,y,2000,y,'#C8D0D4',2)
def fig1(D):
    f=new(SL,D,T,deco)
    # two dated events
    f.rect(80,145,960,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'2026年10月1日',30,T['ink'],'lt',bold=True)
    f.text(110,225,'賃金要件 月8.8万円を撤廃',28,T['ink'],'lt')
    f.rect(1040,145,1920,300,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1070,175,'2027年10月1日',30,T['ink'],'lt',bold=True)
    f.text(1070,225,'規模要件の最初の縮小',28,T['ink'],'lt')
    f.text(1070,265,'51人以上 → 36人以上（被保険者数）',28,T['ink'],'lt')
    f.line(1000,300,1000,330,T['ink'],3)
    # flow
    f.rect(80,340,960,780,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,370,'規模判定（企業）',30,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('同一法人番号の適用事業所を合算する。判定対象は厚生年金の被保険者数。',28,800)):
        f.text(110,430+j*36,l,28,T['ink'],'lt')
    f.text(110,540,'2027年10月1日から 36人以上',28,T['ink'],'lt',bold=True)
    f.rect(1040,340,1920,780,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(1070,370,'加入判定（個人）',30,T['ink'],'lt',bold=True)
    f.text(1070,430,'週20時間以上（所定労働時間）',28,T['ink'],'lt')
    f.text(1070,475,'通常の労働者の4分の3未満',28,T['ink'],'lt')
    f.text(1070,520,'（所定労働時間または所定労働日数）',28,T['ink'],'lt')
    f.text(1070,590,'原則として学生以外・雇用期間などの条件あり',28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=820)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,1920,250,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'所定労働時間の基準 週20時間',28,T['ink'],'lt',bold=True)
    f.text(110,215,'分岐は筆者予想。金額は筆者計算（東京・2026年度料率による例）。実際の支払額は加入先・料率・標準報酬月額などで変わる。',28,T['ink'],'lt')
    chip(f,80,270,'各枝は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,320,1100,860,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,350,'新規加入者が勤務を維持する場合',28,T['ink'],'lt',bold=True)
    f.text(110,400,'計算例：40歳未満、標準報酬月額11万円',28,T['ink'],'lt')
    f.text(110,445,'会社負担 月16,005円／人（筆者計算）',28,T['ink'],'lt',bold=True)
    f.text(110,490,'厚生年金保険料率 18.3％　子ども・子育て拠出金率 0.36％',28,T['ink'],'lt')
    f.text(110,545,'新規加入8人の場合（筆者計算）',28,T['ink'],'lt',bold=True)
    f.text(110,590,'月 128,040円　／　3か月 384,120円　／　12か月換算 1,536,480円',28,T['ink'],'lt')
    f.text(110,645,'立替分は3か月後に保険料額から差し引く',28,T['ink'],'lt')
    f.text(110,690,'（適用事業所が申し出た場合）',28,T['ink'],'lt')
    chip(f,110,780,'筆者予想・筆者計算',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1160,320,1920,860,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1190,350,'契約時間の調整が可能な場合',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('週20時間をまたぐ働き方の見直しが検討され得る。会社負担の試算は、勤務を維持する枝に置いている。',28,700)):
        f.text(1190,420+j*36,l,28,T['ink'],'lt')
    chip(f,1190,780,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=900)
    return f
