from hx import *
SL='31-yardstik-funding'
BG='#D9F0E9'; TEAL='#0E7C7B'; DK='#0B3B3A'; WHT='#FFFFFF'; COR='#FF6B57'; MINT='#8FD3C3'; GREY='#9AA5A5'
def bars(f,x0,y0,x1,y1,seed=3):
    n=int((x1-x0)/6); v=seed
    x=x0
    while x<x1:
        v=(v*37+11)%7; w=2+v%3
        f.rect(x,y0,min(x+w,x1),y1,fill=DK); x+=w+3+(v%2)*2
def card(f,x0,y0,x1,y1,head):
    f.rect(x0,y0,x1,y1,fill=WHT,r=26); f.rect(x0,y0,x1,y0+78,fill=TEAL,r=26); f.rect(x0,y0+40,x1,y0+78,fill=TEAL)
    f.rect((x0+x1)/2-50,y0+14,(x0+x1)/2+50,y0+34,fill=BG,r=10)
    f.text(x0+34,y0+120,head,32,DK,'lm',bold=True)
    bars(f,x0+34,y1-38,x1-34,y1-14)
def avatar(f,cx,cy,r,col=MINT):
    f.circle(cx,cy-r*0.25,r*0.42,fill=col); f.poly([(cx-r*0.9,cy+r*0.9),(cx-r*0.7,cy+r*0.35),(cx+r*0.7,cy+r*0.35),(cx+r*0.9,cy+r*0.9)],col)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    title(f,D['title'],60,36,44,DK,maxw=1880)
    card(f,50,130,1100,860,D['left_head']); card(f,1140,130,1950,860,D['right_head'])
    base=720; k=380/30.0; bw=150; xs=[185,430,675,920]
    f.line(100,base,1050,base,DK,3)
    for x,r in zip(xs,D['rounds']):
        h=r['v']*k; c=COR if r['n']=='シリーズB' else TEAL
        f.rect(x-bw/2+30,base-h,x+bw/2+30,base,fill=c)
        f.text(x+30,base-h-10,r['t'],32,DK,'mb',bold=True)
        f.text(x+30,base+12,r['n'],28,DK,'mt',bold=True); f.text(x+30,base+46,r['d'],28,DK,'mt')
    chip(f,90,288,D['mult'],28,DK,'#fff',padx=14,pady=6)
    # stacked
    k2=370/65.0; bx=1200; bw2=130; y=700
    cols=[TEAL,'#3DA8A0','#6CC5B8',COR,GREY]
    tops=[]
    for s,c in zip(D['stack'],cols):
        h=s['v']*k2; f.rect(bx,y-h,bx+bw2,y,fill=c,outline=DK,width=2)
        if s['n']=='内訳未確認': f.hatch(bx+2,y-h+2,bx+bw2-2,y-2,'#E6EBEB',step=12,width=3)
        tops.append((s,y-h,y)); y-=h
    ly=[ (t[1]+t[2])/2 for t in tops]
    # spread labels
    pos=[]; 
    for i,v in enumerate(ly):
        if pos and pos[-1]-v<40: v=pos[-1]-40
        pos.append(v)
    for (s,a,b),m,p in zip(tops,ly,pos):
        f.line(bx+bw2,m,bx+bw2+30,p,DK,2)
        f.text(bx+bw2+40,p,s['n']+'　'+s['t'],28,DK,'lm',bold=True)
    f.text(bx+bw2/2,y-12,'累計 6,500万ドル',32,DK,'mb',bold=True) if False else f.text(bx,y-14,'累計 6,500万ドル',32,DK,'lb',bold=True)
    notes(f,D['notes'],60,885,28,1880,DK,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    title(f,D['title'],60,36,44,DK,maxw=1880)
    card(f,50,130,1950,860,'')
    ax0=330; ax1=1850; x12=1120
    # 12 month band
    f.line(ax0,282,x12,282,COR,6); f.line(ax0,270,ax0,294,COR,6); f.line(x12,270,x12,294,COR,6)
    f.text((ax0+x12)/2,262,D['span'],32,COR,'mb',bold=True)
    f.text(ax0,304,'採用日',28,DK,'mt',bold=True); f.text(x12,304,'12か月',28,DK,'mt',bold=True)
    f.text(ax1,304,D['axis']+' →',28,DK,'rt')
    # row1
    y1=430
    f.text(90,y1,D['row1'],32,DK,'lm',bold=True) if False else f.text(ax0,y1-62,D['row1'],32,DK,'lm',bold=True)
    f.circle(ax0,y1,14,fill=DK)
    chip(f,ax0+26,y1-24,D['row1_chip'],28,DK,'#fff',padx=12,pady=4)
    f.dash(ax0+330,y1,ax1,y1,GREY,5,16,12)
    f.text((ax0+330+ax1)/2,y1-18,D['row1_gap'],28,'#566',"mb")
    # row2
    y2=585
    f.text(ax0,y2-62,D['row2'],32,TEAL,'lm',bold=True)
    f.line(ax0,y2,ax1,y2,TEAL,10)
    f.circle(ax0,y2,14,fill=TEAL)
    xs=[ax0+360,ax0+800,ax0+1300]
    for x,m in zip(xs,D['mons']):
        f.circle(x,y2,18,fill=WHT,outline=TEAL,width=6)
        f.text(x,y2+34,m,28,DK,'mt',bold=True)
    # ratio bar
    yr=735
    f.text(100,yr-12,D['ratio_head'],30,DK,'lm',bold=True)
    f.rect(100,yr+14,800,yr+66,fill=WHT,outline=DK,width=3); f.rect(100,yr+14,100+700*0.43,yr+66,fill=COR)
    f.text(100+700*0.43+14,yr+40,'43%',40,DK,'lm',bold=True)
    yy=yr-12
    for l in D['ratio_note'].split('\n'): f.text(960,yy+10,l,28,DK,'lm'); yy+=40
    notes(f,D['notes'],60,885,28,1880,DK,lh=1.28)
    return f
