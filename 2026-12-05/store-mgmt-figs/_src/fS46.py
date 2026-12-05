from sk import *
SL='S46-kohls-q3'
T=dict(bg='#EDE8E6',panel='#FFFBF9',ink='#2A2024',ttl='#2A2024',acc='#5A3A52',edge='#D8D0CE',ew=2)
PL='#5A3A52'; TN='#A09088'; NV='#3A4A5A'; GD='#B08A48'
def deco(f):
    # department directory tabs along the bottom edge
    cols=['#5A3A52','#A09088','#3A4A5A','#B08A48','#6A5A58']
    for i,c in enumerate(cols):
        x=40+i*80
        f.rect(x,1090,x+64,1116,fill=c)
        f.rect(1600+i*80,1090,1664+i*80,1116,fill=c)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1400,860,head='事業ライン別の売上（百万ドル）')
    panel(f,T,1440,125,1960,860)
    z,top=740,230
    vmax=950
    Y=lambda v: z-v/vmax*(z-top)
    f.line(120,z,1360,z,T['ink'],3)
    n=len(D['rows']); step=1240/n; bw=70
    for i,(lab,v,yoy) in enumerate(D['rows']):
        cx=120+step*(i+.5)
        f.rect(cx-bw/2,Y(v),cx+bw/2,Y(0),fill=PL)
        f.text(cx,Y(v)-8,str(v),28,T['ink'],'mb',bold=True)
        f.text(cx,Y(v)-40,yoy,28,NV,'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.95)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    f.text(1480,180,'参考',30,T['ink'],'lm',bold=True)
    for i,c in enumerate(D['cards']):
        y=230+i*130
        for j,l in enumerate(f.wrap(c,28,440)):
            f.text(1480,y+j*34,l,28,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,1000,860,head='粗利率')
    panel(f,T,1040,125,1960,860,head='販管費の増減（百万ドル）')
    # two margin bars plus stacked bps
    z,top=700,280
    Ym=lambda v: z-(v-36)/(43-36)*(z-top)
    f.line(140,z,960,z,T['ink'],3)
    f.text(120,z,'36％',28,T['ink'],'rm')
    f.text(80,220,'縦軸は36％から表示',28,T['ink'],'lm')
    for i,(lab,v) in enumerate(zip(['前年','今年'],D['gm'])):
        cx=280+i*360
        f.rect(cx-70,Ym(v),cx+70,z,fill=PL)
        f.text(cx,Ym(v)-8,f'{v}％',32,T['ink'],'mb',bold=True)
        f.text(cx,z+16,lab,28,T['ink'],'mt',bold=True)
    # bps breakdown as chips under
    f.text(140,780,'上昇145bps ＝ 関税還付130bps ＋ 還付以外15bps（筆者計算）',28,T['ink'],'lm',bold=True)
    for j,l in enumerate(f.wrap(D['refund'],28,880)):
        f.text(140,820+j*32,l,28,T['ink'],'lm')
    # SG&A waterfall-like bars around 0
    lo,hi=-8,16
    z2,top2=720,260
    Y=lambda v: z2-(v-lo)/(hi-lo)*(z2-top2)
    f.line(1140,Y(0),1900,Y(0),T['ink'],3)
    items=D['sga']+[('合計',D['sga_tot'])]
    n=len(items); step=760/n; bw=70
    for i,(lab,v) in enumerate(items):
        cx=1140+step*(i+.5)
        col=NV if v>=0 else '#8A3A3A'
        if i==n-1: col=PL
        f.rect(cx-bw/2,Y(v) if v>=0 else Y(0),cx+bw/2,Y(0) if v>=0 else Y(v),fill=col)
        t=('＋' if v>0 else '')+str(v) if v!=0 else '0'
        t=t.replace('+','＋').replace('-','−') if not t.startswith('＋') and v>0 else (('＋' if v>0 else ('−' if v<0 else ''))+str(abs(v)))
        if v>=0: f.text(cx,Y(v)-8,t,28,T['ink'],'mb',bold=True)
        else: f.text(cx,Y(v)+8,t,28,T['ink'],'mt',bold=True)
        shorts={'本社・その他':'本社・\nその他'}
        for j,l in enumerate(shorts.get(lab,lab).split('\n')):
            f.text(cx,z2+16+j*32,l,28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
