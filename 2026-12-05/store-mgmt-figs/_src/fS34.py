from sk import *
SL='S34-lowes-q3'
T=dict(bg='#E8E6DF',panel='#FFFEF8',ink='#243038',ttl='#243038',acc='#3A5A6A',edge='#D0CCC2',ew=2)
NV='#3A5A6A'; GD='#C4A35A'; RS='#6A5A70'; DN='#8A3A3A'; UP='#3D6A5A'
def deco(f):
    # paint swatch chips in the outer corners, clear of title and notes
    cols=['#3A5A6A','#6A8A7A','#C4A35A','#8A6A52','#D8D0C0']
    for i,c in enumerate(cols):
        f.rect(8,1048+i*14,52,1048+i*14+12,fill=c,outline='#5A5448',width=1)
        f.rect(1948,1048+i*14,1992,1048+i*14+12,fill=c,outline='#5A5448',width=1)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,120,980,860); panel(f,T,1020,120,1960,860)
    f.text(80,150,'第3四半期の既存店',30,T['ink'],'lm',bold=True)
    chip(f,80,200,D['ticket'],28,NV,fg=T['panel'],anchor='l')
    chip(f,80,250,D['prior'],28,GD,fg=T['ink'],anchor='l')
    chip(f,80,300,D['online'],28,UP,fg=T['panel'],anchor='l')
    vals=[b[1] for b in D['bars']]; labs=[b[0] for b in D['bars']]
    cols=[DN if v<0 else UP if i!=2 else NV for i,v in enumerate(vals)]
    vl=[sign(v) for v in vals]
    lo,hi=-3,5
    z,top=760,360
    Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
    f.line(80,Y(0),940,Y(0),T['ink'],3)
    for t in (-2,0,2,4):
        if t: f.dash(80,Y(t),940,Y(t),'#E0DCD4',2,8,6)
        f.text(70,Y(t),str(t),28,T['ink'],'rm')
    n=3; step=860/n; bw=70
    for i,(lab,v,c,t) in enumerate(zip(labs,vals,cols,vl)):
        cx=80+step*(i+.5)
        f.rect(cx-bw/2,Y(v) if v>0 else Y(0),cx+bw/2,Y(0) if v>0 else Y(v),fill=c)
        if v>=0: f.text(cx,Y(v)-8,t,32,T['ink'],'mb',bold=True)
        else: f.text(cx,Y(v)+8,t,32,T['ink'],'mt',bold=True)
        f.text(cx,z+16,lab,28,T['ink'],'mt',bold=True)
    f.text(1060,150,'既存店売上＝オンラインの寄与＋残り',30,T['ink'],'lm',bold=True)
    f.text(1060,190,'残りは筆者計算。店舗だけの売上ではない',28,T['ink'],'lm')
    x=1060
    for name,c in zip(D['sleg'],[GD,RS]):
        f.rect(x,220,x+26,244,fill=c); f.text(x+36,232,name,28,T['ink'],'lm'); x+=340
    lo,hi=-2.0,3.2
    z,top=740,280
    Y=lambda v: z-(v-lo)/(hi-lo)*(z-top)
    f.line(1060,Y(0),1920,Y(0),T['ink'],3)
    for t in (-1,0,1,2):
        if t: f.dash(1060,Y(t),1920,Y(t),'#E0DCD4',2,8,6)
        f.text(1050,Y(t),str(t),28,T['ink'],'rm')
    n=len(D['stack']); step=860/n; bw=90
    for i,(lab,comp,e,r) in enumerate(D['stack']):
        cx=1060+step*(i+.5)
        # ecom from 0 up, rem from 0 (usually down)
        f.rect(cx-bw/2,Y(e),cx+bw/2,Y(0),fill=GD)
        f.text(cx,Y(e)-8,f'寄与 {e:.2f}',28,T['ink'],'mb',bold=True)
        rtxt=f'{r:+.2f}'.replace('+','＋').replace('-','−')
        if r>=0:
            f.rect(cx-bw/2,Y(r),cx+bw/2,Y(0),fill=RS)
            f.text(cx+bw/2+6,Y(r),rtxt,28,RS,'lm',bold=True)
        else:
            f.rect(cx-bw/2,Y(0),cx+bw/2,Y(r),fill=RS)
            f.text(cx,Y(r)+8,rtxt,28,RS,'mt',bold=True)
        f.text(cx,Y(comp), '◆', 28, NV, 'mm')
        f.text(cx,z+16,lab,28,T['ink'],'mt',bold=True)
        f.text(cx,z+50,f'既存店 {sign(comp)}',28,NV,'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    x=80
    for name,c in zip(['小売の住宅改装事業','その他'],[NV,GD]):
        f.rect(x,155,x+28,179,fill=c); f.text(x+38,167,name,28,T['ink'],'lm'); x+=420
    chip(f,1500,167,'増加額の内訳は筆者計算',28,RS,fg=T['panel'],anchor='m')
    z,top=720,230
    vmax=24000
    Y=lambda v: z-v/vmax*(z-top)
    f.line(200,z,1200,z,T['ink'],3)
    n=2; step=1000/n; bw=160
    for i,yr in enumerate(D['yrs']):
        cx=200+step*(i+.5)
        a,b=D['retail'][i],D['other'][i]
        f.rect(cx-bw/2,Y(a),cx+bw/2,Y(0),fill=NV)
        f.rect(cx-bw/2,Y(a+b),cx+bw/2,Y(a),fill=GD)
        f.text(cx,Y(a/2),f'{a:,}',28,T['panel'],'mm',bold=True)
        # 「その他」は薄い帯になりやすいので、数は帯の右に置く
        if (Y(a)-Y(a+b))<40:
            f.text(cx+bw/2+10,(Y(a)+Y(a+b))/2,f'{b:,}',28,T['ink'],'lm',bold=True)
        else:
            f.text(cx,Y(a+b/2),f'{b:,}',28,T['ink'],'mm',bold=True)
        f.text(cx,Y(a+b)-12,f"{D['tot'][i]:,}",36,T['ink'],'mb',bold=True)
        f.text(cx,z+16,yr,30,T['ink'],'mt',bold=True)
    # deltas
    yy=250
    f.text(1320,220,'増加額（百万ドル）',30,T['ink'],'lm',bold=True)
    for i,(name,amt,share) in enumerate(D['delta']):
        y=270+i*90
        f.text(1320,y,name,28,T['ink'],'lm',bold=True)
        f.text(1320,y+36,amt+(f'（{share}）' if share else ''),32,NV if i==0 else (GD if i==1 else T['ink']),'lm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
