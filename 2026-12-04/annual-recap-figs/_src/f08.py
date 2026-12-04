from figlib import *
SL='08-paramount-wbd-merger'
BG='#F3EAD3'; INDIGO='#1F3A5F'; VERM='#C8412B'; SUMI='#1B1A17'; PALE='#E3D7B8'; GREY='#8A8068'
def frame(f,D):
    f.rect(24,24,W-24,H-24,outline=SUMI,width=3); f.rect(36,36,W-36,H-36,outline=PALE,width=2)
    f.rect(70,60,98,120,fill=VERM)
    f.text(120,90,D['title'],54,SUMI,anchor='lm',bold=True,serif=True)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    if D.get('subtitle'): f.text(120,142,D['subtitle'],32,'#444')
    top=330; bot=830; k=(bot-top)/D['scale_max']; bw=300
    xl=170; xr=1130
    def bar(x,side,cols):
        y=bot
        for p,c,tc in zip(side['parts'],cols,('#fff','#fff')):
            h=p['v']*k; f.rect(x,y-h,x+bw,y,fill=c,outline=SUMI,width=3)
            f.text(x+bw/2,y-h/2,p['label'],34,tc,'mm',bold=True) if False else None
            y-=h
        return y
    # left
    cols=(INDIGO,'#6C86A8')
    y=bot; ys=[]
    for p,c in zip(D['left']['parts'],cols):
        h=p['v']*k; f.rect(xl,y-h,xl+bw,y,fill=c,outline=SUMI,width=3)
        lines=p['label'].split(' ')
        f.text(xl+bw/2,y-h/2-22,lines[0],36,'#fff','mm',bold=True); f.text(xl+bw/2,y-h/2+22,lines[1],36,'#fff','mm',bold=True)
        ys.append((y-h,y)); y-=h
    f.text(xl+bw/2,220,D['left']['head'],42,SUMI,'mm',bold=True)
    f.text(xl+bw/2,y-22,D['left']['total'],34,SUMI,'ms',bold=True) if False else None
    f.text(xl+bw/2,y-16,D['left']['total'],32,SUMI,'ms',bold=True)
    # left note beside difference segment
    ny=(ys[1][0]+ys[1][1])/2
    f.line(xl+bw,ny,xl+bw+60,ny,GREY,3)
    for i,t in enumerate(D['left']['note']): f.text(xl+bw+76,ny-56+i*40,t,30,'#333',bold=(i==0))
    # right
    cols=(VERM,'#E39A86')
    y=bot; ys=[]
    for p,c in zip(D['right']['parts'],cols):
        h=p['v']*k; f.rect(xr,y-h,xr+bw,y,fill=c,outline=SUMI,width=3)
        ys.append((y-h,y)); y-=h
    ytop=y
    f.text(xr+bw/2,220,D['right']['head'],42,SUMI,'mm',bold=True)
    f.text(xr+bw/2,ytop-16,D['right']['total'],32,SUMI,'ms',bold=True)
    a=D['right']['parts'][0]['label'].split(' '); f.text(xr+bw/2,(ys[0][0]+ys[0][1])/2-22,a[0],36,'#fff','mm',bold=True); f.text(xr+bw/2,(ys[0][0]+ys[0][1])/2+22,a[1],36,'#fff','mm',bold=True)
    b=D['right']['parts'][1]['label'].split(' '); 
    # debt segment split into 新規 390 (top) and 既存 150 (bottom)
    ys1=ys[1]; h390=D['right']['sub'][0]['v']*k; h150=D['right']['sub'][1]['v']*k
    ysplit=ys1[0]+h390
    f.line(xr,ysplit,xr+bw,ysplit,SUMI,3)
    f.text(xr+bw/2,ys1[0]+h390/2-22,'借入確約','36','#000','mm') if False else None
    f.text(xr+bw/2,ys1[0]+h390/2-22,b[0],36,SUMI,'mm',bold=True); f.text(xr+bw/2,ys1[0]+h390/2+22,b[1],36,SUMI,'mm',bold=True)
    # side notes
    nx=xr+bw+60
    ny=(ys[0][0]+ys[0][1])/2
    f.line(xr+bw,ny,nx-12,ny,GREY,3)
    for i,t in enumerate(D['right']['note_new']): f.text(nx,ny-40+i*40,t,32,'#333',bold=(i==0))
    for (y0,y1_,t,i) in [(ys1[0],ysplit,D['right']['note_debt'][0],0),(ysplit,ys1[1],D['right']['note_debt'][1],1)]:
        yy=(y0+y1_)/2; f.line(xr+bw,yy,nx-12,yy,GREY,3)
        f.text(nx,yy-20,t,32,'#333',bold=True) if i==0 else None
        if i==1:
            for j,l in enumerate(f.wrap(t,32,400)): f.text(nx,yy-56+j*40,l,32,'#333',bold=True)
    f.text(120,900,D['notes'][0],30,'#222') if False else None
    yy=900
    for l in f.wrap(D['notes'][0],30,1780): f.text(120,yy,l,30,'#222'); yy+=40
    f.text(120,yy+6,D['notes'][1],30,'#444')
    f.source(D['source'],x=120,y=1060)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f,D)
    cx0=1000; half=520  # center label column 740..1260
    cl=740; cr=1260
    f.text((90+cl)/2+10,170,D['left_head'],44,INDIGO,'mm',bold=True); f.text((90+cl)/2+10,218,D['left_when'],28,'#444','mm')
    f.text((cr+1910)/2-10,170,D['right_head'],44,VERM,'mm',bold=True); f.text((cr+1910)/2-10,218,D['right_when'],28,'#444','mm')
    y=270; rh=165
    for i,r in enumerate(D['rows']):
        f.line(70,y-10,1930,y-10,PALE,3)
        # label
        ls_=r['label'].split('\n')
        for j,l in enumerate(ls_): f.text(1000,y+rh/2-len(ls_)*40/2+j*40+4,l,34,SUMI,'ma',bold=True)
        if 'l' in r:
            u=(cl-110-30)/r['scale']
            wl=r['l']*u; wr=r['r']*u; bh=70; by=y+rh/2-bh/2+ (14 if r.get('above_left') else 0)
            f.rect(cl-10-wl,by,cl-10,by+bh,fill=INDIGO,outline=SUMI,width=3); f.text(cl-30,by+bh/2,r['ll'],38,'#fff','rm',bold=True)
            f.rect(cr+10,by,cr+10+wr,by+bh,fill=VERM,outline=SUMI,width=3); f.text(cr+30,by+bh/2,r['rl'],38,'#fff','lm',bold=True)
            if r.get('above_left'):
                f.text(cl-10,by-14,r['above_left'],30,INDIGO,'rs',bold=True)
                f.dash(cl-10-wl,by-6,cl-10,by-6,INDIGO,3,8,6) if False else None
        else:
            [f.text((90+cl)/2+10,y+rh/2+(j-0.5)*46,l_,38,INDIGO,'mm',bold=True) for j,l_ in enumerate(r['text_l'].split('\n'))]; f.text((cr+1910)/2-10,y+rh/2,r['text_r'],40,VERM,'mm',bold=True)
        y+=rh
    f.line(70,y-10,1930,y-10,PALE,3)
    f.text(120,y+8,D['notes'][0],30,'#222'); f.text(120,y+52,D['notes'][1],30,'#222')
    f.source(D['source'],x=120,y=1060)
    return f
