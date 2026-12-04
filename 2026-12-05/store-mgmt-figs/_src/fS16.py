from sk import *
SL='S16-yakiniku-king-ai-phone'
T=dict(bg='#1A1615',panel='#F7EFE6',ink='#241C19',ttl='#F7EFE6',acc='#C8322A')
EMB='#C8322A'; AMB='#E39B3A'; GR='#6E6460'
def deco(f):
    cx,cy=1880,1040
    for r in (60,44,28): f.circle(cx,cy,r,outline='#4A3E3A',width=5)
    f.line(cx-60,cy,cx+60,cy,'#4A3E3A',5); f.line(cx,cy-60,cx,cy+60,'#4A3E3A',5)
    f.text(60,1080,'※230店舗・月約15万件の出典はベンダー（AI Shift）発表',28,'#BFB3AA','lm')
def handset(f,x,y,c):
    f.rect(x-40,y-14,x+40,y+14,fill=c,r=12); f.rect(x-48,y-30,x-24,y+30,fill=c,r=8); f.rect(x+24,y-30,x+48,y+30,fill=c,r=8)
def fig1(D):
    f=new(SL,D,T,deco)
    for k,(x0,x1,lst,c) in enumerate(((40,940,D['before'],GR),(1060,1960,D['after'],EMB))):
        panel(f,T,x0,130,x1,640); f.rect(x0,130,x1,220,fill=c,r=14); f.rect(x0,190,x1,220,fill=c)
        f.text((x0+x1)/2,175,lst[0],38,'#fff','mm',bold=True)
        handset(f,x0+100,290,c); f.text(x0+170,290,lst[1],36,T['ink'],'lm',bold=True)
        for j,l in enumerate(lst[2:]): f.text(x0+80,390+j*70,'・'+l,32,T['ink'],'lm')
    f.arrow(960,385,1040,385,AMB,8,24)
    for i,(v,s) in enumerate(D['nums']):
        x0=40+i*970; panel(f,T,x0,670,x0+950,860)
        f.text(x0+475,735,v,56,EMB,'mm',bold=True); f.text(x0+475,815,s,28,T['ink'],'mm')
    f.text(60,895,D['calc'],28,T['ttl'],'lt',bold=True)
    notes(f,D['notes'],60,945,28,1700,T['ttl'],lh=1.3)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1380,960); panel(f,T,1410,130,1960,960)
    f.rect(80,170,110,196,fill=EMB); f.text(120,183,'直営',28,T['ink'],'lm'); f.rect(230,170,260,196,fill=AMB); f.text(270,183,'FC',28,T['ink'],'lm')
    z=800; s=1.45
    f.line(80,z,1340,z,T['ink'],3)
    for i,(n,a,b,t) in enumerate(D['bars']):
        cx=280+i*420
        f.rect(cx-120,z-a*s,cx+120,z,fill=EMB); f.rect(cx-120,z-(a+b)*s,cx+120,z-a*s,fill=AMB)
        f.text(cx,z-a*s/2,f'直営{a}',32,'#fff','mm',bold=True); f.text(cx,z-(a+b/2)*s,f'FC{b}',32,T['ink'],'mm',bold=True)
        f.text(cx,z-(a+b)*s-10,f'{t}店',38,T['ink'],'mb',bold=True); f.text(cx,z+14,n,30,T['ink'],'mt',bold=True)
    sd=D['side']
    f.text(1685,200,sd[0],30,T['ink'],'mm',bold=True)
    f.rect(1460,250,1910,450,fill='#FFFFFF',outline=EMB,width=4,r=12); f.text(1685,350,sd[1],44,EMB,'mm',bold=True)
    for j,l in enumerate(f.wrap(sd[2],30,460)): f.text(1450,500+j*42,l,30,T['ink'],'lt',bold=True)
    notes(f,D['notes'],1450,650,28,470,T['ink'],lh=1.3)
    return f
