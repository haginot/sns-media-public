from sk import *
SL='S29-home-depot-q2'
T=dict(bg='#E4D2B8',panel='#FFF9F0',ink='#2A2218',ttl='#2A2218',acc='#B05A28',edge='#D4C0A4',ew=2)
OR='#B05A28'; BR='#6A4A2A'; GY='#7A6A58'; GN='#6A7A58'
def deco(f):
    # lumber end-grain stack along the bottom
    cols=['#C4A070','#A87848','#D2B48A','#8A5A32','#B89060']
    x=0
    while x<2000:
        w=36+((x//36)%3)*8; f.rect(x,1088,x+w-2,1125,fill=cols[(x//36)%5],outline='#6A4A2A',width=2); x+=w
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,175,1240,870); panel(f,T,1270,175,1960,870,D['reflab'])
    cols=[OR,BR,GY]
    x=80
    for n,c in zip(D['names'],cols):
        f.rect(x,200,x+30,226,fill=c); f.text(x+40,213,n,28,T['ink'],'lm'); x+=200
    def chart(f,rows,x0,x1,z=680,hi=3.8):
        s=(z-300)/hi; Y=lambda v: z-v*s
        f.line(x0,z,x1,z,T['ink'],3)
        n=len(rows); step=(x1-x0)/n
        for i,row in enumerate(rows):
            name=row[0]; vals=row[1:4]; cx=x0+step*(i+.5)
            for k,(v,c) in enumerate(zip(vals,cols)):
                x=cx-110+k*80
                f.rect(x,min(Y(v),z),x+64,max(Y(v),z),fill=c)
                if v>=0:
                    f.text(x+32,Y(v)-8,sign(v),28,T['ink'],'mb',bold=True)
                else:
                    f.text(x+70,(z+Y(v))/2,sign(v),28,T['ink'],'lm',bold=True)
            for j,l in enumerate(name.split('\n')):
                f.text(cx,z+155+j*34,l,28,T['ink'],'mt',bold=True)
        return Y
    chart(f,D['g'],80,1200)
    chart(f,D['ref'],1320,1920)
    foot(f,T,D['notes'],y=910)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,175,1960,860)
    f.rect(80,195,110,221,fill=OR); f.text(120,208,D['uslab'],28,T['ink'],'lm')
    f.rect(520,195,550,221,fill=GN); f.text(560,208,D['cmlab'],28,T['ink'],'lm')
    z=780; s=0.18
    f.line(200,z,1800,z,T['ink'],3)
    for i,(name,us,cm,tot,note) in enumerate(D['bars']):
        cx=550+i*700
        y_top=z-(us+cm)*s; y_mid=z-cm*s
        f.rect(cx-120,y_top,cx+120,y_mid,fill=OR)
        f.rect(cx-120,y_mid,cx+120,z,fill=GN)
        f.text(cx,y_top-14,f'{tot:,}店',36,T['ink'],'mb',bold=True)
        f.text(cx,(y_top+y_mid)/2,f'米国 {us:,}',30,'#FFF9F0','mm',bold=True)
        f.text(cx,(y_mid+z)/2,f"{cm:,}店（{D['pct'][i]}）",28,'#FFF9F0','mm',bold=True)
        f.text(cx,z+18,name,30,T['ink'],'mt',bold=True)
        chip(f,cx,245,note,28,OR,fg='#FFF9F0',anchor='m')
    foot(f,T,[D['srs']]+D['notes'],y=900)
    return f
