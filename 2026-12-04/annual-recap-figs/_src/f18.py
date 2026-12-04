from hx import *
SL='18-aeon-midplan'
BG='#FFF6F0'; PINK='#E0668A'; MOSS='#4A8F66'; INK='#2B2A33'; CARD='#FFFFFF'; SH='#F1DDD2'
def card(f,x0,y0,x1,y1,fold=46,col=PINK):
    f.rect(x0+10,y0+10,x1+10,y1+10,fill=SH)
    f.poly([(x0,y0),(x1-fold,y0),(x1,y0+fold),(x1,y1),(x0,y1)],CARD)
    f.poly([(x1-fold,y0),(x1,y0+fold),(x1-fold,y0+fold)],col)
def frame(f,D):
    title(f,D['title'],70,44,46,INK,maxw=1860)
    f.poly([(0,H),(0,H-120),(120,H)],PINK); f.poly([(W,0),(W-90,0),(W,90)],MOSS)
def bar(f,x0,x1,y0,y1,kind):
    if kind=='act': f.rect(x0,y0,x1,y1,fill=MOSS,outline=INK,width=3)
    elif kind=='fc':
        f.rect(x0,y0,x1,y1,fill='#E4F0E8',outline=INK,width=3); f.hatch(x0+3,y0+3,x1-3,y1-3,MOSS,step=16,width=3)
    else:
        f.rect(x0,y0,x1,y1,fill='#FBE3EA',outline=PINK,width=4); f.hatch(x0+3,y0+3,x1-3,y1-3,PINK,step=16,width=3)
        f.dashrect(x0,y0,x1,y1,INK,3,14,8)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.rect(70,128,1930,176,fill=PINK); f.text(96,152,D['sub'],34,'#fff','lm',bold=True)
    for (cx0,cx1,hd,bars,ymax,key) in ((70,960,D['head_l'],D['bars_l'],15.0,'l'),(1040,1930,D['head_r'],D['bars_r'],5300.0,'r')):
        card(f,cx0,205,cx1,810)
        f.text(cx0+26,244,hd,36,INK,'lm',bold=True)
        base=700; kk=360/ymax; slot=(cx1-cx0-40)/3; bw=170
        f.line(cx0+20,base,cx1-20,base,INK,3)
        for i,b in enumerate(bars):
            cx=cx0+20+slot*(i+.5); h=b['v']*kk
            bar(f,cx-bw/2,cx+bw/2,base-h,base,b['kind'])
            f.text(cx,base-h-10,b['txt'],32,INK,'ms',bold=True)
            if b.get('m'): f.text(cx,base-h-52,b['m'],28,'#9A2A52' if b['kind']=='tg' else '#2F6A47','ms',bold=True)
            for m,l in enumerate(b['name'].split('\n')): f.text(cx,base+14+m*34,l,28,INK,'ma',bold=(m==1))
    # cagr tags
    f.text(500,262,D['cagr_l'],30,'#9A2A52','mm',bold=True) if False else None
    f.text(cx0:=960-30,0,'',28) if False else None
    f.text(70+26,286,D['cagr_l'],30,'#9A2A52','lm',bold=True)
    f.text(1040+26,286,D['cagr_r'],30,'#9A2A52','lm',bold=True)
    notes(f,D['notes'],70,848,28,1860,INK,lh=1.38)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    card(f,70,150,1340,810,col=MOSS)
    f.text(96,190,D['head'],30,INK,'lm',bold=True)
    base=715; k=420/1.8; slot=240; x0=150; bw=170
    f.line(100,base,1320,base,INK,3)
    for i,(y,p,t) in enumerate(zip(D['years'],D['pb'],D['tv'])):
        cx=x0+slot*i+bw/2+20
        f.rect(cx-bw/2,base-p*k,cx+bw/2,base,fill='#F7C9D6',outline=INK,width=3)
        f.rect(cx-bw/2+30,base-t*k,cx+bw/2-30,base,fill=MOSS,outline=INK,width=3)
        f.text(cx,base-p*k-8,f'{p:.1f}',34,INK,'ms',bold=True)
        f.text(cx,base-t*k/2,f'{t:.1f}',32,'#fff','mm',bold=True)
        f.text(cx,base+12,y,32,INK,'ma',bold=True)
    for n,(lab,col) in enumerate(zip(D['leg'],('#F7C9D6',MOSS))):
        xx=700+n*300 if False else 100+n*260
    lx=96; ly=240
    f.rect(lx,ly-12,lx+26,ly+12,fill='#F7C9D6',outline=INK,width=2); f.text(lx+38,ly,D['leg'][0],28,INK,'lm')
    f.rect(lx+230,ly-12,lx+256,ly+12,fill=MOSS,outline=INK,width=2); f.text(lx+268,ly,D['leg'][1],28,INK,'lm')
    # target note
    tx=1400; card(f,tx,150,1930,810,col=PINK)
    f.text(tx+26,200,D['target'][0],32,'#9A2A52','lm',bold=True)
    yy=f.para(tx+26,244,D['target'][1],44,490,INK,lh=1.25,bold=True)
    f.text(tx+26,yy+44,D['target'][2],32,INK,'lm',bold=True)
    f.para(tx+26,yy+96,D['target_note'],28,480,'#444',lh=1.4)
    notes(f,D['notes'],70,848,28,1860,INK,lh=1.38)
    return f
