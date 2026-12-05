# store-mgmt kit: shared layout primitives; each fSNN supplies a theme T and a deco(f) function
from hx import *
def new(SL,D,T,deco):
    f=Fig(T['bg'],*paths(SL)); deco(f); f.need(*D['check'])
    if T.get('tbar'): f.rect(30,18,1970,104,fill=T['panel'],r=10)
    title(f,D['title'],60,38,42,T['ttl'],maxw=1860); return f
def panel(f,T,x0,y0,x1,y1,head=None):
    f.rect(x0,y0,x1,y1,fill=T['panel'],r=T.get('r',14),outline=T.get('edge'),width=T.get('ew',0))
    if head: f.text(x0+36,y0+36,head,30,T['ink'],'lm',bold=True)
def foot(f,T,lines,y=905,box=False):
    if box: f.rect(30,y-15,1970,y+40*len(lines)+5,fill=T['panel'],r=10)
    notes(f,lines,60,y,28,1880,T['ink'] if box else T['ttl'],lh=1.3)
def vbars(f,T,x0,x1,z,top,vals,labs,cols,vmax,vlabs=None,bw=None,sub=None):
    n=len(vals); step=(x1-x0)/n; bw=bw or step*0.55; s=(z-top)/vmax
    f.line(x0,z,x1,z,T['ink'],3)
    for i,v in enumerate(vals):
        cx=x0+step*(i+.5); y=z-v*s if v>=0 else z
        f.rect(cx-bw/2,min(z,z-v*s),cx+bw/2,max(z,z-v*s),fill=cols[i] if isinstance(cols,list) else cols)
        t=vlabs[i] if vlabs else f'{v:,}'
        if v>=0: f.text(cx,z-v*s-10,t,32,T['ink'],'mb',bold=True)
        else: f.text(cx,z-v*s+10,t,32,T['ink'],'mt',bold=True)
        f.text(cx,z+14 if v>=0 else z-14,labs[i],28,T['ink'],'mt' if v>=0 else 'mb',bold=True)
        if sub: f.text(cx,z+52,sub[i],28,T['ink'],'mt')
    return [x0+step*(i+.5) for i in range(n)]
def waterfall(f,T,x0,x1,z,top,steps,vmax,cols):
    n=len(steps); step=(x1-x0)/n; bw=step*0.55; s=(z-top)/vmax; run=0; out=[]
    f.line(x0,z,x1,z,T['ink'],3)
    for i,(lab,v,kind,txt) in enumerate(steps):
        cx=x0+step*(i+.5)
        if kind=='total': a,b=0,v; run=v
        else: a,b=sorted((run,run+v)); run+=v
        f.rect(cx-bw/2,z-b*s,cx+bw/2,z-a*s,fill=cols[kind if kind!='total' else 'total'] if kind!='delta' else (cols['up'] if v>0 else cols['down']))
        f.text(cx,z-b*s-10,txt,34,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(lab,28,step*0.9)): f.text(cx,z+14+j*36,l,28,T['ink'],'mt',bold=True)
        if i<n-1: f.dash(cx+bw/2,z-run*s,cx+step-bw/2,z-run*s,T['ink'],2,8,6)
def timeline(f,T,x0,x1,y,items,lw=280,color=None,open_last=False,dsz=30):
    n=len(items); xs=[x0+i*(x1-x0)/(n-1) for i in range(n)]; c=color or T['acc']
    f.line(xs[0],y,xs[-1] if not open_last else xs[-2],y,c,7)
    if open_last: f.dash(xs[-2],y,xs[-1],y,c,5,14,10)
    for i,(x,(d,t)) in enumerate(zip(xs,items)):
        last=open_last and i==n-1
        if last: f.rect(x-24,y-24,x+24,y+24,fill=T['panel'],outline=c,width=4)
        else: f.circle(x,y,16,fill=c)
        f.text(x,y-34,d,dsz,T['ink'],'mb',bold=True)
        for j,l in enumerate(f.wrap(t,28,lw)): f.text(x,y+36+j*38,l,28,T['ink'],'mt')
    return xs
def hpair(f,T,x0,y,w,vals,vmax,cols,texts,names,h=46,gap=10):
    for k,(v,c,t,nm) in enumerate(zip(vals,cols,texts,names)):
        yy=y+k*(h+gap); f.text(x0-16,yy+h/2,nm,28,T['ink'],'rm',bold=True)
        f.rect(x0,yy,x0+w*v/vmax,yy+h,fill=c); f.text(x0+w*v/vmax+12,yy+h/2,t,30,T['ink'],'lm',bold=True)

def hatchbar(f,x0,y0,x1,y1,fill,hatch,edge=None,ew=3,step=16,hw=3,r=0):
    """Forward-looking bar: fill + diagonal hatch + optional dashed edge."""
    f.rect(x0,y0,x1,y1,fill=fill,outline=edge,width=ew if edge else 0,r=r)
    f.hatch(x0+3,y0+3,x1-3,y1-3,hatch,step=step,width=hw)
    if edge: f.dashrect(x0,y0,x1,y1,edge,ew,12,8)
def vbars_mix(f,T,x0,x1,z,top,items,vmax,bw=None):
    """items: list of dicts n,v,col,lab,kind ('fact'|'plan'|'forecast'), sub optional.
    plan/forecast are hatched and dashed."""
    n=len(items); step=(x1-x0)/n; bw=bw or step*0.55; s=(z-top)/vmax
    f.line(x0,z,x1,z,T['ink'],3)
    xs=[]
    for i,it in enumerate(items):
        cx=x0+step*(i+.5); xs.append(cx)
        v=it['v']; y1=z-v*s if v>=0 else z; y0=z if v>=0 else z-v*s
        kind=it.get('kind','fact')
        if kind in ('plan','forecast','outlook'):
            hatchbar(f,cx-bw/2,min(y0,y1),cx+bw/2,max(y0,y1),it['col'],it.get('hatch',T.get('hatch','#fff')),edge=it.get('edge',T['ink']))
        else:
            f.rect(cx-bw/2,min(y0,y1),cx+bw/2,max(y0,y1),fill=it['col'])
        t=it.get('lab',f'{v:,}')
        if v>=0: f.text(cx,min(y0,y1)-10,t,32,T['ink'],'mb',bold=True)
        else: f.text(cx,max(y0,y1)+10,t,32,T['ink'],'mt',bold=True)
        f.text(cx,z+14,it['n'],28,T['ink'],'mt',bold=True)
        if it.get('sub'): f.text(cx,z+52,it['sub'],28,T['ink'],'mt')
    return xs
