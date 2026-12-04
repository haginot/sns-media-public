from hx import *
import math, datetime as dt
SL='32-aon-usi'
BG='#E9EFDF'; GRN='#1F5C48'; DK='#10352A'; PAP='#F6F8EE'; RUST='#B5472B'; SAGE='#8DB39B'; TAN='#D9C9A0'
def rosette(f,cx,cy,r,col):
    for i in range(1,6): f.circle(cx,cy,r*i/5.0,outline=col,width=2)
    for a in range(0,360,30):
        x=cx+r*math.cos(math.radians(a)); y=cy+r*math.sin(math.radians(a)); f.line(cx,cy,x,y,col,1)
def frame(f):
    f.rect(20,20,1980,1105,outline=GRN,width=6); f.rect(36,36,1964,1089,outline=GRN,width=2)
    for (x,y) in ((60,60),(1940,60),(60,1065),(1940,1065)): rosette(f,x,y,30,SAGE)
def panel(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=PAP); f.rect(x0+6,y0+6,x1-6,y1-6,outline=SAGE,width=2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],120,50,40,DK,maxw=1780)
    panel(f,100,170,1900,885)
    k=1400/175.0; x0=170
    f.text(x0,215,D['head1'],34,DK,'lm',bold=True)
    # brackets
    y=330; h=110
    wb=sum(b['v'] for b in D['bonds'])*k; wl=sum(l['v'] for l in D['loans'])*k
    f.line(x0,y-30,x0+wb-6,y-30,GRN,5); f.line(x0,y-40,x0,y-30,GRN,5); f.line(x0+wb-6,y-40,x0+wb-6,y-30,GRN,5)
    f.text(x0+wb/2,y-46,D['br_bond'],30,GRN,'mb',bold=True)
    f.line(x0+wb+6,y-30,x0+wb+wl,y-30,RUST,5); f.line(x0+wb+6,y-40,x0+wb+6,y-30,RUST,5); f.line(x0+wb+wl,y-40,x0+wb+wl,y-30,RUST,5)
    f.text(x0+wb+wl/2,y-46,D['br_loan'],30,RUST,'mb',bold=True)
    xx=x0
    cols=[GRN,'#2E7A60',GRN,'#2E7A60',GRN,'#2E7A60','#6B8F7C']
    for b,c in zip(D['bonds'],cols):
        w=b['v']*k; f.rect(xx,y,xx+w,y+h,fill=c,outline=PAP,width=3)
        if b['y']=='2056': f.hatch(xx+3,y+3,xx+w-3,y+h-3,'#A8C2B4',step=14,width=3)
        v=b['v']; t=('%g'%v)+'億'
        if w<100:
            f.line(xx+w/2,y+h,xx+w/2,y+h+10,DK,2)
            f.text(xx+w/2,y+h+14,b['y'],28,DK,'mt',bold=True); f.text(xx+w/2,y+h+46,t,28,DK,'mt',bold=True)
        else:
            tc='#fff' if b['y']!='2056' else DK
            f.text(xx+w/2,y+36,b['y'],30,tc,'mm',bold=True); f.text(xx+w/2,y+76,t,30,tc,'mm',bold=True)
        xx+=w
    for l in D['loans']:
        w=l['v']*k; f.rect(xx,y,xx+w,y+h,fill=RUST,outline=PAP,width=3)
        f.text(xx+w/2,y+36,l['y'],30,'#fff','mm',bold=True); f.text(xx+w/2,y+76,'20億',30,'#fff','mm',bold=True); xx+=w
    f.text(xx+16,y+h/2,'175億ドル',40,DK,'lm',bold=True)
    f.text(x0+wb+wl+0,y+h+14,D['loan_note'],28,RUST,'rt')
    f.para(x0,y+h+84,D['n2056'],28,1500,'#44594F',lh=1.25)
    f.para(x0,y+h+122,D['coupon'],28,1650,'#44594F',lh=1.25)
    # price bar
    y2=700; wp=170*k
    f.text(x0,y2-26,D['head2'],34,DK,'lm',bold=True)
    f.rect(x0,y2,x0+wp,y2+h,fill=TAN,outline=DK,width=3); f.text(x0+wp/2,y2+h/2,'170億ドル',40,DK,'mm',bold=True)
    f.text(x0+wp+16,y2+h/2,'',28,DK,'lm')
    f.para(x0+wp+20,y2+10,D['price_note'],28,170,DK,lh=1.25) if False else f.text(x0,y2+h+16,D['price_note'],28,'#44594F','lt')
    notes(f,D['notes'],110,905,28,1780,DK,lh=1.28)
    return f
