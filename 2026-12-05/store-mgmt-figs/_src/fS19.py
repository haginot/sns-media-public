from sk import *
SL='S19-donki-campus'
T=dict(bg='#FDFBF2',panel='#FFFFFF',ink='#1C2748',ttl='#1C2748',acc='#1C2748',edge='#C9CFE0',ew=2)
NV='#1C2748'; YL='#F2C230'; HL='#FBE48A'
def deco(f):
    for y in range(140,1125,48): f.line(0,y,2000,y,'#DCE3F0',2)
    f.line(110,0,110,1125,'#E9A3A3',3)
def fig1(D):
    f=new(SL,D,T,deco)
    for i,(no,n,d,a,at,it,itt,h,pay,mx,ipm) in enumerate(D['st']):
        x0=150+i*610; x1=x0+580
        panel(f,T,x0,130,x1,880); f.rect(x0,130,x1,230,fill=NV,r=14); f.rect(x0,200,x1,230,fill=NV)
        f.text(x0+30,165,f'{no}　{n}',32,'#fff','lm',bold=True); f.text(x0+30,210,d+' 開業',28,YL,'lm')
        f.text(x0+30,265,'面積',28,NV,'lm',bold=True); f.rect(x0+130,248,x0+130+a*11,282,fill=YL); f.text(x0+140+a*11,265,at,30,NV,'lm',bold=True)
        f.text(x0+30,325,'品数',28,NV,'lm',bold=True); f.rect(x0+130,308,x0+130+it*0.4,342,fill=NV); f.text(x0+140+it*0.4,325,itt,30,NV,'lm',bold=True)
        y=385
        for lab,val in (('営業時間',h),('決済',pay),('同時入店',mx or '—'),('アイテム/㎡',ipm)):
            f.text(x0+30,y,lab,28,NV,'lt',bold=True)
            for j,l in enumerate(f.wrap(val,28,340)): f.text(x0+220,y+j*38,l,28,NV,'lt')
            y+=max(1,len(f.wrap(val,28,340)))*38+30
    foot(f,T,D['notes'],y=905)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,150,130,1960,880)
    bx=420; W=1300; sc=W/799; y=260
    x=bx
    for i,(n,v) in enumerate(D['b']):
        w=v*sc; f.rect(x,y,x+w,y+140,fill=NV if i==0 else '#6A7699',outline='#fff',width=3)
        f.text(x+w/2,y+70,f'{n} {v}店',38,'#fff','mm',bold=True); x+=w
    f.text(bx-20,y+70,'PPIH',34,NV,'rm',bold=True); f.text(bx+W,y-14,D['tot'],30,NV,'rb',bold=True)
    for j,s in enumerate(D['sub']): f.text(bx,y+180+j*44,'・'+s,30,NV,'lt')
    f.rect(bx,620,bx+40,660,fill=YL,outline=NV,width=2)
    for k in range(3): f.rect(bx+60+k*22,630,bx+76+k*22,650,fill=YL,outline=NV,width=2)
    f.text(bx+140,640,D['cd'],34,NV,'lm',bold=True)
    f.text(bx+140,690,'（縮尺は合わせていない）',28,NV,'lm')
    foot(f,T,D['notes'],y=905)
    return f
