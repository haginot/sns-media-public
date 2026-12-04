from hx import *
SL='27-uber-delivery-hero'
BG='#2D333B'; GRN='#0F6B46'; GRN2='#1C8A5E'; WHT='#F4F7F4'; YEL='#FFD23F'; BLU='#1C62AB'; LG='#A9D8C0'; ORG='#FF8A3D'
def sign(f,x0,y0,x1,y1,col=GRN):
    f.rect(x0,y0,x1,y1,fill=WHT,r=26); f.rect(x0+8,y0+8,x1-8,y1-8,fill=col,r=20)
    f.rect(x0+20,y0+20,x1-20,y1-20,outline=WHT,width=3,r=14)
def road(f):
    for x in range(40,2000,140): f.rect(x,1100,x+70,1110,fill='#C9CED4')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); road(f)
    title(f,D['title'],60,36,48,WHT,maxw=1880)
    chip(f,1180,40,D['tag'],28,YEL,'#222',padx=16,pady=8,r=8,anchor='l') if False else None
    sign(f,50,120,1950,900)
    chip(f,90,142,D['tag'],28,YEL,'#222',padx=16,pady=6,r=8)
    base=640; k=4.2; X0=260; step=290
    # axis
    f.line(200,base,1900,base,WHT,3)
    for v in (0,25,50,75,100):
        y=base-v*k
        if v: f.line(200,y,1900,y,GRN2,2)
        f.text(190,y,str(v)+'%' if v else '0',28,WHT,'rm')
    # min line
    ym=base-50*k; f.dash(200,ym,1900,ym,YEL,4,16,10)
    f.text(210,ym-14,D['min_line'],30,YEL,'lb',bold=True)
    bw=130; prev=None
    for i,s in enumerate(D['slots']):
        cx=X0+i*step
        if s['kind']=='shares':
            f.circle(cx,base,12,fill=WHT); f.text(cx,base-26,s['txt'],30,WHT,'mb',bold=True)
        elif s['kind']=='bar' or s['kind']=='hi':
            h=s['v']*k; c=YEL if s['kind']=='hi' else WHT
            f.rect(cx-bw/2,base-h,cx+bw/2,base,fill=c)
            f.text(cx,base-h-10,s['vt'],34 if s['kind']=='hi' else 32,YEL if s['kind']=='hi' else WHT,'mb',bold=True)
        elif s['kind']=='stack':
            h1=s['v'][0]*k; h2=s['v'][1]*k
            f.rect(cx-bw/2,base-h1,cx+bw/2,base,fill=WHT); f.rect(cx-bw/2,base-h1-h2,cx+bw/2,base-h1,fill=ORG)
            f.hatch(cx-bw/2+2,base-h1-h2+2,cx+bw/2-2,base-h1-2,'#FFD3B0',step=14,width=3)
            f.text(cx,base-h1/2-18,'直接',28,GRN,'mm',bold=True); f.text(cx,base-h1/2+18,'24.77%',30,GRN,'mm',bold=True)
            f.text(cx,base-h1-h2-10,'デリバティブ 11.74%',28,ORG,'mb',bold=True)
        elif s['kind']=='econ':
            y=base-s['v']*k
            f.dash(cx,base,cx,y,YEL,4,10,8); f.circle(cx,y,13,fill=BG,outline=YEL,width=5)
            f.text(cx,y-26,s['vt'],30,YEL,'mb',bold=True)
        # labels below
        yy=base+16
        for l in s['when'].split('\n'):
            f.text(cx,yy,l,28,WHT,'mt',bold=True); yy+=34
        for l in s['note'].split('\n'):
            f.text(cx,yy,l,28,LG,'mt'); yy+=34
    notes(f,D['notes'],60,925,28,1880,WHT,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); road(f)
    title(f,D['title'],60,36,48,WHT,maxw=1880)
    L=D['left']; R=D['right']
    sign(f,50,120,980,720,GRN); sign(f,1020,120,1950,720,BLU)
    f.text(90,170,'左：'+L['name'],36,YEL,'lm',bold=True); f.text(1060,170,'右：'+R['name'],36,YEL,'lm',bold=True)
    k=3.4; y=215; x0=90
    for r in L['rows']:
        f.para(x0,y,r['lab'],28,830,WHT,lh=1.2,bold=(r['st']=='main'))
        yb=y+(70 if len(f.wrap(r['lab'],28,830))>1 else 40)
        w=r['v']*k
        col={'main':WHT,'ref':LG,'cash':YEL}[r['st']]
        f.rect(x0,yb,x0+w,yb+46,fill=col)
        if r['st']=='ref': f.hatch(x0+2,yb+2,x0+w-2,yb+44,GRN,step=14,width=3)
        f.text(x0+w+14,yb+23,r['vt'],34,WHT,'lm',bold=True)
        y=yb+88
    k2=3.4; x1=1060
    e=R['eq']; f.para(x1,215,e['lab'],28,840,WHT,lh=1.2)
    f.rect(x1,285,x1+e['v']*k2,331,fill=LG); f.hatch(x1+2,287,x1+e['v']*k2-2,329,BLU,step=14,width=3)
    f.text(x1+e['v']*k2+14,308,e['vt'],34,WHT,'lm',bold=True)
    f.text(x1,395,R['debt_lab'],28,WHT,'lm',bold=True)
    xx=x1; ys=420
    for s,c,tc in zip(R['seg'],(WHT,YEL),(BLU,'#222')):
        w=s['v']*k2; f.rect(xx,ys,xx+w,ys+56,fill=c); f.text(xx+w/2,ys+28,s['vt'],30,tc,'mm',bold=True); f.text(xx+w/2,ys+68,s['n'],28,WHT,'mt',bold=True); xx+=w
    f.text(x1+142*k2+14,ys+28,'142億',34,WHT,'lm',bold=True)
    f.para(x1,ys+130,R['debt_note'],28,840,WHT,lh=1.25)
    notes(f,D['notes'],60,745,28,1880,WHT,lh=1.26)
    return f
