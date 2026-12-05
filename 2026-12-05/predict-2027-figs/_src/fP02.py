from sk import *
SL='P02-seven-na-closures'
T=dict(bg='#F4F6F8',panel='#FFFFFF',ttl='#102033',ink='#152033',acc='#1A5F6B',hatch='#8AA8B0',r=12,edge='#D0D5DA')
def deco(f):
    # pump-island curb + gallon-totalizer ticks (new world; not 7-Eleven stripe)
    f.rect(0,1095,2000,1125,fill='#D9DEE3')
    f.rect(0,1104,2000,1112,fill='#1A5F6B')
    for x in (40,1960):
        f.rect(x-18,40,x+18,90,fill='#E8ECF0',outline='#1A5F6B',width=2,r=4)
        f.line(x-8,50,x+8,50,'#1A5F6B',2)
        f.line(x-8,65,x+8,65,'#1A5F6B',2)
        f.line(x-8,80,x+8,80,'#1A5F6B',2)
def fig1(D):
    f=new(SL,D,T,deco)
    x0,x1=480,1500
    def X(v): return x0+(x1-x0)*v/645.0
    # open
    f.text(70,170,'出店',34,T['ink'],'lt',bold=True)
    y=230
    f.rect(x0,y,X(69),y+90,fill=T['acc'])
    hatchbar(f,X(69),y,X(205),y+90,'#E4EEF0',T['hatch'],edge=T['acc'])
    f.text(x0-12,y+30,'上期実績 69店',28,T['acc'],'rm',bold=True)
    f.text(X(205)+16,y+30,'残り 136店（筆者計算）',28,T['ink'],'lm',bold=True)
    f.text(X(205)+16,y+64,'通期会社予想 205店',30,T['ink'],'lm',bold=True)
    # close
    f.text(70,380,'閉店',34,T['ink'],'lt',bold=True)
    y=430
    f.rect(x0,y,X(290),y+90,fill='#3A4A58')
    hatchbar(f,X(290),y,X(645),y+90,'#E8E4DC',T['hatch'],edge='#3A4A58')
    f.text((x0+X(290))/2,y+45,'上期実績 290店',28,'#fff','mm',bold=True)
    f.text((X(290)+X(645))/2,y+32,'残り 355店',28,T['ink'],'mm',bold=True)
    f.text((X(290)+X(645))/2,y+64,'会社予想までの残り（筆者計算）',28,T['ink'],'mm')
    f.text(X(645)+16,y+45,'通期会社予想 645店',30,T['ink'],'lm',bold=True)
    # same scale note
    f.text(x0,640,'同一目盛（店）。通期会社予想を棒の末端に置く',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=700)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # two paths to same end
    panel(f,T,70,160,960,620)
    f.text(100,200,'出店・閉店ともに会社予想どおり',30,T['ink'],'lt',bold=True)
    f.text(100,260,'出店 205店（会社予想）',30,T['acc'],'lt',bold=True)
    f.text(100,310,'閉店 645店（会社予想）',30,'#3A4A58','lt',bold=True)
    f.text(100,380,'純減 440店（会社予想）',32,T['ink'],'lt',bold=True)
    panel(f,T,1040,160,1930,620)
    f.text(1070,200,'出店・閉店ともに同じ件数だけ未達なら',30,T['ink'],'lt',bold=True)
    chip(f,1070,250,'筆者予想',28,'#7A4A28','#fff',padx=12,pady=5)
    f.text(1070,320,'出店も同じ件数だけ減る',28,T['ink'],'lt',bold=True)
    f.text(1070,370,'閉店も同じ件数だけ減る',28,T['ink'],'lt',bold=True)
    f.text(1070,440,'差し引きの純減は会社予想と同じになり得る',28,T['ink'],'lt')
    # converge
    f.rect(500,680,1500,820,fill=T['panel'],outline=T['acc'],width=3,r=12)
    f.text(1000,730,'合流：期末小売店舗数予想 12,272店',32,T['ink'],'mm',bold=True)
    f.text(1000,780,'（純減幅 440店・同じ集計範囲）',28,T['ink'],'mm')
    f.line(515,620,700,680,T['acc'],3); f.line(1485,620,1300,680,T['acc'],3)
    foot(f,T,D['notes'],y=860)
    return f
