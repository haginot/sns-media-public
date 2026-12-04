from hx import *
SL='09-colowide-c-united'
BG='#F4EBDC'; ESP='#3A281D'; CAR='#B9712C'; TAN='#DCC7A2'; LINE='#CDB892'
def frame(f):
    f.rect(30,30,W-30,H-30,outline=ESP,width=3); f.rect(40,40,W-40,H-40,outline=LINE,width=2)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],70,56,44,ESP,serif=True,maxw=1840)
    f.rect(70,166,W-70,170,fill=ESP)
    base=800; n=4
    # left panel
    L0,L1=90,820; f.text(L0,205,D['head_sales'],34,ESP,bold=True)
    k=470/40000
    slot=(L1-L0)/n; bw=110
    f.line(L0,base,L1,base,ESP,3)
    for i,v in enumerate(D['sales']):
        cx=L0+slot*(i+.5); h=v*k; fc=(i==D['forecast_idx'])
        f.rect(cx-bw/2,base-h,cx+bw/2,base,fill=TAN if fc else ESP,outline=ESP,width=3)
        if fc: f.hatch(cx-bw/2+2,base-h+2,cx+bw/2-2,base-2,ESP,step=16,width=3)
        f.text(cx,base-h-8,fmt(v),30,ESP,'ms',bold=True)
    # right panel
    R0,R1=900,1930; f.text(R0,205,D['head_profit'],34,ESP,bold=True)
    f.line(870,190,870,860,LINE,3)
    z=720; k2=0.12; slot=(R1-R0)/n; bw=84
    f.line(R0,z,R1,z,ESP,3)
    for i in range(n):
        cx=R0+slot*(i+.5); fc=(i==D['forecast_idx'])
        for j,(v,col) in enumerate(((D['op'][i],CAR),(D['ebitda'][i],ESP))):
            x0=cx-bw-4 if j==0 else cx+4
            y0=z-max(v,0)*k2; y1=z-min(v,0)*k2
            f.rect(x0,y0,x0+bw,y1,fill=TAN if fc else col,outline=ESP,width=3)
            if fc: f.hatch(x0+2,y0+2,x0+bw-2,y1-2,col,step=14,width=3)
            lab=D['op_labels'][i] if j==0 else fmt(v)
            if v>=0: f.text(x0+bw/2,y0-8,lab,28,ESP,'ms',bold=True)
            else: f.text(x0+bw/2,y1+6,lab,28,'#9A2B1F','ma',bold=True)
    # legend
    lx=1320
    f.rect(lx,172+8,lx+28,172+36,fill=CAR,outline=ESP,width=2); f.text(lx+38,200,D['leg_op'],30,ESP,'lm')
    f.rect(lx+190,172+8,lx+218,172+36,fill=ESP,outline=ESP,width=2); f.text(lx+228,200,D['leg_eb'],30,ESP,'lm')
    f.rect(lx+380,172+8,lx+408,172+36,fill=TAN,outline=ESP,width=2); f.hatch(lx+381,181,lx+407,207,ESP,step=9,width=2); f.text(lx+418,200,D['leg_fc'],30,ESP,'lm')
    # year labels
    for (a,b) in ((L0,L1),(R0,R1)):
        s=(b-a)/n
        for i,t in enumerate(D['years']):
            for m,l in enumerate(t.split('\n')): f.text(a+s*(i+.5),818+m*34,l,28,ESP,'ma',bold=(i==3 and False))
    notes(f,D['notes'],70,945,28,1860,'#3A281D')
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); frame(f)
    title(f,D['title'],70,56,44,ESP,serif=True,maxw=1840)
    f.rect(70,166,W-70,170,fill=ESP)
    x0=90; k=1500/3185
    # panel A
    f.rect(70,190,W-70,610,fill='#EFE2CB')
    f.text(90,205,D['panelA'],34,ESP,bold=True)
    for (row,y) in ((D['mar'],262),(D['sep'],422)):
        f.text(x0,y,row['label'],32,ESP,bold=True)
        w=row['v']*k
        f.rect(x0,y+46,x0+w,y+126,fill=TAN if row is D['mar'] else CAR,outline=ESP,width=3)
        f.text(x0+w+16,y+86,row['txt'],36,ESP,'lm',bold=True)
    s=D['sep']; w=s['direct']*k; y=422
    f.rect(x0,y+46,x0+w,y+126,fill=ESP,outline=ESP,width=3)
    f.text(x0+w/2,y+86,s['direct_txt'],30,'#fff','mm',bold=True)
    # panel B
    f.text(90,665,D['panelB'],34,ESP,bold=True)
    c=D['cu']; y=720; w=c['v']*k; wd=c['direct']*k
    f.rect(x0,y,x0+wd,y+84,fill=ESP,outline=ESP,width=3)
    f.rect(x0+wd,y,x0+w,y+84,fill=TAN,outline=ESP,width=3); f.hatch(x0+wd+2,y+2,x0+w-2,y+82,CAR,step=14,width=3)
    f.text(x0+wd/2,y+42,c['direct_txt'],30,'#fff','mm',bold=True)
    fx=x0+wd+(w-wd)/2
    f.line(fx,y+84,fx,y+120,ESP,2); f.text(fx,y+124,c['fc_txt'],30,ESP,'ma',bold=True)
    f.text(x0+w+16,y+42,c['txt'],36,ESP,'lm',bold=True)
    f.text(x0+w+230,y+42,D['cu_calc'],30,'#333','lm')
        # divider
    f.dash(70,632,W-70,632,ESP,3,18,12); f.text(W-90,624,D['divider'],28,ESP,'rb',bold=True)
    notes(f,D['notes'],70,925,28,1860,ESP)
    return f
