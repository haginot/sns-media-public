from hx import *
SL='S01-saks-global-ch11'
BG='#262628'; RIB='#2F2F32'; WH='#F4F4F2'; DIM='#A9A9AE'; COR='#F06A4F'; PNK='#F7B7C4'; TEAL='#49B8AC'; TILE='#3A3A3E'
def felt(f):
    for x in range(0,2000,12): f.line(x,0,x,1125,RIB,3)
def board(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,outline=WH,width=3,r=6); f.rect(x0+10,y0+10,x1-10,y1-10,outline='#55555A',width=2,r=4)
def store(f,cx,by,w,col):
    h=w*0.62
    f.rect(cx-w/2,by-h,cx+w/2,by,fill='#4A4A50',outline=WH,width=2)
    n=5; sw=w/n
    for i in range(n): f.rect(cx-w/2+i*sw,by-h,cx-w/2+(i+1)*sw,by-h+h*0.28,fill=col if i%2==0 else WH)
    f.rect(cx-w*0.12,by-h*0.5,cx+w*0.12,by,fill=BG,outline=WH,width=2)
    f.rect(cx-w*0.42,by-h*0.55,cx-w*0.2,by-h*0.22,fill='#6E6E76'); f.rect(cx+w*0.2,by-h*0.55,cx+w*0.42,by-h*0.22,fill='#6E6E76')
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); felt(f)
    title(f,D['title'],60,40,44,WH,maxw=1880)
    board(f,50,140,1950,860)
    f.text(100,196,D['head'],30,WH,'lm',bold=True)
    x0=150; k=1700/17.4; y=420; h=190
    xx=x0; cols=[COR,PNK,TEAL]; pos=[]
    for s,c in zip(D['segs'],cols):
        w=s['v']*k; f.rect(xx,y,xx+w,y+h,fill=c)
        f.text(xx+w/2,y+62,s['n'],34 if w>300 else 30,'#1C1C1E','mm',bold=True); f.text(xx+w/2,y+122,s['t'],44 if w>300 else 36,'#1C1C1E','mm',bold=True)
        pos.append((xx,w)); xx+=w
    gx1=pos[1][0]+pos[1][1]
    f.line(x0,y-30,gx1,y-30,WH,5); f.line(x0,y-44,x0,y-30,WH,5); f.line(gx1,y-44,gx1,y-30,WH,5)
    f.text((x0+gx1)/2,y-56,D['group'],36,WH,'mb',bold=True)
    for (px,w),s in zip(pos,D['segs']):
        f.line(px+w/2,y+h,px+w/2,y+h+22,DIM,3)
    f.text(pos[0][0]+pos[0][1]/2,y+h+32,D['segs'][0]['sub'],30,WH,'mt')
    f.text(pos[1][0]+pos[1][1]/2,y+h+32,D['segs'][1]['sub'],30,WH,'mt')
    f.text(pos[2][0]+pos[2][1],y+h+84,D['segs'][2]['sub'],30,WH,'rt')
    f.rect(100,750,1900,822,fill=TILE,r=6)
    f.text(130,786,D['sum'],30,WH,'lm',bold=True)
    notes(f,D['notes'],60,885,28,1880,WH,lh=1.3)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); felt(f)
    title(f,D['title'],60,40,44,WH,maxw=1880)
    board(f,50,120,1950,690)
    xs=[300+i*467 for i in range(4)]; ay=300
    f.line(xs[0],ay,xs[-1],ay,WH,6)
    for i,(x,e) in enumerate(zip(xs,D['ev'])):
        last=(i==3)
        store(f,x,ay-34,120,COR if last else PNK)
        f.circle(x,ay,20,fill=COR if last else BG,outline=WH,width=5)
        f.text(x,ay+36,e['d'],32,PNK,'mt',bold=True)
        f.rect(x-215,ay+86,x+215,ay+370,fill=TILE,r=6)
        f.para(x-195,ay+104,e['h'],30,390,COR if last else WH,lh=1.25,bold=True)
        f.para(x-195,ay+156,e['t'],28,390,WH,lh=1.3)
    board(f,50,715,1950,935)
    f.text(90,755,D['b_head'],30,WH,'lm',bold=True)
    for (b,y,col) in ((D['b1'],790,DIM),(D['b2'],866,TEAL)):
        f.text(90,y+24,b['d'],28,WH,'lm',bold=True)
        x=330
        for n in b['l']:
            x=chip(f,x,y,n,28,col,'#1C1C1E',padx=14,pady=7,r=4)+16
    notes(f,D['notes'],60,955,28,1880,WH,lh=1.28)
    return f
