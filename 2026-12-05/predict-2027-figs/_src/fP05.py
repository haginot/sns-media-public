from sk import *
SL='P05-ichibanya-kkr'
T=dict(bg='#F6EFE4',panel='#FBF6EE',ttl='#2A1C12',ink='#2A1C12',acc='#C47A2A',hatch='#D8C4A0',r=12,edge='#E0D2BE')
def deco(f):
    # curry-plate concentric rings + ladle rest (new world; not filing boxes / steamer)
    for cx,cy in ((60,80),(1940,80),(60,1050),(1940,1050)):
        for r in (28,18,8):
            f.circle(cx,cy,r,outline='#C47A2A',width=2)
    f.rect(0,1110,2000,1125,fill='#E8DCC8')
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(70,155,'国内既存店・2026年11月の前年同月比（積み上げではない）',30,T['ink'],'lt',bold=True)
    xmid,y0,h,gap=1000,230,100,50
    # scale -10 to +8
    lo,hi=-10,8
    def X(v): return xmid+(800)*v/(hi-0) if v>=0 else xmid+(800)*v/(0-lo)  # wait uneven
    # use symmetric visual? data is -8.2 to +4.7. Use -10 to +10 same px.
    def X(v): return xmid + 80*v
    f.line(X(-10),220,X(8),220,T['ink'],2)
    f.line(xmid,220,xmid,230+3*(h+gap)-gap+20,T['ink'],3)
    for t in (-10,0,5,8):
        f.line(X(t),220,X(t),228,T['ink'],2)
        f.text(X(t),206, f'{t:g}',28,T['ink'],'mb')
    f.text(X(8)+12,206,'％',28,T['ink'],'lb')
    rows=[('既存店売上高',-3.9,'3.9％減','#8A4A32'),
          ('既存店客数',-8.2,'8.2％減','#6A3030'),
          ('既存店客単価',4.7,'4.7％増',T['acc'])]
    y=240
    for name,v,lab,c in rows:
        y1=y+h
        if v<0:
            f.rect(X(v),y,xmid,y1,fill=c)
            f.text(X(v)-16,y+h/2,lab,32,T['ink'],'rm',bold=True)
            f.text(xmid+16,y+h/2,name,30,T['ink'],'lm',bold=True)
        else:
            f.rect(xmid,y,X(v),y1,fill=c)
            f.text(X(v)+16,y+h/2,lab,32,T['ink'],'lm',bold=True)
            f.text(xmid-16,y+h/2,name,30,T['ink'],'rm',bold=True)
        y+=h+gap
    foot(f,T,D['notes'],y=760)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # vertical flow
    f.rect(80,150,1100,250,fill=T['panel'],outline=T['acc'],width=3,r=10)
    f.text(90,175,'開始の目途 2027年1月下旬（予定）',30,T['ink'],'lt',bold=True)
    f.text(90,215,'前提条件の充足または放棄後、10営業日以内で合意した開始日まで',28,T['ink'],'lt')
    # side branch delay
    f.dash(1100,200,1280,200,T['acc'],3,8,6)
    hatchbar(f,1280,155,1920,260,T['panel'],T['hatch'],edge='#7A4A28')
    chip(f,1300,165,'筆者予想',28,'#7A4A28','#fff',padx=8,pady=4)
    f.text(1300,215,'手続が長引けば',28,T['ink'],'lt')
    f.text(1300,245,'開始時期の見直し',30,T['ink'],'lt',bold=True)
    # lower
    f.rect(80,300,1100,430,fill=T['panel'],outline=T['ink'],width=3,r=10)
    f.text(90,330,'買付予定数の下限 11,031,677株',32,T['ink'],'lt',bold=True)
    f.text(90,380,'応募が下限に達するか',28,T['ink'],'lt')
    f.dash(1100,365,1280,365,T['ink'],3,8,6)
    f.rect(1280,310,1920,430,fill=T['panel'],outline='#6A3030',width=3,r=10)
    f.text(1300,355,'下限未達',28,'#6A3030','lt',bold=True)
    f.text(1300,395,'買付けなし',32,T['ink'],'lt',bold=True)
    f.rect(80,480,1100,620,fill=T['panel'],outline=T['acc'],width=3,r=10)
    f.text(90,510,'臨時株主総会 2027年4月中旬頃（開催予定）',30,T['ink'],'lt',bold=True)
    f.text(90,555,'1月下旬までに開始できた場合',28,T['ink'],'lt')
    f.dash(1100,550,1280,550,T['ink'],3,8,6)
    f.rect(1280,490,1920,620,fill=T['panel'],outline='#6A3030',width=3,r=10)
    f.text(1300,535,'総会で否決',28,'#6A3030','lt',bold=True)
    f.text(1300,575,'追加取得の方針',32,T['ink'],'lt',bold=True)
    f.rect(80,670,1100,800,fill=T['acc'],r=10)
    f.text(90,710,'株式併合 2027年5月中旬（予定）',30,'#fff','lt',bold=True)
    f.text(90,755,'承認された枝の先：上場廃止となる予定',28,'#F6EFE4','lt')
    foot(f,T,D['notes'],y=840)
    return f
