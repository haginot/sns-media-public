from sk import *
SL='S12-sysco-jetro'
T=dict(bg='#1F3A5F',panel='#F3F6FA',ink='#14243A',ttl='#F3F6FA',acc='#E07B1E')
O='#E07B1E'; B='#4F7CB0'
def deco(f):
    for x in range(0,2000,60): f.poly([(x,1080),(x+30,1080),(x+60,1125),(x+30,1125)],fill='#F2C230')
    f.rect(0,1070,2000,1080,fill='#14243A')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,830)
    f.rect(80,170,110,196,fill=O); f.text(120,183,'Jetro（倉庫型店舗）',28,T['ink'],'lm'); f.rect(460,170,490,196,fill=B); f.text(500,183,'Sysco（配送型）',28,T['ink'],'lm')
    for g,(name,vals,txt,src) in enumerate(D['g']):
        x0=100+g*940; f.text(x0+420,250,name,32,T['ink'],'mm',bold=True)
        z=650; m=max(vals)
        for k,v in enumerate(vals):
            cx=x0+220+k*400; h=330*v/m
            f.rect(cx-110,z-h,cx+110,z,fill=O if k==0 else B)
            f.text(cx,z-h-10,txt[k],36,T['ink'],'mb',bold=True)
            for j,l in enumerate(f.wrap(src[k],28,380)): f.text(cx,z+14+j*36,l,28,T['ink'],'mt')
        f.line(x0+40,z,x0+840,z,T['ink'],3)
    f.rect(40,850,1960,900,fill='#E9EEF5',r=8)
    f.text(70,875,'　／　'.join(D['per'])+'（筆者計算）',28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,880)
    chip(f,80,160,D['deal'],28,T['ink'])
    xs=timeline(f,T,200,1790,460,D['tl'],lw=250,open_last=True)
    f.text(xs[-1],520+2*38,'',28,T['ink'])
    chip(f,xs[-1],640,D['badge'],34,O,anchor='m')
    foot(f,T,D['notes'])
    return f
