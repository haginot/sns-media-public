from hx import *
SL='12-sysco-jetro'
BG='#EDEDE9'; K='#1A1A1A'; Y='#F2B705'; ST='#69727D'; PALE='#D9D9D3'
def stripe(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=Y); f.hatch(x0,y0,x1,y1,K,step=34,width=14)
def frame(f,D):
    stripe(f,0,0,W,26); stripe(f,0,H-26,W,H)
    f.rect(70,52,92,150,fill=Y,outline=K,width=3)
    title(f,D['title'],116,50,44,K,maxw=1810)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    f.rect(70,178,1250,232,fill=K); f.text(92,205,D['sub'],34,Y,'lm',bold=True)
    x0=110; wmax=1500; k=wmax/D['axis_max']
    y=310
    for r in D['rows']:
        yel=r['col']=='Y'
        f.text(x0,y,r['name'],40,K,'lm',bold=True); f.text(x0+f.tw(r['name'],40,True)+24,y+2,r['kind'],28,'#333','lm')
        w=r['pct']*k
        f.rect(x0,y+30,x0+w,y+130,fill=Y if yel else ST,outline=K,width=4)
        f.text(x0+w+18,y+80,r['txt'],54,K,'lm',bold=True)
        f.text(x0,y+160,r['sales']+'　／　'+r['eb'],30,K,'lm')
        f.text(x0,y+200,'マージン＝'+r['calc']+'（筆者計算）',28,'#444','lm')
        y+=290
    # axis ticks
    for t in (0,5,10,15):
        xx=x0+t*k; f.line(xx,890,xx,902,K,3); f.text(xx,908,f'{t}%',28,K,'ma')
    f.line(x0,890,x0+15*k,890,K,3)
    notes(f,D['notes'],70,960,28,1860,K)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    c=D['cash']; s=D['stock']
    x0=110; k=1560/290.8; y=300; h=170
    wc=c['v']*k; ws=s['v']*k
    f.rect(x0,y,x0+wc,y+h,fill=Y,outline=K,width=4)
    f.rect(x0+wc,y,x0+wc+ws,y+h,fill=BG,outline=K,width=4); f.hatch(x0+wc+3,y+3,x0+wc+ws-3,y+h-3,K,step=16,width=3)
    f.text(x0+wc/2,y+h/2-22,c['name']+'　'+c['txt'],44,K,'mm',bold=True); f.text(x0+wc/2,y+h/2+28,c['pct']+'（筆者計算）',30,K,'mm')
    # stock label above
    sx=x0+wc+ws/2
    f.line(sx,y,sx,y-34,K,3)
    f.text(sx,y-44,s['name']+'　'+s['txt'],38,K,'mb',bold=True)
    f.text(sx,y+h+14,s['pct'],32,K,'ma',bold=True)
    f.text(sx,y+h+58,'',28,K)
    f.text(x0+wc+ws,y+h+60,s['calc'],30,K,'ra')
    # total bracket
    f.line(x0,y+h+140,x0+wc+ws,y+h+140,K,4); f.line(x0,y+h+125,x0,y+h+155,K,4); f.line(x0+wc+ws,y+h+125,x0+wc+ws,y+h+155,K,4)
    f.text(x0+(wc+ws)/2,y+h+170,D['total']['txt'],48,K,'ma',bold=True)
    f.rect(x0,y+h+250,x0+1160,y+h+304,fill=K); f.text(x0+22,y+h+277,D['total']['ev'],34,Y,'lm',bold=True)
    f.text(x0+1190,y+h+277,D['pct_note'],28,'#444','lm')
    notes(f,D['notes'],70,925,28,1860,K)
    return f
