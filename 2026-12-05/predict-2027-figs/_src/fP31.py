from sk import *
SL='P31-us-ai-hiring-law'
T=dict(bg='#F2F0EB',panel='#F8F6F1',ttl='#1A3040',ink='#1A3040',acc='#2A6B5C',hatch='#D0D8D2',r=12,edge='#D4D0C8')
def deco(f):
    # deposition-binder screw posts + exhibit-sticker corners (not directory tabs)
    f.rect(0,0,28,1125,fill='#1A3040')
    for y in range(80,1060,90):
        f.circle(14,y,7,outline='#F2F0EB',width=2)
        f.circle(14,y,2,fill='#F2F0EB')
    for x in range(60,1940,120):
        f.rect(x,8,x+28,28,outline='#2A6B5C',width=2)
def fig1(D):
    f=new(SL,D,T,deco)
    # NYC row
    panel(f,T,80,150,1920,480,head='ニューヨーク市')
    f.text(120,230,'起点：対象ツールの使用日',28,T['ink'],'lt')
    boxes=[
        (120,280,700,450,'監査','バイアス監査','使用日から 1年以内'),
        (740,280,1320,450,'通知','市内在住者への利用通知','使用日から 少なくとも10営業日前'),
        (1360,280,1860,450,'利用','対象ツールの利用','監査と通知のあと'),
    ]
    for x0,y0,x1,y1,h,a,b in boxes:
        f.rect(x0,y0,x1,y1,fill=T['panel'],outline=T['ink'],width=3,r=10)
        f.text(x0+20,y0+24,h,28,T['ink'],'lt',bold=True)
        f.text(x0+20,y0+70,a,28,T['ink'],'lt')
        f.text(x0+20,y0+110,b,28,T['ink'],'lt',bold=True)
    panel(f,T,80,510,1920,860,head='コロラド州')
    boxes2=[
        (120,640,700,820,'重要な決定','対象技術が重要な決定に使われたあと','—'),
        (740,640,1320,820,'不利益時の説明','利用側が説明する期限','不利益な決定後 30日以内'),
        (1360,640,1860,820,'記録保存','最低3年','開発側：記録の作成日','利用側：重要な決定の日'),
    ]
    # handle 4 vs 3 fields - write manually
    f.rect(120,640,700,820,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(140,664,'重要な決定',28,T['ink'],'lt',bold=True)
    f.text(140,710,'対象技術が重要な決定に',28,T['ink'],'lt')
    f.text(140,750,'使われたあと',28,T['ink'],'lt')
    f.rect(740,640,1320,820,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(760,664,'不利益時の説明',28,T['ink'],'lt',bold=True)
    f.text(760,710,'利用側が説明する期限',28,T['ink'],'lt')
    f.text(760,760,'30日以内',28,T['ink'],'lt',bold=True)
    f.rect(1360,640,1860,820,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(1380,664,'記録保存',28,T['ink'],'lt',bold=True)
    f.text(1380,704,'最低3年',28,T['ink'],'lt',bold=True)
    f.text(1380,744,'開発側：記録の作成日',28,T['ink'],'lt')
    f.text(1380,784,'利用側：重要な決定の日',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    f.rect(80,145,1920,280,fill=T['panel'],outline=T['ink'],width=3,r=12)
    f.text(110,175,'起点：コロラド州SB26-189の主要条項の施行日',28,T['ink'],'lt',bold=True)
    f.text(110,230,'2027年1月1日',36,T['ink'],'lt',bold=True)
    chip(f,80,300,'分岐先は筆者予想',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,360,960,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,400,'買い手が契約前に文書を確認するなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('文書を提示できる業者が選ばれやすくなる。',28,800)):
        f.text(110,480+j*36,l,28,T['ink'],'lt')
    chip(f,110,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,360,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,400,'執行制限が続き、予算が執行見通しに連動するなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('追加機能の全店展開が後ずれし得る。',28,800)):
        f.text(1070,480+j*36,l,28,T['ink'],'lt')
    f.text(1070,580,'分岐条件の近く：コロラド連邦地裁命令 2026年4月27日',28,T['ink'],'lt')
    f.text(1070,625,'（執行着手の制限。判断日や執行再開日は矢印上に置いていない）',28,T['ink'],'lt')
    chip(f,1070,700,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
