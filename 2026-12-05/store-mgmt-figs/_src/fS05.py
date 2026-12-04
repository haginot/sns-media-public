from hx import *
SL='S05-trial-seiyu-plan'
BG='#FBF3E3'; RED='#C0392B'; INK='#3A1C14'; CARD='#FFFFFF'; PALE='#F2D7C9'; GRN='#3F7D4E'
def pop(f):
    f.rect(0,0,2000,22,fill=RED)
    for x in range(0,2000,80): f.rect(x,22,x+40,40,fill=RED)
def card(f,x0,y0,x1,y1): f.rect(x0+8,y0+8,x1+8,y1+8,fill=PALE,r=14); f.rect(x0,y0,x1,y1,fill=CARD,r=14,outline=RED,width=3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); pop(f)
    title(f,D['title'],60,64,42,INK,maxw=1860)
    card(f,50,150,640,870)
    f.text(345,190,'2029年6月期の連結目標（計画）',30,INK,'mm',bold=True)
    for i,(k,v,g) in enumerate(D['kpi']):
        y=240+i*205
        f.rect(90,y,600,y+180,fill='#FDF7EE',r=10)
        f.text(120,y+34,k,30,INK,'lm',bold=True); f.text(570,y+100,v,64,RED,'rm',bold=True); f.text(120,y+152,g,28,INK,'lm')
    card(f,690,150,1950,870)
    f.text(730,190,'営業利益の内訳（百万円、計画）',30,INK,'lm',bold=True)
    z=760; s=0.0052; xs=[860,1150,1440,1730]; run=0
    f.line(740,z,1900,z,INK,3)
    for i,((k,v),x) in enumerate(zip(D['wf'],xs)):
        if i==3: y0,y1,c=z-v*s,z,RED
        elif v>0: y0,y1,c=z-(run+v)*s,z-run*s,'#E07A5F'; run+=v
        else: y0,y1,c=z-run*s,z-(run+v)*s,'#8C7B70'; run+=v
        f.rect(x-95,y0,x+95,y1,fill=c)
        lab=(f'{v:,}' if i in (0,3) else (f'+{v:,}' if v>0 else f'▲{-v:,}'))
        f.text(x,y0-12,lab,36,INK,'mb',bold=True)
        f.text(x,z+14,k,30,INK,'mt',bold=True)
        if i<3:
            ny=z-(run)*s; f.dash(x+95,ny,xs[i+1]-95,ny,INK,2,8,6)
    f.text(740,835,D['sales'],28,INK,'lm')
    chip(f,730,222,D['calc'],28,RED)
    notes(f,D['notes'],60,905,28,1880,INK,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); pop(f)
    title(f,D['title'],60,64,42,INK,maxw=1860)
    card(f,50,140,1950,560)
    f.text(90,175,'トライアル西友の店数（開業順）',30,INK,'lm',bold=True)
    st=D['steps']; x0=110; w=210; base=470; h=34
    for i,(d,n,c) in enumerate(st):
        x=x0+i*w
        f.rect(x,base-c*h,x+w-20,base,fill=RED)
        f.text(x+(w-20)/2,base-c*h-10,f'{c}店',30,INK,'mb',bold=True)
        f.text(x+(w-20)/2,base+12,d,28,INK,'mt',bold=True); f.text(x+(w-20)/2,base+46,n,28,INK,'mt')
    x=x0+7*w+20
    f.rect(x,base-210,x+180,base,fill=CARD,outline=RED,width=3)
    f.hatch(x,base-210,x+180,base,PALE,16,3)
    f.text(x+90,base-210-10,'計画30店',30,RED,'mb',bold=True); f.text(x+90,base+12,'2029年6月期',28,INK,'mt',bold=True)
    f.text(x+90,base-150,'（縮尺外）',28,INK,'mm')
    for j,l in enumerate(f.wrap(D['plan_t'],28,1000)): f.text(90,220+j*38,l,28,INK,'lt')
    card(f,50,590,1950,900)
    f.text(90,625,'転換店の前年同期比（会社発表）',30,INK,'lm',bold=True)
    f.rect(1180,612,1210,638,fill=RED); f.text(1220,625,'売上高',28,INK,'lm'); f.rect(1360,612,1390,638,fill=GRN); f.text(1400,625,'客数',28,INK,'lm')
    bx=700; sc=24
    for i,(k,a,b) in enumerate(D['growth']):
        y=665+i*76
        f.text(bx-20,y+32,k,28,INK,'rm',bold=True)
        f.rect(bx,y,bx+a*sc,y+30,fill=RED); f.text(bx+a*sc+10,y+15,f'約{a}％増',28,RED,'lm',bold=True)
        f.rect(bx,y+34,bx+b*sc,y+64,fill=GRN); f.text(bx+b*sc+10,y+49,f'約{b}％増',28,GRN,'lm',bold=True)
    notes(f,D['notes'],60,915,28,1880,INK,lh=1.3)
    return f
