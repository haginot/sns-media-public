from hx import *
SL='43-adp-zenbusiness'
BG='#EEF2F3'; INK='#1E2A32'; ADP='#2C5F73'; ZB='#B56A2A'; FOG='#D5DEE2'; GREY='#4E5A60'; PALE='#F5F8F8'
def deco(f):
    # formation-document raised-seal rings + payroll-stub perforation (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(24,1976,16):
        f.rect(x,4,x+4,14,fill=ADP)
        f.rect(x,1111,x+4,1121,fill=ADP)
    for cx,cy in ((50,56),(1950,56),(50,1070),(1950,1070)):
        f.circle(cx,cy,14,outline=ZB,width=3)
        f.circle(cx,cy,5,outline=ZB,width=2)
def stamp(f,x,y,s,col=ADP):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,col,3,8,6)
    f.text(x+14,y+22,s,28,col,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,122,'範囲の図示・一体の商品や利用経路ではない')
    # left: 法人設立 as newly added
    f.rect(70,200,640,620,fill=PALE)
    f.dashrect(70,200,640,620,ZB,4,10,7)
    f.hatch(76,206,634,614,'#E8D0B0',step=18,width=2)
    f.text(355,280,'法人設立',36,INK,'mm',bold=True)
    f.text(355,350,'取得で新たに加わる接点',28,ZB,'mm',bold=True)
    f.para(100,420,'小規模事業を始める起業家への支援。今回の取得で、ADPの小規模企業との接点が法人設立に広がる、という発表の整理。',28,510,INK,lh=1.3)
    # right trio: 保険 給与 人事, no arrows
    items=[
        (700,'保険','企業向け保険'),
        (1120,'給与','従業員への支払い・税務'),
        (1540,'人事','人事の実務'),
    ]
    for x,ttl,sub in items:
        f.rect(x,200,x+400,620,fill='#F7FBFC')
        f.rect(x,200,x+400,200+8,fill=ADP)
        f.text(x+200,340,ttl,36,INK,'mm',bold=True)
        f.para(x+24,400,sub,28,352,ADP,lh=1.3)
        # no arrows between
    # horizontal band 法令対応
    f.rect(70,670,1940,810,fill=ADP)
    f.text(1005,720,'法令対応（継続）',32,'#fff','mm',bold=True)
    f.text(1005,770,'発表で触れられた、既存の対応領域。時期はほかのサービスと重なり得る。',28,'#E8F0F2','mm')
    notes(f,D['notes'],70,840,28,1860,INK,lh=1.24)
    f.source('出典：ADPの2026年11月19日取得発表。',GREY,1080)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,122,'単位が異なる・合計や比は示さない')
    # two independent frames, no shared scale
    f.rect(90,210,940,780,fill=PALE)
    f.rect(90,210,940,218,fill=ADP)
    f.text(515,320,'ADP',36,ADP,'mm',bold=True)
    f.text(515,420,'小規模企業顧客',32,INK,'mm',bold=True)
    f.text(515,520,'98万社超',52,INK,'mm',bold=True)
    f.para(140,620,'給与、税務、保険、人事のニーズに対応する顧客。給与だけの契約数という記載はなく、集計基準日の記載もない。',28,750,INK,lh=1.28)
    f.rect(1060,210,1910,780,fill='#F8F3EB')
    f.rect(1060,210,1910,218,fill=ZB)
    f.text(1485,320,'ZenBusiness',36,ZB,'mm',bold=True)
    f.text(1485,420,'起業家への支援実績',32,INK,'mm',bold=True)
    f.text(1485,520,'100万人超',52,INK,'mm',bold=True)
    f.para(1110,620,'プラットフォームが小規模事業を始めるのを支援した起業家。期間や集計方法の詳細は示されていない。',28,750,INK,lh=1.28)
    notes(f,D['notes'],70,820,28,1860,INK,lh=1.24)
    f.source('出典：ADPの2026年11月19日取得発表。',GREY,1080)
    return f
