from sk import *
SL='S37-mcdonalds-japan-q3'
T=dict(bg='#EDE6D8',panel='#FFFBF4',ink='#2C241C',ttl='#2C241C',acc='#6A4038',edge='#D8D0C0',ew=2)
BR='#6A4038'; TN='#A08060'; DN='#8A3A3A'; UP='#4A6A52'
def deco(f):
    # service-counter tickets in the corners (no numerals that look like data)
    for x in (18,1910):
        f.rect(x,1048,x+72,1108,fill='#FFF8EE',outline=BR,width=2)
        f.line(x+10,1068,x+62,1068,BR,2)
        f.line(x+10,1088,x+62,1088,BR,2)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    x=80
    for name,c in zip(['直営','フランチャイズ'],[BR,TN]):
        f.rect(x,155,x+28,179,fill=c); f.text(x+38,167,name,28,T['ink'],'lm'); x+=300
    chip(f,80,210,D['co_yoy'],28,BR,fg=T['panel'],anchor='l')
    chip(f,420,210,D['fc_yoy'],28,TN,fg=T['ink'],anchor='l')
    z,top=700,280
    vmax=360000
    Y=lambda v: z-v/vmax*(z-top)
    f.line(200,z,1500,z,T['ink'],3)
    n=2; step=1300/n; bw=160
    for i,yr in enumerate(D['yrs']):
        cx=200+step*(i+.5)
        a,b=D['co'][i],D['fc'][i]
        f.rect(cx-bw/2,Y(a),cx+bw/2,Y(0),fill=BR)
        f.rect(cx-bw/2,Y(a+b),cx+bw/2,Y(a),fill=TN)
        f.text(cx,Y(a/2),f'{a:,}',28,T['panel'],'mm',bold=True)
        f.text(cx,Y(a+b/2),f'{b:,}',28,T['ink'],'mm',bold=True)
        f.text(cx,Y(a+b)-12,f"{D['tot'][i]:,}",36,T['ink'],'mb',bold=True)
        f.text(cx,z+16,yr,30,T['ink'],'mt',bold=True)
    f.text(1600,300,'店舗数',30,T['ink'],'lm',bold=True)
    for j,l in enumerate(['直営 705→651','フランチャイズ 2,320→2,396','合計 3,025→3,047']):
        f.text(1600,350+j*36,l,28,T['ink'],'lm')
    f.text(1600,500,'売上総利益（筆者計算）',30,T['ink'],'lm',bold=True)
    for j,l in enumerate(['直営 24,506→24,202','フランチャイズ','42,601→47,652']):
        f.text(1600,550+j*36,l,28,T['ink'],'lm')
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,1960,470,head='全店売上高（億円）')
    panel(f,T,40,490,1960,860,head='営業利益（億円）')
    def wf(x0,x1,z,top,steps,ymin,ymax):
        n=len(steps); step=(x1-x0)/n; bw=step*0.5
        Y=lambda v: z-(v-ymin)/(ymax-ymin)*(z-top)
        f.line(x0,Y(ymin),x1,Y(ymin),T['ink'],3)
        f.text(x0-8,Y(ymin),f'{ymin:,}',28,T['ink'],'rm')
        run=0
        for i,(lab,v,kind,txt) in enumerate(steps):
            cx=x0+step*(i+.5)
            if kind=='total':
                lo,hi=ymin,v; run=v; col=BR
            else:
                lo,hi=sorted((run,run+v)); run+=v
                col=UP if v>0 else DN
            f.rect(cx-bw/2,Y(hi),cx+bw/2,Y(lo),fill=col)
            f.text(cx,Y(hi)-6,txt,30,T['ink'],'mb',bold=True)
            shorts={
                '店舗オペレーション効率化':'店舗オペレーション\n効率化',
                '店舗・人材・IT投資':'店舗・人材・IT\n投資',
                '材料費・収益改善活動':'材料費・\n収益改善活動',
                '前年の営業利益':'前年の\n営業利益',
                '今年の営業利益':'今年の\n営業利益',
                '前年の全店売上高':'前年の\n全店売上高',
                '今年の全店売上高':'今年の\n全店売上高',
            }
            lab2=shorts.get(lab,lab)
            for j,l in enumerate(lab2.split('\n')):
                f.text(cx,z+10+j*30,l,28,T['ink'],'mt',bold=True)
            if i<n-1:
                f.dash(cx+bw/2,Y(run),cx+step-bw/2,Y(run),T['ink'],2,8,6)
    f.text(80,200,'縦軸は6,400から表示',28,T['ink'],'lm')
    wf(100,1880,400,210,D['sales'],6400,7400)
    f.text(80,565,'縦軸は400から表示。項目は億円未満切捨て',28,T['ink'],'lm')
    wf(80,1900,780,575,D['op'],400,580)
    foot(f,T,D['notes'],y=900)
    return f
