from sk import *
SL='P37-ai-phone-restaurants'
T=dict(bg='#F4F1E8',panel='#F8F6EE',ttl='#1A2E2A',ink='#1A2E2A',acc='#2A6A4A',acc2='#3A5A6A',hatch='#D4D8C8',r=12,edge='#D0CBBE')
def deco(f):
    # hostess-stand pager charging slots + reservation-slip perforation (not yakiniku / nabe / keypad)
    for y in range(80,1040,70):
        f.rect(10,y,36,y+36,outline='#1A2E2A',width=2,r=3)
        f.rect(16,y+12,30,y+24,fill='#2A6A4A')
    for x in range(60,1960,22):
        f.circle(x,1112,3,fill='#1A2E2A')
def fig1(D):
    f=new(SL,D,T,deco)
    # left flow
    panel(f,T,80,145,980,820)
    f.text(100,165,'焼肉きんぐの電話窓口',30,T['ink'],'lt',bold=True)
    chip(f,100,210,'AI Shiftの発表',28,T['acc'],'#fff',padx=10,pady=4)
    steps=['客の電話','生成AIの電話窓口','順番待ち・予約・確認やキャンセル']
    ys=[300,470,640]
    for y,s in zip(ys,steps):
        f.rect(140,y,920,y+90,fill=T['panel'],outline=T['ink'],width=3,r=10)
        f.text(530,y+45,s,28,T['ink'],'mm',bold=True)
    f.arrow(530,390,530,470,T['ink'],3,14)
    f.arrow(530,560,530,640,T['ink'],3,14)
    f.text(140,760,'230店　／　月約15万件',30,T['ink'],'lt',bold=True)
    # right flow
    panel(f,T,1020,145,1920,820)
    f.text(1040,165,'ローソンの店内案内',30,T['ink'],'lt',bold=True)
    chip(f,1040,210,'ローソンの発表',28,T['acc2'],'#fff',padx=10,pady=4)
    steps2=['店内の客','モニター','遠隔オペレーターによる案内・セルフレジの説明']
    for y,s in zip(ys,steps2):
        f.rect(1080,y,1860,y+90,fill=T['panel'],outline=T['ink'],width=3,r=10)
        lines=f.wrap(s,28,740,bold=True)
        for j,l in enumerate(lines):
            f.text(1470,y+45+(j-(len(lines)-1)/2)*32,l,28,T['ink'],'mm',bold=True)
    f.arrow(1470,390,1470,470,T['ink'],3,14)
    f.arrow(1470,560,1470,640,T['ink'],3,14)
    f.text(1080,750,'104店（実証・2026年11月18日公表）',28,T['ink'],'lt',bold=True)
    f.text(1080,788,'115店（2026年11月25日時点の実施、11月30日公表）',28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=860)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    chip(f,80,145,'分岐は筆者予想（対象年は2027年）',28,T['acc'],'#fff',padx=12,pady=5)
    f.text(80,205,'電話応対（出発点：2026年2月9日の導入発表）',28,T['ink'],'lt',bold=True)
    hatchbar(f,80,245,980,500,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,270,'予約台帳への反映と引き継ぎが安定するなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('定型の予約電話へ展開する。',28,820)):
        f.text(110,340+j*34,l,28,T['ink'],'lt')
    chip(f,110,440,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1020,245,1920,500,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1050,270,'訂正の手間が増えるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('台帳を書き換えない案内に絞る。',28,820)):
        f.text(1050,340+j*34,l,28,T['ink'],'lt')
    chip(f,1050,440,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    f.text(80,530,'店内での対応（出発点：2026年11月30日の実施報告）',28,T['ink'],'lt',bold=True)
    hatchbar(f,80,570,980,830,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,595,'席や料理を現場で確認する必要があるなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('店頭で対応する。',28,820)):
        f.text(110,665+j*34,l,28,T['ink'],'lt')
    chip(f,110,770,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1020,570,1920,830,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1050,595,'遠隔側で案内が完結するなら',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('複数店で窓口を共有し得る。',28,820)):
        f.text(1050,665+j*34,l,28,T['ink'],'lt')
    chip(f,1050,770,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=860)
    return f
