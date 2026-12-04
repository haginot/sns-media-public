from hx import *
SL='S03-ministop-forecast'
BG='#1E2A47'; PAN='#F4EEDD'; INK='#1E2A47'; WARM='#F2B544'; DIM='#8C93A8'; RED='#C4472F'; GLOW='#FFE3A0'
def town(f):
    f.rect(0,1060,2000,1125,fill='#141C33')
    for x,w,h in ((1520,120,40),(1670,160,52),(1850,120,44)):
        f.rect(x,1060-h,x+w,1060,fill='#2C3A5E')
        f.rect(x+20,1060-h+16,x+46,1060-h+38,fill=WARM)
    f.circle(1900,60,28,fill=GLOW)
def a(v,fm='g'): return ('△' if v<0 else '')+format(abs(v),fm)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); town(f)
    title(f,D['title'],60,36,42,'#fff',maxw=1780)
    f.rect(40,110,800,900,fill=PAN,r=18); f.rect(840,110,1960,900,fill=PAN,r=18)
    f.text(420,150,'連結 営業利益の予想（億円）',30,INK,'mm',bold=True)
    z=420; s=8
    f.line(90,z,760,z,INK,3)
    for i,(l,v) in enumerate(D['op']):
        x=260+i*320; c=DIM if v>0 else RED
        f.rect(x-80,min(z,z-v*s),x+80,max(z,z-v*s),fill=c)
        f.text(x,(z-v*s-14) if v>0 else (z-v*s+14),a(v),40,c,'mb' if v>0 else 'mt',bold=True)
        f.text(x,z-14 if v<0 else z+14,l,28,INK,'mb' if v<0 else 'mt',bold=True)
    chip(f,420,660,D['op_diff'],30,INK,anchor='m')
    for i,t in enumerate(D['others']): f.text(90,760+i*44,t,28,INK,'lt')
    f.text(1400,150,'単体の営業利益への影響額（推定、億円）',30,INK,'mm',bold=True)
    f.rect(1180,190,1210,214,fill=DIM); f.text(1220,202,'前回（10/9時点）',28,INK,'lm')
    f.rect(1460,190,1490,214,fill=RED); f.text(1500,202,'今回（1/8）',28,INK,'lm')
    x0=1260; sc=22
    for i,(l,p,n) in enumerate(D['items']):
        y=260+i*175
        f.text(880,y+48,l,30,INK,'lm',bold=True)
        for k,(v,c) in enumerate(((p,DIM),(n,RED))):
            yy=y+k*52; f.rect(x0,yy,x0-v*sc,yy+42,fill=c)
            f.text(x0-v*sc+12,yy+21,a(v,'.1f'),30,c,'lm',bold=True)
    f.line(x0,240,x0,790,INK,3)
    chip(f,880,815,D['sum'],30,RED)
    notes(f,D['notes'],60,915,28,1880,'#fff',lh=1.25)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); town(f)
    title(f,D['title'],60,36,42,'#fff',maxw=1780)
    f.rect(40,110,1960,560,fill=PAN,r=18)
    f.text(80,140,'連結 営業損益（億円）　塗り＝実績、斜線＝予想',28,INK,'lm',bold=True)
    z=330; s=4.4
    f.line(100,z,1900,z,INK,3)
    for i,(y,k,v) in enumerate(D['op']):
        x=330+i*430; c=RED if v<0 else '#3E7B5A'
        y0,y1=min(z,z-v*s),max(z,z-v*s)
        if k=='実績': f.rect(x-90,y0,x+90,y1,fill=c)
        else: f.rect(x-90,y0,x+90,y1,fill=PAN,outline=c,width=4); f.hatch(x-90,y0,x+90,y1,c,14,3)
        f.text(x,y1+10 if v<0 else y0-10,a(v,'.2f' if k=='実績' else 'g'),36,c,'mt' if v<0 else 'mb',bold=True)
        f.text(x,(z-14) if v<0 else z+14,f'{y}（{k}）',28,INK,'mb' if v<0 else 'mt',bold=True)
    f.text(1900,530,D['op_note'],28,INK,'rm')
    f.rect(40,590,1960,900,fill=PAN,r=18)
    f.text(80,620,'店舗数と不採算店舗の閉店',28,INK,'lm',bold=True)
    for i,(d,v) in enumerate(D['stores']):
        x=90+i*520
        f.rect(x,660,x+420,790,fill='#2C3A5E',r=12); f.rect(x+20,680,x+400,720,fill=GLOW if i==0 else '#B9A97A')
        f.text(x+210,700,d,28,INK,'mm',bold=True); f.text(x+210,755,v,32,'#fff','mm',bold=True)
    f.arrow(520,725,600,725,INK,5,18); f.text(565,830,D['store_note'],28,RED,'mm',bold=True)
    f.text(1150,665,D['close1'],28,INK,'lt',bold=True)
    for j,l in enumerate(f.wrap(D['close2'],28,760)): f.text(1150,712+j*34,l,28,INK,'lt')
    bx,by=1150,805; w=760
    f.rect(bx,by,bx+w,by+44,fill='#fff',outline=INK,width=3)
    f.rect(bx,by,bx+w*D['done']/D['plan'],by+44,fill=RED)
    f.text(bx+8,by+22,f"{D['done']}店",28,'#fff','lm',bold=True); f.text(bx+w+0,by+60,f"計画{D['plan']}店",28,INK,'rt')
    notes(f,D['notes'],60,915,28,1880,'#fff',lh=1.25)
    return f