def D_(s): return dt.date.fromisoformat(s)
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],120,50,42,DK,maxw=1780)
    panel(f,100,200,1900,545)
    t0=D_(D['t0']); t1=D_(D['t1']); ax0,ax1=200,1840
    def X(s): return ax0+(D_(s)-t0).days/(t1-t0).days*(ax1-ax0)
    ay=250
    f.line(ax0,ay,ax1,ay,DK,3)
    for yr in (2024,2025,2026,2027):
        x=X(f'{yr}-01-01') if yr<2027 else ax1
        f.line(x,ay-8,x,ay+8,DK,3); f.text(x,ay-14,str(yr)+'年' if yr<2027 else '',28,DK,'mb',bold=True)
    ys=[345,455]; sides=[('l','l'),('r','r')]
    for lane,y,sd in zip(D['lanes'],ys,sides):
        xa=X(lane['a'][0]); xb=X(lane['b'][0])
        f.line(ax0,y,ax1,y,'#D3DCCB',2)
        f.line(xa,y,xb,y,GRN,8)
        f.circle(xa,y,14,fill=PAP,outline=GRN,width=5); f.circle(xb,y,14,fill=GRN)
        al='l' if sd[0]=='l' else 'r'
        if sd[0]=='l':
            f.text(xa-30,y-38,lane['a'][1]+'　'+lane['a'][2],28,DK,'lb',bold=True) if False else f.text(xa-60,y-30,lane['a'][1]+'　'+lane['a'][2],28,DK,'lb',bold=True)
            f.text(xb-30,y+30,lane['b'][1]+'　'+lane['b'][2],28,DK,'lt',bold=True)
            chip(f,xb+170,y-22,lane['name']+'：'+lane['tag'],28,GRN,'#fff',padx=12,pady=5,anchor='l') if False else chip(f,xb+160,y-24,lane['tag'],28,GRN,'#fff',padx=12,pady=5,anchor='l')
        else:
            f.text(xa+30,y-30,lane['a'][1]+'　'+lane['a'][2],28,DK,'rb',bold=True)
            f.text(xb+30,y+30,lane['b'][1]+'　'+lane['b'][2],28,DK,'rt',bold=True)
            chip(f,xa-80,y-24,lane['tag'],28,RUST,'#fff',padx=12,pady=5,anchor='r')
        f.text(130,y,lane['name'],36,GRN if lane['name']=='NFP' else RUST,'lm',bold=True)
    panel(f,100,570,1900,895)
    f.text(130,602,D['amt_head'],30,DK,'lm',bold=True)
    k=7.5; x0=250
    n=D['nfp']; u=D['usi']
    f.text(x0,644,n['lab'],30,DK,'lm',bold=True)
    xx=x0
    for s,c in zip(n['segs'],(GRN,SAGE)):
        w=s['v']*k; f.rect(xx,662,xx+w,746,fill=c,outline=PAP,width=3)
        tc='#fff' if c==GRN else DK
        f.text(xx+w/2,688,s['n'],28,tc,'mm',bold=True); f.text(xx+w/2,721,s['t'],28,tc,'mm',bold=True)
        xx+=w
    f.text(x0,780,u['lab'],30,DK,'lm',bold=True)
    w=u['v']*k; f.rect(x0,798,x0+w,882,fill=TAN,outline=DK,width=3)
    f.text(x0+w/2,824,u['t'],28,DK,'mm',bold=True); f.text(x0+w/2,857,'170億ドル',28,DK,'mm',bold=True)
    notes(f,D['notes'],110,915,28,1780,DK,lh=1.25)
    return f
