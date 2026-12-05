from sk import *
SL='S41-ichibanya-kkr'
T=dict(bg='#F3EEE4',panel='#FFFCF6',ink='#2A2430',ttl='#2A2430',acc='#4A3A6A',edge='#E0D8C8',ew=2)
NV='#4A3A6A'; GD='#B08A48'; TN='#6A5A70'; GY='#6A6860'
def deco(f):
    for x,y in ((16,1048),(1910,1048)):
        f.dashrect(x,y,x+74,y+60,NV,2,8,6)
        f.line(x+10,y+22,x+64,y+22,NV,1)
        f.line(x+10,y+40,x+64,y+40,NV,1)
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,125,1960,860)
    chip(f,1000,165,D['badge'],28,NV,fg=T['panel'],anchor='m')
    vmax=1300
    y0=240; h=68; gap=52; x0=620; w=900
    cols=[NV,TN,GY,GD]
    shorts={
        '終値（2026年8月28日、憶測報道前）':'終値（憶測報道前）\n2026年8月28日',
        '終値（2026年11月27日、公表日の前営業日）':'終値（公表日の前営業日）\n2026年11月27日',
    }
    for i,(lab,v,txt) in enumerate(D['rows']):
        y=y0+i*(h+gap)
        lines=shorts.get(lab,lab).split('\n')
        for j,l in enumerate(lines):
            f.text(x0-16,y+h/2+(j-(len(lines)-1)/2)*32,l,28,T['ink'],'rm',bold=True)
        f.rect(x0,y,x0+w*v/vmax,y+h,fill=cols[i])
        f.text(x0+w*v/vmax+14,y+h/2,txt,32,T['ink'],'lm',bold=True)
    # premiums under the two close-price rows, not over the bars
    f.text(x0,240+2*(h+gap)+h+8,D['prem'][0],28,GY,'lt',bold=True)
    f.text(x0,240+3*(h+gap)+h+8,D['prem'][1],28,GD,'lt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    panel(f,T,40,125,1000,860,head='売上高（百万円）')
    panel(f,T,1040,125,1960,860,head='営業利益（百万円）')
    chip(f,1080,200,'営業利益率は筆者計算',28,TN,fg=T['panel'],anchor='l')
    z,top=740,280
    # sales
    vmax=75000
    Y=lambda v: z-v/vmax*(z-top)
    f.line(120,z,960,z,T['ink'],3)
    n=3; step=840/n; bw=80
    for i,yr in enumerate(D['yrs']):
        cx=120+step*(i+.5)
        f.rect(cx-bw/2,Y(D['sales'][i]),cx+bw/2,Y(0),fill=NV)
        f.text(cx,Y(D['sales'][i])-8,f"{D['sales'][i]:,}",28,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(yr,28,step*0.95)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    # OP — own axis from 0
    vmax2=6000
    Y2=lambda v: z-v/vmax2*(z-top)
    f.line(1120,z,1900,z,T['ink'],3)
    step=780/n
    for i,yr in enumerate(D['yrs']):
        cx=1120+step*(i+.5)
        f.rect(cx-bw/2,Y2(D['op'][i]),cx+bw/2,Y2(0),fill=GD)
        f.text(cx,Y2(D['op'][i])-8,f"{D['op'][i]:,}",28,T['ink'],'mb',bold=True)
        f.text(cx,Y2(D['op'][i])-40,D['margin'][i],28,TN,'mb',bold=True)
        for j,l in enumerate(f.wrap(yr,28,step*0.95)):
            f.text(cx,z+16+j*32,l,28,T['ink'],'mt',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
