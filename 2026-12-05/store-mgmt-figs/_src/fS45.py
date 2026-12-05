from sk import *
SL='S45-bestbuy-q3'
T=dict(bg='#E6E8EC',panel='#F7F8FB',ink='#1C242C',ttl='#1C242C',acc='#3A4A6A',edge='#C8CCD4',ew=2)
NV='#3A4A6A'; GD='#C4A35A'; TN='#6A7A8A'
def deco(f):
    # spec-sheet hairline grid in the margins
    for x in range(16,80,16):
        f.line(x,40,x,1080,'#C8CCD4',1)
    for x in range(1920,1990,16):
        f.line(x,40,x,1080,'#C8CCD4',1)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    f.rect(80,155,106,179,fill=GD); f.text(116,167,'オンライン',28,T['ink'],'lm')
    f.rect(320,155,346,179,fill=NV); f.text(356,167,'オンライン以外',28,T['ink'],'lm')
    chip(f,700,167,D['ratio'],28,GD,fg=T['ink'],anchor='l')
    chip(f,1180,167,D['comps'],28,NV,fg=T['panel'],anchor='l')
    z,top=720,250
    vmax=10500
    Y=lambda v: z-v/vmax*(z-top)
    f.line(120,z,1200,z,T['ink'],3)
    n=2; step=1080/n; bw=140
    for i,yr in enumerate(D['yrs']):
        cx=120+step*(i+.5)
        a,b=D['off'][i],D['on'][i]
        # オンライン以外 at base, オンライン on top
        f.rect(cx-bw/2,Y(a),cx+bw/2,Y(0),fill=NV)
        f.rect(cx-bw/2,Y(a+b),cx+bw/2,Y(a),fill=GD)
        f.text(cx,Y(a/2),f'{a:,}',28,T['panel'],'mm',bold=True)
        f.text(cx,Y(a+b/2),f'{b:,}',28,T['ink'],'mm',bold=True)
        f.text(cx,Y(a+b)-12,f"{D['tot'][i]:,}",36,T['ink'],'mb',bold=True)
        f.text(cx,z+16,yr,30,T['ink'],'mt',bold=True)
    f.text(1320,250,'増加額（百万ドル、筆者計算）',30,T['ink'],'lm',bold=True)
    for i,(name,amt,share) in enumerate(D['delta']):
        y=310+i*90
        f.text(1320,y,name,28,T['ink'],'lm',bold=True)
        f.text(1320,y+36,amt+(f'（{share}）' if share else ''),32,GD if i==0 else (NV if i==1 else T['ink']),'lm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,1000,860,head='米国')
    panel(f,T,1040,125,1960,860,head='国際（カナダ）')
    f.rect(70,200,96,224,fill=TN); f.text(106,212,'前年',28,T['ink'],'lm')
    f.rect(230,200,256,224,fill=NV); f.text(266,212,'今年',28,T['ink'],'lm')
    chip(f,1080,212,D['chg'],28,NV,fg=T['panel'],anchor='l')
    def rows(x0,x1,items,tot,tlab):
        y=260
        vmax=max(v for _,a,b in items for v in (a,b))+20
        w=x1-x0-360
        for name,a,b in items:
            f.text(x0+20,y+20,name,28,T['ink'],'lm',bold=True)
            f.rect(x0+280,y,x0+280+w*a/vmax,y+28,fill=TN)
            f.text(x0+280+w*a/vmax+8,y+14,str(a),28,T['ink'],'lm',bold=True)
            f.rect(x0+280,y+36,x0+280+w*b/vmax,y+64,fill=NV)
            f.text(x0+280+w*b/vmax+8,y+50,str(b),28,T['ink'],'lm',bold=True)
            y+=110
        f.text(x0+20,y+10,tlab,30,T['ink'],'lm',bold=True)
        f.text(x0+20,y+50,f'{tot[0]} → {tot[1]}',32,NV,'lm',bold=True)
    rows(40,1000,D['us'],D['ustot'],'米国合計')
    rows(1040,1960,D['ca'],D['catot'],'国際合計')
    foot(f,T,D['notes'],y=900)
    return f
