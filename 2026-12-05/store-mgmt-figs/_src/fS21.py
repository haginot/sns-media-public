from sk import *
SL='S21-yamada-edion'
T=dict(bg='#E6ECF3',panel='#FFFFFF',ink='#16253A',ttl='#16253A',acc='#2F5D8C',edge='#9FB3CC',ew=2)
D1='#2F5D8C'; L1='#B7CBE2'; UP='#3C7D5A'; DN='#B5473A'
def deco(f):
    for i,x in enumerate(range(1660,1990,110)): f.rect(x,24,x+90,84,outline='#9FB3CC',width=4,r=6); f.rect(x+30,84,x+60,94,fill='#9FB3CC')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1960,900)
    f.rect(80,170,110,196,fill=D1); f.text(120,183,'直営',28,T['ink'],'lm'); f.rect(220,170,250,196,fill=L1); f.text(260,183,'FC',28,T['ink'],'lm')
    chip(f,1920,166,D['stage'],28,DN,anchor='r')
    z=780; H=470; mx=9954
    for i,(n,a,b,r) in enumerate(D['b']):
        cx=400+i*580; ha=H*a/mx; hb=H*b/mx
        f.rect(cx-150,z-ha,cx+150,z,fill=D1); f.rect(cx-150,z-ha-hb,cx+150,z-ha,fill=L1)
        f.text(cx+165,z-ha/2,f'直営{a:,}',30,D1,'lm',bold=True)
        lab=f'FC{b:,}' if i<2 else 'FC'
        f.text(cx,z-ha-hb/2,f'{lab}（FC比率{r}）',28,T['ink'],'mm',bold=True) if hb>100 else f.text(cx,z-ha-hb-10,f'{lab}（FC比率{r}）',28,T['ink'],'mb',bold=True)
        f.text(cx,z+16,n,30,T['ink'],'mt',bold=True)
    f.text(1560,z-H-14,'合計9,954店（単純合算）',34,T['ink'],'mb',bold=True)
    f.text(1560,z+56,'直営は全体の約14％',28,T['ink'],'mt')
    f.line(120,z,1880,z,T['ink'],3)
    foot(f,T,D['notes'],y=925)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1100,900,'売上高（百万円）と営業利益率'); panel(f,T,1130,130,1960,900,'店舗の増減（中間期）')
    chip(f,1920,166,D['stage'],28,DN,anchor='r') if False else None
    f.rect(80,200,110,226,fill=L1); f.text(120,213,'前年同期',28,T['ink'],'lm'); f.rect(270,200,300,226,fill=D1); f.text(310,213,'2026年4〜9月',28,T['ink'],'lm')
    z=620; H=330
    for i,(n,s,sp,o,op,m,mp) in enumerate(D['co']):
        cx=320+i*470
        for k,(v,c,mm) in enumerate(((sp,L1,mp),(s,D1,m))):
            x=cx-150+k*160; h=H*v/880247
            f.rect(x,z-h,x+140,z,fill=c); f.text(x+70,z-h-10,f'{v:,}',28,T['ink'],'mb',bold=True)
            f.text(x+70,z+60,mm,30,D1 if k else '#6A7E98','mt',bold=True)
        f.text(cx,z+14,n,30,T['ink'],'mt',bold=True)
    f.line(80,z,1060,z,T['ink'],3); f.text(80,z+105,'営業利益率（筆者計算）：前年同期 → 今期',28,T['ink'],'lt')
    f.text(80,780,'営業利益 ヤマダHD 21,671→28,624、エディオン 13,787→23,848',28,T['ink'],'lt')
    zz=540; s=20
    f.line(1170,zz,1920,zz,T['ink'],3)
    for i,(n,items,note) in enumerate(D['st']):
        cx=1290+i*255
        for k,(l,v) in enumerate(items):
            x=cx-70+k*75; c=UP if v>0 else DN
            f.rect(x,min(zz,zz-v*s),x+62,max(zz,zz-v*s),fill=c)
            f.text(x+31,zz-v*s-6 if v>0 else zz-v*s+6,f'{l}{abs(v)}',28,c,'mb' if v>0 else 'mt',bold=True) if False else f.text(x+31,zz-v*s-6 if v>0 else zz-v*s+6,('+' if v>0 else '−')+str(abs(v)),30,c,'mb' if v>0 else 'mt',bold=True)
        f.text(cx,zz+245,n,28,T['ink'],'mt',bold=True)
        for j,l in enumerate(f.wrap(note,28,240)): f.text(cx,zz+282+j*36,l,28,T['ink'],'mt')
    f.text(1170,275,D['ed'],28,T['ink'],'lm',bold=True)
    f.text(1170,230,'上向き＝出店・新設、下向き＝退店・閉鎖',28,T['ink'],'lm')
    foot(f,T,D['notes']+[D['stage']],y=920)
    return f
