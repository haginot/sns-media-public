from sk import *
SL='S23-zensho-sukiya'
T=dict(bg='#F4EEE2',panel='#FFFDF8',ink='#1F1A17',ttl='#1F1A17',acc='#C0392B',edge='#D9CFBF',ew=2)
SH='#C0392B'; SM='#3A3330'; GRY='#A79C90'
def deco(f):
    f.circle(1900,64,40,outline=SH,width=6); f.text(1900,64,'牛',36,SH,'mm',bold=True)
    for x in range(0,2000,200): f.line(x,1100,x+120,1100,SM,4)
def ratio(f,D,cols,names,y0=200,lo=80,hi=125):
    f.rect(80,y0-30,110,y0-4,fill=cols[0]); x=120
    for n,c in zip(names,cols):
        f.rect(x-40,y0-30,x-10,y0-4,fill=c); f.text(x,y0-17,n,28,T['ink'],'lm'); x+=f.tw(n,28)+90
    z=y0+470; s=(z-y0-60)/(hi-100)
    Y=lambda v: z-(v-lo)*(z-y0-40)/(hi-lo)
    for v in [v for v in (80,90,100,110,120) if lo<=v<=hi]: f.line(140,Y(v),1900,Y(v),'#EAE2D4' if v!=100 else T['ink'],2 if v!=100 else 3); f.text(130,Y(v),f'{v}',28,T['ink'],'rm')
    g=D['g']; step=1760/len(g)
    for i,row in enumerate(g):
        cx=150+step*(i+.5)
        for k,v in enumerate(row[1:]):
            x=cx-3*42+k*86; f.rect(x,min(Y(v),Y(100)),x+76,max(Y(v),Y(100)),fill=cols[k])
            f.text(x+38,Y(v)-6 if v>=100 else Y(v)+6,f'{v}',28,T['ink'],'mb' if v>=100 else 'mt',bold=True)
        for j,l in enumerate(f.wrap(row[0],28,step-20)): f.text(cx-8,Y(lo)+14+j*36,l,28,T['ink'],'mt',bold=True)
    return Y(lo)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    yb=ratio(f,D,[SH,SM,GRY],['既存店売上高','客数','客単価'])
    f.text(80,yb+100,D['apr'],28,T['ink'],'lt',bold=True)
    f.text(1920,155,'前年比（％）、棒は100％からの上下',28,T['ink'],'rt')
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1380,900,'売上高と営業利益（億円）'); panel(f,T,1410,130,1960,900,'出店・退店')
    f.rect(80,200,110,226,fill=GRY); f.text(120,213,'売上高',28,T['ink'],'lm'); f.rect(240,200,270,226,fill=SH); f.text(280,213,'営業利益',28,T['ink'],'lm')
    z=680; s=0.12
    f.line(80,z,1340,z,T['ink'],3)
    for i,(n,sv,ov,st,ot,m) in enumerate(D['p']):
        cx=260+i*420
        f.rect(cx-150,z-sv*s,cx-10,z,fill=GRY if i else '#D1C8BC'); f.rect(cx+10,z-ov*s,cx+150,z,fill=SH if i else '#E3A49C')
        f.text(cx-80,z-sv*s-8,st.split('（')[0],28,T['ink'],'mb',bold=True); f.text(cx+80,z-ov*s-8,ot.split('（')[0],28,SH,'mb',bold=True)
        for j,l in enumerate(f.wrap(n,28,380)): f.text(cx,z+14+j*36,l,28,T['ink'],'mt',bold=True)
        chg=[x[x.find('（'):] for x in (st,ot) if '（' in x]
        if chg: f.text(cx,z+60,'前年比 売上'+chg[0]+'・営業利益'+chg[1],28,T['ink'],'mt') if False else (f.text(cx,z+56,'売上'+chg[0],28,T['ink'],'mt'),f.text(cx,z+92,'営業利益'+chg[1],28,T['ink'],'mt'))
        if m: chip(f,cx,z+140,'営業利益率 '+m,28,SM,anchor='m')
    zz=560; s2=1.7
    f.line(1440,zz,1930,zz,T['ink'],3)
    for i,(n,o,c,t) in enumerate(D['st']):
        cx=1560+i*250
        f.rect(cx-70,zz-o*s2,cx-5,zz,fill=SM); f.rect(cx+5,zz,cx+70,zz+c*s2,fill=SH)
        f.text(cx-38,zz-o*s2-6,f'+{o}',30,SM,'mb',bold=True); f.text(cx+38,zz+c*s2+6,f'−{c}',30,SH,'mt',bold=True)
        for j,l in enumerate(f.wrap(n,28,230)): f.text(cx,zz+180+j*36,l,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(t,28,230)): f.text(cx,zz+260+j*36,l,28,T['ink'],'mt')
    f.text(1440,215,'上＝出店、下＝退店',28,T['ink'],'lm')
    foot(f,T,D['notes'],y=925)
    return f
