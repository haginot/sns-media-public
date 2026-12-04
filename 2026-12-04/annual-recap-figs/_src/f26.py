from hx import *
SL='26-fastretailing-q3'
BG='#264B7B'; TW='#2C558A'; CLOTH='#F6EFE0'; THR='#E2A23A'; INK='#14243D'; PREV='#9FB6D6'; BLU='#3D6FAE'; ORG='#F0842C'; PNK='#C65C93'; GRN='#5E9F68'
def tag(f,x0,y0,x1,y1):
    f.rect(x0,y0,x1,y1,fill=CLOTH,r=12)
    f.dashrect(x0+12,y0+12,x1-12,y1-12,THR,3,12,8)
def bg(f):
    f.hatch(0,0,2000,1125,TW,step=20,width=2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); bg(f)
    f.rect(0,0,2000,118,fill=BG); title(f,D['title'],60,34,46,'#fff',maxw=1880)
    tag(f,50,130,1190,830)
    f.text(90,172,D['head'],30,INK,'lm',bold=True)
    f.rect(90,206,126,238,fill=PREV); f.text(136,222,'前年同期（筆者計算）',28,INK,'lm')
    f.rect(470,206,506,238,fill=BLU); f.text(516,222,'当期（原文）',28,INK,'lm')
    k=0.62; x0=100; y=270
    for r in D['rows']:
        f.text(x0,y,r['name'],32,INK,'lm',bold=True); f.text(x0+f.tw(r['name'],32,True)+24,y,'（前年同期比'+r['g']+'）',28,INK,'lm')
        f.rect(x0,y+26,x0+r['prev']*k,y+62,fill=PREV); f.text(x0+r['prev']*k+12,y+44,r['prev_txt'],28,INK,'lm')
        c=ORG if r['name']=='海外ユニクロ' else BLU
        f.rect(x0,y+72,x0+r['cur']*k,y+108,fill=c); f.text(x0+r['cur']*k+12,y+90,r['cur_txt'],28,INK,'lm',bold=True)
        y+=142
    tag(f,1230,130,1950,830)
    f.para(1260,150,D['stack_title'],32,660,INK,lh=1.3,bold=True)
    base=770; kk=0.78; bx=1290; bw=130
    cols={'海外ユニクロ':ORG,'国内ユニクロ':BLU,'ジーユー':PNK,'グローバルブランド':GRN}
    ytop=base; pos={}
    for r in D['rows']:
        h=r['gain']*kk; f.rect(bx,ytop-h,bx+bw,ytop,fill=cols[r['name']],outline=INK,width=2); pos[r['name']]=(ytop-h,ytop); ytop-=h
    ly={'海外ユニクロ':None,'国内ユニクロ':None,'ジーユー':300,'グローバルブランド':250}
    for r in D['rows']:
        a,b=pos[r['name']]; mid=(a+b)/2
        ty=ly[r['name']] or mid
        if r['name']=='国内ユニクロ': ty=max(mid,360)
        f.line(bx+bw,mid,bx+bw+40,ty,INK,2)
        txt=r['name']+'　'+r['gain_txt']+(('（'+r['share']+'）') if r['share'] else '')
        f.text(bx+bw+50,ty,txt,28,INK,'lm',bold=True)
    notes(f,D['notes'],60,850,28,1880,'#fff',lh=1.28)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); bg(f)
    f.rect(0,0,2000,118,fill=BG); title(f,D['title'],60,34,46,'#fff',maxw=1880)
    base=650; H=360; bw=130; pitch=200
    cols=[PREV,BLU,ORG]
    for i,p in enumerate(D['panels']):
        x0=50+i*645; x1=x0+610
        tag(f,x0,130,x1,830)
        f.text(x0+(610)/2,170,p['name'],30,INK,'mm',bold=True) if f.tw(p['name'],30,True)<560 else f.para(x0+30,150,p['name'],30,560,INK,lh=1.25,bold=True)
        v=p['vals']; m=max(v)-p['start']; k=H/(m*1.05)
        f.line(x0+30,base,x1-30,base,INK,3)
        xs=[x0+105+j*200 for j in range(3)]
        for j,(x,val,txt) in enumerate(zip(xs,v,p['txt'])):
            h=(val-p['start'])*k
            f.rect(x-bw/2,base-h,x+bw/2,base,fill=cols[j],outline=INK,width=2)
            f.text(x,base-h-12,txt,28,INK,'mb',bold=True)
            a,b=D['labels'][j].split('\n') if '\n' in D['labels'][j] else (D['labels'][j],'')
            f.text(x,base+12,a,28,INK,'mt',bold=True)
            if b: f.text(x,base+44,b,28,INK,'mt')
        # revision chip
        h0=(v[0]-p['start'])*k; h1=(v[1]-p['start'])*k
        f.text(xs[0]+(xs[1]-xs[0])/2,base-max(h0,h1)-70-40,'増額修正 '+p['rev'],28,INK,'mb',bold=True) if False else None
        chip(f,x0+305,200,'4月→7月予想 増額修正 '+p['rev'],28,'#fff3d6',INK,padx=12,pady=6,anchor='c',outline=THR,width=3)
        f.text(xs[2],base-(v[2]-p['start'])*k-52,'7月予想との差 '+p['diff'],28,INK,'mb') if False else None
        f.text(x0+30,base+140,'実績と7月予想の差 '+p['diff'],28,INK,'lm',bold=True)
        f.text(x0+30,base+102,'縦軸の起点 '+p['start_txt'],28,INK,'lm')
    notes(f,D['notes'],60,850,28,1880,'#fff',lh=1.28)
    return f
