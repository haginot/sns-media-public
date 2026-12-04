from hx import *
SL='22-yum-pizzahut-sale'
BG='#F1E4C6'; PAPER='#FBF4E2'; SEP='#4E3322'; RED='#B3262E'; TEAL='#2D6A6A'; TAN='#9A8160'; INK='#2A1C14'
def stamp(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=PAPER)
    r=9; step=34
    n=int((x1-x0)/step); off=(x1-x0-n*step)/2+step/2
    for i in range(n):
        xx=x0+off+i*step; f.circle(xx,y0,r,fill=BG); f.circle(xx,y1,r,fill=BG)
    n=int((y1-y0)/step); off=(y1-y0-n*step)/2+step/2
    for i in range(n):
        yy=y0+off+i*step; f.circle(x0,yy,r,fill=BG); f.circle(x1,yy,r,fill=BG)
    f.rect(x0+14,y0+14,x1-14,y1-14,outline=SEP,width=2)
def frame(f,D):
    title(f,D['title'],70,44,46,SEP,serif=True,maxw=1860)
    f.circle(1810,92,40,outline=RED,width=4); f.circle(1810,92,28,outline=RED,width=2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    stamp(f,70,140,1050,700)
    f.text(110,190,D['head_a'],32,SEP,'lm',bold=True)
    x0=110; wmax=900; tot=1488+1200; yb=240; hb=110
    xx=x0
    for p,c in zip(D['parts'],(TEAL,RED)):
        w=wmax*p['v']/tot
        f.rect(xx,yb,xx+w,yb+hb,fill=c,outline=INK,width=3)
        f.text(xx+w/2,yb+36,p['name'],34,'#fff','mm',bold=True); f.text(xx+w/2,yb+78,p['txt'],36,'#fff','mm',bold=True)
        sub=p['sub']
        f.para(xx+4,yb+hb+14,sub,28,w-14,INK,lh=1.3)
        xx+=w
    f.text(110,590,D['stores'],28,SEP,'lm',bold=True) if False else f.para(110,590,D['stores'],28,900,SEP,lh=1.3,bold=True)
    stamp(f,1090,140,1930,700)
    f.text(1130,190,D['head_b'],32,SEP,'lm',bold=True)
    kk=430/28.8
    for i,p in enumerate(D['per']):
        y=250+i*180
        f.text(1130,y,p['name'],30,SEP,'lm',bold=True)
        w=p['v']*kk
        f.rect(1130,y+24,1130+w,y+104,fill=(RED,TEAL)[i],outline=INK,width=3)
        f.text(1130+w+14,y+64,p['txt'],36 if i==0 else 34,INK,'lm',bold=True)
        f.text(1130,y+128,p['calc'],26 if False else 28,'#5A4636','lm')
    f.text(1130,640,D['ratio'],34,RED,'lm',bold=True)
    notes(f,D['notes'],70,740,28,1860,INK,lh=1.3,mark='※')
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    x0=120; wb=1700
    cols={'ピザハット':RED,'KFC':TEAL,'タコベル':TAN,'Habit':'#6B4C9A'}
    y=165
    for r in D['rows']:
        stamp(f,70,y-14,1930,y+226)
        f.text(110,y+36,r['head'],32,SEP,'lm',bold=True); f.text(1890,y+36,r['sub'],28,'#5A4636','rm')
        by=y+62; bh=112; xx=x0+0; den=r['den']; 
        for name,v,txt,pct in r['segs']:
            if v<0:
                continue
            w=(wb-60)*v/den
            f.rect(xx,by,xx+w,by+bh,fill=cols[name],outline=INK,width=3)
            if w>=170:
                lines=[name,txt]+([pct] if pct else [])
                n=len(lines); 
                for m,l in enumerate(lines): f.text(xx+w/2,by+bh/2+(m-(n-1)/2)*34,l,30 if m<2 else 28,'#fff','mm',bold=(m<2))
            elif w>=100:
                lines=[name,txt]+([pct] if pct else [])
                n=len(lines)
                for m,l in enumerate(lines): f.text(xx+w/2,by+bh/2+(m-(n-1)/2)*30,l,28,'#fff','mm',bold=True)
            else:
                pass
            xx+=w
        # habit marker
        for name,v,txt,pct in r['segs']:
            if name=='Habit':
                f.line(xx+3,by-6,xx+3,by+bh+10,cols['Habit'],6)
                lab='Habit '+txt+('（'+pct+'）' if (pct and v<0) else '')
                f.text(xx+3,by+bh+14,lab,28,cols['Habit'],'ra' if False else 'ra',bold=True) if False else f.text(xx-6,by+bh+14,lab+'　↑',28,cols['Habit'],'ra',bold=True)
        y+=246
    f.text(70,925-12,D['habit'],28,SEP,'lm') if False else None
    notes(f,[D['habit']]+D['notes'],70,918,28,1860,INK,lh=1.25)
    return f
