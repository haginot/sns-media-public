from sk import *
SL='S47-lawson-avatar'
T=dict(bg='#E6E8EA',panel='#F6F8F9',ink='#1C2428',ttl='#1C2428',acc='#3A5A62',edge='#C8D0D4',ew=2)
TL='#3A5A62'; TN='#7A8A90'; PL='#6A5A70'
def deco(f):
    # remote-monitor bezels in the corners
    for x in (16,1910):
        f.rect(x,1048,x+74,1108,fill=None,outline=TL,width=3)
        f.rect(x+10,1060,x+64,1096,fill=None,outline=TL,width=1)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,80,165,D['ops'],28,TL,fg=T['panel'],anchor='l')
    z,top=700,250
    vmax=140
    Y=lambda v: z-v/vmax*(z-top)
    f.line(160,z,1500,z,T['ink'],3)
    n=3; step=1340/n; bw=100
    for i,(lab,v,txt,sub) in enumerate(D['bars']):
        cx=160+step*(i+.5)
        f.rect(cx-bw/2,Y(v),cx+bw/2,Y(0),fill=TL)
        f.text(cx,Y(v)-8,txt,32,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.95)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
        if sub:
            lines=['15道県・都府県','（宮城県を含まない）'] if '15道県' in sub else f.wrap(sub,28,step*0.9)
            for j,l in enumerate(lines):
                f.text(cx,z+16+64+j*32,l,28,T['ink'],'mt')
    # Miyagi 13 as dashed additional bar, not stacked as completed
    cx=1680
    f.dashrect(cx-50,Y(13),cx+50,Y(0),PL,3,10,8)
    f.hatch(cx-50,Y(13),cx+50,Y(0),'#D8D0D8',14,2)
    f.text(cx,Y(13)-8,'13店',32,PL,'mb',bold=True)
    name,_,note=D['miyagi']
    for j,l in enumerate(['宮城県 13店舗','（順次導入）']):
        f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    for j,l in enumerate(['11月18日4店、','11月28日9店。','11月28日の実施は未確認。','導入予定を含む']):
        f.text(cx,z+16+64+j*32,l,28,T['ink'],'mt')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,160,'いずれも会社の説明',28,TL,fg=T['panel'],anchor='m')
    n=3
    for i,(lab,a,b,c) in enumerate(D['cards']):
        x0=70+i*630
        f.rect(x0,210,x0+600,820,fill=T['panel'],outline=T['edge'],width=2)
        f.text(x0+300,250,lab,32,T['ink'],'mm',bold=True)
        y=320
        def lines_of(block):
            if '15％以上' in block and 'セルフレジ' in block:
                return ['セルフレジ利用率の向上','15％以上']
            if '5％以上' in block:
                return ['セルフレジ利用率の向上','5％以上','（アバター接客中の時間帯）']
            if '1.5時間' in block:
                return ['店舗従業員のレジ業務時間','1店舗あたり平均','約1.5時間以上削減']
            if '2〜3％' in block:
                return ['夕夜間の売上前年比は','未導入店舗より','2〜3％上回る']
            if '約50店舗' in block:
                return ['約50店舗の実績。','104店全体ではない']
            return f.wrap(block,28,540)
        for block in (a,b,c):
            if not block: continue
            ls=lines_of(block)
            for j,l in enumerate(ls):
                f.text(x0+30,y+j*36,l,28,T['ink'],'lm')
            y+=36*len(ls)+28
    foot(f,T,D['notes'],y=900)
    return f
