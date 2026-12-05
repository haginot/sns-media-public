from sk import *
SL='P03-trial-seiyu'
T=dict(bg='#F3F1EA',panel='#FFFdf8',ttl='#1A1E18',ink='#1A1E18',acc='#2F6A5A',hatch='#A3B8A8',r=12,edge='#D5D0C4')
def deco(f):
    # shopping-cart caster rings + handle bar (new world; not basket-weave / wire mesh)
    f.rect(0,0,2000,14,fill='#D8D4C8'); f.rect(40,4,1960,10,fill='#2F6A5A')
    for cx in (50,1950):
        f.circle(cx,1088,22,outline='#2F6A5A',width=4)
        f.circle(cx,1088,8,fill='#2F6A5A')
    f.line(80,1088,1920,1088,'#C8C4B8',3)
def fig1(D):
    f=new(SL,D,T,deco)
    f.text(70,160,'全店売上高の前年同期比（2027年6月期第1四半期）',30,T['ink'],'lt',bold=True)
    x0,x1,y,h=200,1600,280,140
    def X(v): return x0+(x1-x0)*v/6.9
    segs=[(0.7,'業態転換店\n約0.7ポイント','#5A7A6A'),(0.8,'新モデル改装店\n約0.8ポイント','#3A8A72'),(5.4,'通常店 約5.4ポイント',T['acc'])]
    x=x0
    for v,lab,c in segs:
        f.rect(x,y,X.__self__ if False else x+(x1-x0)*v/6.9,y+h,fill=c,outline=T['panel'],width=3)
        w=(x1-x0)*v/6.9
        if w>280:
            f.text(x+w/2,y+h/2,'通常店 約5.4ポイント',28,'#fff','mm',bold=True)
        x+=w
    f.text(x1+16,y+h/2,'6.9％増',40,T['ink'],'lm',bold=True)
    chip(f,x0,y+h+24,'業態転換店 約0.7ポイント',28,'#5A7A6A','#fff',padx=10,pady=5)
    chip(f,x0+420,y+h+24,'新モデル改装店 約0.8ポイント',28,'#3A8A72','#fff',padx=10,pady=5)
    f.line(x0,y+h+90,x1,y+h+90,T['ink'],2)
    for tv,lab in ((0,'0'),(0.7,'0.7'),(1.5,'1.5'),(6.9,'6.9')):
        xx=x0+(x1-x0)*tv/6.9; f.line(xx,y+h+90,xx,y+h+98,T['ink'],2); f.text(xx,y+h+106,lab,28,T['ink'],'mt')
    f.text(x1+8,y+h+106,'ポイント／％',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=620)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # fact node
    f.rect(80,280,520,520,fill=T['acc'],r=14)
    f.text(300,370,'2026年12月4日時点',28,'#F3F1EA','mm')
    f.text(300,430,'9店（実績）',40,'#fff','mm',bold=True)
    f.text(300,490,'ブランド全体',28,'#F3F1EA','mm')
    # three forecast branches
    cases=[
        (200,'11〜12店','期末までに2〜3店純増','開業実績からの計算'),
        (420,'13〜14店','期末までに4〜5店純増','11月時点の今期転換計画が進む場合'),
        (640,'15〜16店','期末までに6〜7店純増','開業実績からの計算'),
    ]
    for y,n,cond,src in cases:
        f.dash(520,400,760,y+70,T['acc'],3,10,8)
        hatchbar(f,760,y,1920,y+140,T['panel'],T['hatch'],edge=T['acc'])
        chip(f,780,y+16,'筆者予想',28,'#7A4A28','#fff',padx=10,pady=4)
        f.text(780,y+70,f'2027年6月期末 {n}',32,T['ink'],'lt',bold=True)
        f.text(780,y+110,f'{cond}（{src}）',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=820)
    return f
