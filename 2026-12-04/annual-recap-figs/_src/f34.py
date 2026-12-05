from hx import *
SL='34-shell-tristar'
BG='#EFE8DA'; INK='#2A2E26'; FOR='#3E5A3C'; ADD='#6A8A4E'; SAND='#D8C9A8'; PALE='#F7F1E6'; GREY='#6E7268'; DL='#5A4A32'; DLADD='#8A7048'
def deco(f):
    # fuel-hose coil arcs on pale sand (new world; not a logo)
    f.rect(0,0,2000,20,fill=SAND); f.rect(0,1105,2000,1125,fill=SAND)
    for cx,cy,r in ((80,80,48),(1920,80,48),(80,1045,48),(1920,1045,48)):
        for i in range(3):
            f.circle(cx,cy,r-i*12,outline=FOR,width=3)
        f.circle(cx+r-6,cy,8,fill=FOR)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    chip(f,70,170,'550 ÷ 230 ＝ 約2.4倍（筆者計算）',28,FOR,'#fff',padx=14,pady=6)
    yb,yt=820,260
    def Y(v): return yb-(yb-yt)*v/550
    f.line(280,yt,280,yb,INK,2)
    for t in (0,230,320,550):
        y=Y(t); f.line(272,y,280,y,INK,2)
        f.text(264,y,str(t) if t else '0',28,GREY,'rm')
    f.text(280,yt-8,'拠点',28,GREY,'rb')
    # left pre
    x=480; w=280
    f.rect(x,Y(D['pre']),x+w,yb,fill=FOR)
    f.text(x+w/2,Y(D['pre'])-14,'約230',36,INK,'mb',bold=True)
    f.para(x+w/2,yb+16,'買収前（筆者推計）\n約230拠点',28,280,INK,lh=1.25,bold=True,anchor='c')
    # right stacked
    x=1100
    y_pre=Y(D['pre']); y_post=Y(D['post'])
    f.rect(x,y_pre,x+w,yb,fill=FOR)
    f.rect(x,y_post,x+w,y_pre,fill=ADD)
    f.text(x+w/2,(y_pre+yb)/2,'約230',32,'#fff','mm',bold=True)
    f.text(x+w/2,(y_post+y_pre)/2,'＋320',32,'#fff','mm',bold=True)
    f.text(x+w/2,y_post-14,'約550',36,INK,'mb',bold=True)
    f.para(x+w/2,yb+16,'完了後の自社保有\n約550拠点',28,300,INK,lh=1.25,bold=True,anchor='c')
    notes(f,D['notes'],70,940,28,1860,INK,lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,36,38,INK,maxw=1860)
    groups=[
        (220,D['lab_own'],D['own0'],D['own1'],D['own_add'],FOR,ADD,'約230','約550','＋320'),
        (680,D['lab_dl'],D['dl0'],D['dl1'],D['dl_add'],DL,DLADD,'約100','約650','＋552'),
    ]
    x0,x1=520,1680
    xmax=650
    def X(v): return x0+(x1-x0)*v/xmax
    f.line(x0,200,x0,820,INK,2)
    for t in (0,100,230,320,550,650):
        x=X(t); f.line(x,200,x,208,GREY,2)
        f.text(x,188,str(t),28,GREY,'mb')
    f.text(x1+16,188,'拠点',28,GREY,'lb')
    for y,lab,v0,v1,add,c0,c1,s0,s1,sadd in groups:
        f.text(70,y+70,lab,32,INK,'lm',bold=True)
        # before
        f.rect(x0,y,X(v0),y+88,fill=c0)
        f.text(X(v0)+16,y+44,s0+'（筆者推計）',28,INK,'lm',bold=True)
        f.text(90,y+44,'買収前',28,GREY,'lm')
        # after stacked
        y2=y+120
        f.rect(x0,y2,X(v0),y2+88,fill=c0)
        f.rect(X(v0),y2,X(v1),y2+88,fill=c1)
        f.text((x0+X(v0))/2,y2+44,s0,28,'#fff','mm',bold=True)
        mid=(X(v0)+X(v1))/2
        f.text(mid,y2+44,sadd,28,'#fff','mm',bold=True)
        f.text(X(v1)+16,y2+44,s1+'（完了後）',28,INK,'lm',bold=True)
        f.text(90,y2+44,'完了後',28,GREY,'lm')
    notes(f,D['notes'],70,900,28,1860,INK,lh=1.28)
    return f
