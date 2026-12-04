from hx import *
SL='21-yamada-edion'
BG='#F7F7F4'; INK='#20262E'; DIR='#2B3A4A'; FC='#F29D1E'; GRN='#2E9E4F'; LIM='#9BCB3B'; YEL='#F6D12D'; ORG='#EE7A1C'; RED='#D6402A'
def rating(f,x,y):
    cols=(GRN,LIM,YEL,ORG,RED)
    for i,c in enumerate(cols):
        w=60+i*22
        f.poly([(x,y+i*22),(x+w,y+i*22),(x+w+14,y+i*22+10),(x+w,y+i*22+20),(x,y+i*22+20)],c)
def frame(f,D):
    f.rect(0,0,W,20,fill=INK)
    for i,c in enumerate((GRN,LIM,YEL,ORG,RED)): f.rect(W-360+i*72,0,W-360+i*72+72,20,fill=c)
    title(f,D['title'],70,48,46,INK,maxw=1860)
def arrow_label(f,x,y,w,h,text,col,tc='#fff'):
    f.poly([(x,y),(x+w,y),(x+w+28,y+h/2),(x+w,y+h),(x,y+h)],col)
    f.text(x+16,y+h/2,text,34,tc,'lm',bold=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    x0=420; k=1100/9954.0; y=250
    cols=(GRN,LIM,INK)
    for i,r in enumerate(D['rows']):
        yy=y+i*190
        arrow_label(f,70,yy+14,230 if i!=1 else 250,70,r['name'],cols[i],'#fff' if i!=1 else INK)
        wd=r['direct']*k; wf=r['fc']*k
        f.rect(x0,yy,x0+wd,yy+98,fill=DIR,outline=INK,width=3)
        f.rect(x0+wd,yy,x0+wd+wf,yy+98,fill=FC,outline=INK,width=3)
        if wd>130: f.text(x0+wd/2,yy+49,'直営 '+fmt(r['direct']),30,'#fff','mm',bold=True)
        else:
            f.line(x0+wd/2,yy,x0+wd/2,yy-18,INK,2); f.text(x0+wd/2-8,yy-22,'直営 '+fmt(r['direct']),28,INK,'rb',bold=True)
        if wf>200: f.text(x0+wd+wf/2,yy+49,'FC '+fmt(r['fc']),34,INK,'mm',bold=True)
        else:
            f.line(x0+wd+wf/2,yy+98,x0+wd+wf/2,yy+116,INK,2); f.text(x0+wd+wf/2+8,yy+120,'FC '+fmt(r['fc']),28,INK,'la',bold=True)
        f.text(x0+wd+wf+18,yy+30,r['total'],40,INK,'lm',bold=True)
        f.text(x0+wd+wf+18,yy+72,r['fcr']+'（筆者計算）',28,'#555','lm')
    ly=815
    f.rect(420,ly-14,448,ly+14,fill=DIR,outline=INK,width=2); f.text(458,ly,D['leg'][0],30,INK,'lm')
    f.rect(600,ly-14,628,ly+14,fill=FC,outline=INK,width=2); f.text(638,ly,D['leg'][1],30,INK,'lm')
    f.text(420,ly+44,D['calc'],28,'#444','lm')
    notes(f,D['notes'],70,900,28,1860,INK,lh=1.38)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    x0=420; k=1150/2485554.0; y=225
    f.text(70,y-20,D['unit'],28,'#444','lm')
    for i,r in enumerate(D['rows']):
        yy=y+i*110+(40 if i>0 else 0)
        for m,l in enumerate(r['name'].split('\n')): f.text(x0-20,yy+34+(m-0.5*(len(r['name'].split('\n'))-1))*34,l,30,INK,'rm',bold=(m==0))
        if 'stack' in r:
            a,b=r['stack']; wa=a*k; wb=b*k
            f.rect(x0,yy,x0+wa,yy+80,fill=DIR,outline=INK,width=3); f.rect(x0+wa,yy,x0+wa+wb,yy+80,fill=FC,outline=INK,width=3)
            f.text(x0+wa/2,yy+40,D['stack_lab'][0],30,'#fff','mm',bold=True); f.text(x0+wa+wb/2,yy+40,D['stack_lab'][1],28,INK,'mm',bold=True)
            f.text(x0+wa+wb+16,yy+26,r['txt'],36,INK,'lm',bold=True); f.text(x0+wa+wb+16,yy+62,'（'+r['oku']+'）',28,'#444','lm'); f.text(x0,yy+104,r['note'],28,'#444','lm')
        else:
            w=r['v']*k
            f.rect(x0,yy,x0+w,yy+80,fill='#7A8794',outline=INK,width=3)
            f.text(x0+w+16,yy+40,r['txt']+'（'+r['oku']+'）',34,INK,'lm',bold=True)
    f.text(70,825,D['conv'],28,'#444','lm')
    notes(f,D['notes'],70,875,28,1860,INK,lh=1.38)
    return f
