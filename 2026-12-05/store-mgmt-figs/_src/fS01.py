from hx import *
SL='S01-saks-global-ch11'
BG='#262628'; RIB='#2F2F32'; WH='#F4F4F2'; DIM='#A9A9AE'; COR='#F06A4F'; PNK='#F7B7C4'; TEAL='#49B8AC'; TILE='#3A3A3E'
def felt(f):
    for x in range(0,2000,12): f.line(x,0,x,1125,RIB,3)
def board(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,outline=WH,width=3,r=6); f.rect(x0+10,y0+10,x1-10,y1-10,outline='#55555A',width=2,r=4)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); felt(f)
    title(f,D['title'],60,36,42,WH,maxw=1880)
    board(f,50,180,1230,840); board(f,1270,180,1950,840)
    f.text(90,226,D['left_head'],30,WH,'lm',bold=True)
    x0=110; k=1000/17.4; y=410; h=150
    xx=x0; cols=[COR,PNK,TEAL]; pos=[]
    for s,c in zip(D['segs'],cols):
        w=s['v']*k; f.rect(xx,y,xx+w,y+h,fill=c)
        f.text(xx+w/2,y+42,s['n'],28 if w<200 else 30,'#1C1C1E','mm',bold=True); f.text(xx+w/2,y+88,s['t'],30 if w>200 else 28,'#1C1C1E','mm',bold=True)
        pos.append((xx,w)); xx+=w
    # group bracket over DIP+exit
    gx1=pos[1][0]+pos[1][1]
    f.line(x0,y-26,gx1,y-26,WH,4); f.line(x0,y-36,x0,y-26,WH,4); f.line(gx1,y-36,gx1,y-26,WH,4)
    f.text((x0+gx1)/2,y-44,D['group'],30,WH,'mb',bold=True)
    for (px,w),s in zip(pos,D['segs']):
        f.line(px+w/2,y+h,px+w/2,y+h+18,DIM,2)
    f.text(pos[0][0]+pos[0][1]/2,y+h+26,D['segs'][0]['sub'],28,WH,'mt')
    f.text(pos[1][0]+pos[1][1]/2,y+h+26,D['segs'][1]['sub'],28,WH,'mt')
    f.text(pos[2][0]+pos[2][1],y+h+70,D['segs'][2]['sub'],28,WH,'rt')
    f.para(90,720,D['sum'],30,1100,WH,lh=1.35,bold=True)
    f.text(1310,226,D['right_head'],30,WH,'lm',bold=True)
    yy=270
    for c in D['cards']:
        f.rect(1310,yy,1910,yy+128,fill=TILE,r=6)
        f.text(1334,yy+38,c['big'],38,PNK if c['big']!='70店' else COR,'lm',bold=True)
        f.para(1334,yy+70,c['t'],28,566,WH,lh=1.2)
        yy+=140
    notes(f,D['notes'],60,865,28,1880,WH,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); felt(f)
    title(f,D['title'],60,36,42,WH,maxw=1880)
    board(f,50,120,1950,640)
    xs=[240+i*380 for i in range(5)]; ay=200
    f.line(xs[0],ay,xs[-1],ay,WH,6)
    for i,(x,e) in enumerate(zip(xs,D['ev'])):
        last=(i==4)
        f.circle(x,ay,20,fill=COR if last else BG,outline=WH,width=5)
        f.text(x,ay+38,e['d'],32,PNK,'mt',bold=True)
        f.rect(x-175,ay+86,x+175,ay+420,fill=TILE,r=6)
        f.para(x-158,ay+102,e['h'],30,320,COR if last else WH,lh=1.25,bold=True)
        f.para(x-158,ay+150,e['t'],28,320,WH,lh=1.3)
    board(f,50,665,1950,925)
    f.text(90,705,D['b_head'],30,WH,'lm',bold=True)
    for (b,y,col) in ((D['b1'],750,DIM),(D['b2'],840,TEAL)):
        f.text(90,y+24,b['d'],28,WH,'lm',bold=True)
        x=470
        for n in b['l']:
            x=chip(f,x,y,n,28,col,'#1C1C1E',padx=14,pady=7,r=4)+16
    notes(f,D['notes'],60,945,28,1880,WH,lh=1.28)
    return f
