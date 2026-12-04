from hx import *
SL='23-kornferry-ams'
BG='#ECEEF1'; PAPER='#FFFFFF'; INK='#1E2330'; CORAL='#E8604C'; MUS='#E8B33A'; SKY='#3F9AD4'; VIO='#6A4FB3'; GREY='#8D96A6'
def frame(f,D):
    f.rect(0,0,170,H,fill='#DDE0E6')
    for y in (160,540,920): f.circle(84,y,26,fill=BG,outline='#B0B6C2',width=4)
    f.rect(170,0,W-70,H,fill=PAPER)
    # index tabs right
    for i,c in enumerate((CORAL,MUS,SKY,VIO)):
        f.rect(W-70,120+i*230,W,120+i*230+170,fill=c,r=18)
    f.rect(W-90,0,W-70,H,fill=PAPER)
    title(f,D['title'],210,44,44,INK,maxw=1660)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.rect(210,176,1000,228,fill=INK,r=10); f.text(232,202,D['tag'],32,'#fff','lm',bold=True)
    x0=220; k=1480/11.36; y=430; h=170
    cols=(SKY,VIO,MUS); xs=[]; xx=x0
    for p,c in zip(D['parts'],cols):
        w=p['v']*k
        f.rect(xx,y,xx+w,y+h,fill=c,outline=INK,width=4)
        tc='#fff' if c!=MUS else INK
        f.text(xx+w/2,y+46,p['name'],28,tc,'mm',bold=True)
        f.text(xx+w/2,y+98,p['txt'],38,tc,'mm',bold=True)
        f.text(xx+w/2,y+140,p['sub'],26 if False else 28,tc,'mm')
        xs.append((xx,xx+w)); xx+=w
    # cash bracket
    ca,cb=xs[0][0],xs[1][1]
    f.line(ca,y-26,cb,y-26,INK,4); f.line(ca,y-26,ca,y-6,INK,4); f.line(cb,y-26,cb,y-6,INK,4)
    f.text((ca+cb)/2,y-40,D['cash_br'],32,INK,'mb',bold=True)
    # borrow tag
    bx=(xs[1][0]+xs[1][1])/2
    f.rect(bx-190,y+h+26,bx+190,y+h+74,fill=VIO,r=22); f.text(bx,y+h+50,D['borrow_tag'],30,'#fff','mm',bold=True)
    f.line(bx,y+h,bx,y+h+26,VIO,4)
    f.text(x0,y+h+112,D['vwap'],30,INK,'lm')
    f.text(x0,y+h+160,D['ref'],30,INK,'lm',bold=True)
    notes(f,D['notes'],210,830,28,1620,INK,lh=1.36)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.text(210,205,D['unit'],30,'#444','lm',bold=True)
    x0=230; k=1250/29.075; y=250
    cols={'kf':GREY,'rpo':SKY,'ams':CORAL}
    ys=[]
    for i,r in enumerate(D['rows']):
        yy=y+i*150
        f.text(x0,yy,r['name'],34,INK,'lm',bold=True); f.text(x0+f.tw(r['name'],34,True)+20,yy+2,r['sub'],28,'#444','lm')
        w=r['v']*k
        f.rect(x0,yy+26,x0+w,yy+106,fill=cols[r['kind']],outline=INK,width=4)
        f.text(x0+w+16,yy+66,r['txt'],40,INK,'lm',bold=True)
        ys.append((yy+26,yy+106,w))
    # bracket between RPO and AMS
    bx=x0+1250+260
    f.dash(x0+ys[1][2],ys[1][0]+40,bx,ys[1][0]+40,SKY,3,10,8) if False else None
    f.rect(x0+ys[2][2]+330,ys[2][0]-8,1860,ys[2][1]+8,fill='#FFF1EE',outline=CORAL,width=4) if False else None
    cy=700
    f.rect(210,cy,1840 if False else 1860,cy+160,fill='#F3F4F8',outline=INK,width=3,r=12)
    f.text(240,cy+42,D['callouts'][0],34,CORAL,'lm',bold=True)
    f.text(240,cy+104,D['callouts'][1],32,INK,'lm',bold=True)
    notes(f,D['notes'],210,900,28,1620,INK,lh=1.38)
    return f
