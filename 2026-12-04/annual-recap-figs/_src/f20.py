from hx import *
SL='20-gamestop-ebay'
BG='#EDEBF5'; INK='#1B1A38'; RED='#E4372D'; BLU='#2F6BDB'; GRN='#2FA84F'; YEL='#FFD23F'; PALE='#C9C6E0'
P=12
def pframe(f,x0,y0,x1,y1,fill=None,col=INK):
    # pixel-notched box
    if fill: f.rect(x0,y0,x1,y1,fill=fill)
    f.rect(x0+P,y0,x1-P,y0+P,fill=col); f.rect(x0+P,y1-P,x1-P,y1,fill=col)
    f.rect(x0,y0+P,x0+P,y1-P,fill=col); f.rect(x1-P,y0+P,x1,y1-P,fill=col)
def frame(f,D):
    f.rect(0,0,W,H,fill=BG)
    pframe(f,22,22,W-22,H-22,col=INK)
    for i in range(6): f.rect(70+i*30,48+0,70+i*30+18,48+18,fill=(RED,YEL,GRN,BLU,RED,YEL)[i]) if False else None
    title(f,D['title'],76,50,44,INK,maxw=1850)
def blockbar(f,x0,y0,x1,y1,fill,outline=INK,dashed=False):
    f.rect(x0,y0,x1,y1,fill=fill,outline=outline,width=5)
    if dashed:
        f.hatch(x0+4,y0+4,x1-4,y1-4,'#fff',step=18,width=6)
        f.dashrect(x0,y0,x1,y1,INK,4,14,9)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    # tag
    f.rect(76,190,1930,240,fill=YEL,outline=INK,width=4); f.text(100,215,D['tag'],32,INK,'lm',bold=True)
    k=1640/24.0; x0=110
    e=D['ebay']; y=340
    f.text(x0,y-30,e['label'],32,INK,'lm',bold=True)
    f.rect(x0,y,x0+24*k,y+90,fill=PALE,outline=INK,width=5)
    f.text(x0+24*k-16,y+45,e['txt'],40,INK,'rm',bold=True)
    w12=12*k; f.rect(x0,y,x0+w12,y+90,fill=RED,outline=INK,width=5)
    f.text(x0+w12/2,y+45,'うち12億ドル',34,'#fff','mm',bold=True)
    yb=590
    xx=x0; cols=(RED,BLU,GRN)
    for p,c in zip(D['parts'],cols):
        w=p['v']*k
        f.rect(xx,yb,xx+w,yb+110,fill=c,outline=INK,width=5)
        if p['v']>=5:
            f.text(xx+w/2,yb+36,p['name'],30,'#fff','mm',bold=True); f.text(xx+w/2,yb+76,p['txt'],38,'#fff','mm',bold=True)
        else:
            f.text(xx+w/2,yb+36,p['name'],28,'#fff','mm',bold=True); f.text(xx+w/2,yb+76,p['txt'],32,'#fff','mm',bold=True)
        xx+=w
    f.text(x0,yb+140,D['cut_label'],32,INK,'lm',bold=True)
    f.dash(x0,y+90,x0,yb,INK,4,10,8); f.dash(x0+w12,y+90,x0+w12,yb,INK,4,10,8)
    f.text(x0+w12+24,(y+90+yb)/2,D['half'],38,RED,'lm',bold=True)
    notes(f,D['notes'],76,880,28,1850,INK,lh=1.4)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    k=1640/294.0; x0=110
    c=D['cash']; s=D['src']
    y=290
    f.text(x0,y-34,c['label'],32,INK,'lm',bold=True)
    wc=c['v']*k; f.rect(x0,y,x0+wc,y+100,fill=BLU,outline=INK,width=5)
    f.text(x0+wc/2,y+36,c['txt'],44,'#fff','mm',bold=True); f.text(x0+wc/2,y+78,c['calc'],28,'#fff','mm')
    yb=490
    f.text(x0,yb-34,s['label']+'（提案時点）',32,INK,'lm',bold=True)
    w1=s['own']['v']*k; w2=s['td']['v']*k
    f.rect(x0,yb,x0+w1,yb+100,fill=GRN,outline=INK,width=5)
    f.text(x0+w1/2,yb+50,s['own']['txt'].replace('手元 ','手元\n').split('\n')[0],28,'#fff','mm',bold=True) if False else None
    f.text(x0+w1/2,yb+36,'手元',30,'#fff','mm',bold=True); f.text(x0+w1/2,yb+74,'約94億ドル',28,'#fff','mm',bold=True)
    f.rect(x0+w1,yb,x0+w1+w2,yb+100,fill='#F5F3FF',outline=INK,width=5); f.hatch(x0+w1+4,yb+4,x0+w1+w2-4,yb+96,PALE,step=18,width=6)
    f.dashrect(x0+w1,yb,x0+w1+w2,yb+100,INK,4,14,9)
    f.text(x0+w1+w2/2,yb+36,s['td']['txt'],36,INK,'mm',bold=True); f.text(x0+w1+w2/2,yb+76,s['td']['sub'],28,INK,'mm',bold=True)
    f.text(x0+w1+w2,yb+120,s['sum'],34,INK,'rm',bold=True)
    # diff
    xa=x0+wc; xb=x0+w1+w2
    f.dash(xa,y+100,xa,yb,RED,4,10,8)
    f.rect(xa,y+20,xb,y+80,fill=YEL,outline=INK,width=4)
    f.text(xb,y-34,D['diff'],32,RED,'rm',bold=True)
    f.text(x0,yb+176,D['scale_note'],28,'#444','lm')
    notes(f,D['notes'],76,760,28,1850,INK,lh=1.36)
    return f
