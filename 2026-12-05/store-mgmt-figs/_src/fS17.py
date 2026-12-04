from sk import *
SL='S17-target-q1'
T=dict(bg='#3E4246',panel='#FAFAF8',ink='#222222',ttl='#FAFAF8',acc='#B8292F')
R='#B8292F'; PR='#E8A1A3'; GY='#8E9196'
def deco(f):
    for x in range(60,2000,180): f.rect(x,1090,x+8,1125,fill='#F2F2F2')
    f.rect(0,1080,2000,1086,fill='#E8C53A')
def sgn(v): return ('+' if v>0 else '−')+f'{abs(v)}'
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1040,880,'客数と客単価（既存店、前年同期比％）'); panel(f,T,1070,130,1960,880,'店舗起点とデジタル起点（％）')
    f.rect(80,200,110,226,fill=R); f.text(120,213,'客数',28,T['ink'],'lm'); f.rect(240,200,270,226,fill=PR); f.text(280,213,'客単価',28,T['ink'],'lm')
    z=500; s=34
    f.line(80,z,1000,z,T['ink'],3)
    for i,(n,c,a,b) in enumerate(D['per']):
        cx=320+i*420
        if a>=0: f.rect(cx-90,z-a*s,cx+90,z,fill=R); f.rect(cx-90,z-(a+b)*s,cx+90,z-a*s,fill=PR); top=z-(a+b)*s
        else: f.rect(cx-90,z,cx+90,z-a*s,fill=R); f.rect(cx-90,z-a*s,cx+90,z-(a+b)*s,fill=PR); top=z-(a+b)*s
        f.text(cx+100,z-a*s/2,sgn(a),30,R,'lm',bold=True); f.text(cx+100,z-a*s-b*s/2,sgn(b),30,'#A0464A','lm',bold=True)
        chip(f,cx,250 if a>0 else 280,'既存店 '+c,30,T['ink'],anchor='m')
        f.text(cx,780,n,30,T['ink'],'mm',bold=True)
    z2=560; s2=26
    f.line(1110,z2,1920,z2,T['ink'],3)
    f.rect(1110,200,1140,226,fill=GY); f.text(1150,213,'前年同期',28,T['ink'],'lm'); f.rect(1300,200,1330,226,fill=R); f.text(1340,213,'2026年度第1四半期',28,T['ink'],'lm')
    for i,(n,a,b) in enumerate(D['ch']):
        cx=1310+i*400
        for k,(v,c) in enumerate(((a,GY),(b,R))):
            x=cx-110+k*120; f.rect(x,min(z2,z2-v*s2),x+100,max(z2,z2-v*s2),fill=c)
            f.text(x+50,z2-v*s2-8 if v>0 else z2-v*s2+8,sgn(v),30,T['ink'],'mb' if v>0 else 'mt',bold=True)
        f.text(cx,780,n,30,T['ink'],'mm',bold=True)
    f.text(1515,830,D['mix'],28,T['ink'],'mm')
    chip(f,1000,895,D['ful'],32,R,anchor='m')
    foot(f,T,D['notes'],y=965)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    z=760; H=480
    for i,(n,st,v,s) in enumerate(D['b']):
        cx=600+i*800; val=float(v[1:6].replace(',',''))
        h=H*val/1243
        f.rect(cx-150,z-h,cx+150,z,fill=GY if i==0 else R)
        f.text(cx,z-h-12,v,40,T['ink'],'mb',bold=True)
        f.text(cx,z-h/2,f'{st:,}店',40,'#fff','mm',bold=True)
        f.text(cx,z+16,n,30,T['ink'],'mt',bold=True); f.text(cx,z+56,s,28,T['ink'],'mt')
    f.line(200,z,1800,z,T['ink'],3)
    chip(f,1000,300,D['chg'],34,R,anchor='m')
    f.text(80,170,'1店あたり商品売上の概算（ドル）と期末店舗数',30,T['ink'],'lm',bold=True)
    foot(f,T,D['notes'],y=925)
    return f
