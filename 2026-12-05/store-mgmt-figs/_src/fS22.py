from sk import *
SL='S22-target-conversational-ai'
T=dict(bg='#EFEDEA',panel='#FFFFFF',ink='#2A2A2A',ttl='#2A2A2A',acc='#A8343A')
R='#A8343A'; LR='#E3B5B7'; GY='#9A9590'; LG='#D6D2CC'
def deco(f):
    for x,y,w in ((1640,20,150),(1810,48,150)):
        f.rect(x,y,x+w,y+50,fill='#FFFFFF',outline=LG,width=3,r=24)
        for k in range(3): f.circle(x+w/2-30+k*30,y+25,6,fill=GY)
def bar100(f,y,segs,cols,lab):
    x=380; W=1500
    f.text(x-20,y+55,lab,30,T['ink'],'rm',bold=True)
    for (n,v),c in zip(segs,cols):
        w=W*v/100; f.rect(x,y,x+w,y+110,fill=c,outline='#fff',width=3)
        t=f'{n} {v}％'
        if w>420: f.text(x+w/2,y+55,t,32,'#fff' if c in (R,GY) else T['ink'],'mm',bold=True)
        else: f.text(x+w/2,y+130,t,28,T['ink'],'mt',bold=True)
        x+=w
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    bar100(f,190,D['r1'],[R,LR],'起点別')
    bar100(f,420,D['r2'],[GY,LG],'履行別')
    f.text(380,545,D['r2t'],28,T['ink'],'lt') if False else None
    f.text(380,570,'店舗が履行：'+D['r2t'],28,T['ink'],'lt')
    f.dash(380,660,1880,660,GY,3,12,8); f.dash(380,760,1880,760,GY,3,12,8); f.dash(380,660,380,760,GY,3,12,8); f.dash(1880,660,1880,760,GY,3,12,8)
    f.text(1130,710,D['ai'],34,GY,'mm',bold=True)
    f.text(380,800,D['calc'],28,T['ink'],'lt',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    z=760; s=26
    f.line(120,z,1100,z,T['ink'],3)
    for i,(n,v,t) in enumerate(D['b']):
        v=float(v); cx=260+i*330; w=40 if i==0 else 170
        f.rect(cx-w/2,z-v*s,cx+w/2,z,fill=LG if i==0 else (R if i==1 else GY))
        f.text(cx,z-v*s-10,t,40,T['ink'],'mb',bold=True); f.text(cx,z+14,n,28,T['ink'],'mt',bold=True)
    for i,(n,a,b) in enumerate(D['src']):
        y=220+i*210; f.rect(1160,y,1920,y+180,fill='#F6F4F1',r=12)
        f.text(1190,y+40,n,30,T['ink'],'lm',bold=True)
        f.text(1190,y+95,a,30,R if i==0 else T['ink'],'lm',bold=True); f.text(1190,y+145,'倍率：'+b+'（筆者計算）',28,T['ink'],'lm')
    chip(f,1160,660,'基準の実数・売上・注文件数は非開示',30,GY)
    foot(f,T,D['notes'],y=920)
    return f
