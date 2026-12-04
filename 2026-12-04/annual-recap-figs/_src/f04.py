from figlib import *
import datetime as dt
SL='04-netflix-wbd-all-cash'
BG='#F4EFE4'; INK='#16161A'; NAVY='#1F2D5A'; ORG='#F08A24'; GREY='#8A8578'; RED='#B3261E'
def film(f):
    f.rect(0,0,W,26,fill=INK)
    for x in range(20,W,50): f.rect(x,7,x+22,19,fill=BG,r=3)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); film(f)
    f.text(70,52,D['title'],54,INK,bold=True)
    f.text(70,130,D['subtitle'],34,'#555')
    lx=1200
    for t,c in zip(D['legend'],(NAVY,ORG)):
        f.rect(lx,138,lx+34,172,fill=c); f.text(lx+46,136,t,32,'#333'); lx+=46+f.tw(t,32)+50
    x0=500; unit=930/D['axis_max']
    for p in range(0,33,10):
        x=x0+p*unit; f.line(x,215,x,880,'#DAD3C2',2); f.text(x,886,f'{p}',30,'#666','ma')
    y=225; bh=90; step=165
    for b in D['bars']:
        f.text(x0-24,y+16,b['name'],38,INK,'rm',bold=True); f.text(x0-24,y+62,b['date'],30,'#555','rm')
        wc=b['cash']*unit; f.rect(x0,y,x0+wc,y+bh,fill=NAVY)
        f.text(x0+wc/2 if not b.get('stock') else x0+wc/2,y+bh/2,b['cash_label'],38,'#fff','mm',bold=True)
        end=x0+wc
        if b.get('stock'):
            ws=b['stock']*unit; f.rect(end,y,end+ws,y+bh,fill=ORG); f.text(end+ws/2,y+bh/2,b['stock_label'],34,INK,'mm',bold=True); f.line(end,y,end,y+bh,BG,3); end+=ws
        f.text(x0,y+bh+10,b['scope'],30,'#333')
        if b.get('extra'):
            bx=end+24
            f.dashrect(bx,y,1930,y+bh,GREY,3)
            f.text(bx+20,y+10,b['extra'][0],30,'#333'); f.text(bx+20,y+48,b['extra'][1],30,'#333')
        if b.get('tick'):
            f.rect(end,y-8,end+4,y+bh+8,fill=RED)
            f.text(end+30,y-6,b['tick'],32,INK,bold=True)
            f.text(end+30,y+34,b['paid'][0],28,'#333'); f.text(end+30,y+66,b['paid'][1],30,RED,bold=True)
        y+=step
    f.text(70,950,D['notes'][0],28,'#333'); f.text(70,992,D['notes'][1],28,'#333')
    f.source(D['source'])
    return f
def X(s):
    d=dt.date.fromisoformat(s)
    b1=dt.date(2025,12,1); b2=dt.date(2026,3,1)
    if d<=b2: return 120+(d-b1).days*8
    return 880+(d-b2).days*2
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); film(f)
    f.text(70,48,D['title'],54,INK,bold=True)
    ay=600
    f.text(1500,150,D['track_actual'],30,INK,bold=True)
    f.text(1500,190,'3月以降は目盛りを縮めている',28,'#555')
    lv=150
    for e in D['events']:
        x=X(e['d']); ls=e['t'].split('\n')
        f.line(x,lv+18,x,ay,INK,3); f.circle(x,ay,9,fill=INK)
        for j,l in enumerate(ls): f.text(x+12,lv+j*38,l,30,INK,bold=('解除' in e['t'] or '完了' in e['t']))
        lv+=len(ls)*38+14
    # axis
    f.line(100,ay,860,ay,INK,4); f.line(880,ay,1900,ay,INK,4)
    f.text(870,ay,'╱╱',30,GREY,'mm')
    for lab,d_ in [('2025年12月','2025-12-01'),('2026年1月','2026-01-01'),('2月','2026-02-01'),('3月','2026-03-01'),('6月','2026-06-01'),('9月','2026-09-01'),('12月','2026-12-01'),('2027年3月','2027-03-01'),('6月','2027-06-01')]:
        x=X(d_); f.line(x,ay,x,ay+14,INK,3); f.text(x,ay+20,lab,28,'#444','ma')
    # plan track
    py=690
    f.text(70,py-30,D['track_plan'],30,GREY,bold=True)
    pv=D['plan_vote']; xv=X(pv['d']); f.dash(xv,ay+50,xv,py+50,GREY,3,10,8)
    f.text(xv-14,py+10,pv['t'],30,'#555','ra')
    b=D['plan_band']; x1=X(b['from']); x2=X(b['to'])
    f.rect(x1,py,x2,py+84,fill='#E9E3D3'); f.dashrect(x1,py,x2,py+84,GREY,3)
    a_,b_=b['t'].split(' ',1)
    f.text((x1+x2)/2,py+10,a_,28,INK,'ma',bold=True); f.text((x1+x2)/2,py+46,b_,28,INK,'ma',bold=True)
    f.text(x2,py+94,b['sub'],28,'#555','ra')
    f.text(1900,py-34,D['endate'],28,'#444','ra') if False else None
    # bridge
    by=1040; k=0.28
    f.text(70,786,D['bridge_title'],32,INK,bold=True)
    f.line(100,by,1900,by,INK,3)
    pts=D['bridge']
    for i,p in enumerate(pts):
        x=X(p['d']); y=by-p['v']*k
        xn=X(pts[i+1]['d']) if i+1<len(pts) else 1900
        f.line(x,y,xn,y,NAVY,6)
        if i+1<len(pts): f.line(xn,y,xn,by-pts[i+1]['v']*k,NAVY,6)
        if p['v']: f.text(x+8,y-12,str(p['v']),36,NAVY,'ls',bold=True)
        else: f.text(x+10,y-12,'0',36,NAVY,'ls',bold=True)
        f.circle(x,y,8,fill=NAVY)
    # notes
    ny=820
    f.text(960,ny,D['bridge_notes'][0],28,'#333')  if False else None
    yy=872
    for t_ in D['bridge_notes']:
        for l in f.wrap(t_,28,930): f.text(960,yy,l,28,'#222'); yy+=35
        yy+=6
    f.text(1900,py+132,D['endate'],28,'#444','ra')
    f.source(D['source'])
    return f
