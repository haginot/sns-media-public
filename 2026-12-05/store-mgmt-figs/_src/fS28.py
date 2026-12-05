from sk import *
SL='S28-spencer-spirit-hottopic'
T=dict(bg='#E8E0EC',panel='#FFFCF7',ink='#2A2230',ttl='#2A2230',acc='#6B4A7A',edge='#D0C4D6',ew=2)
SEA='#8A4A38'; YR='#4A3A62'; LP='#C4A8CC'
def deco(f):
    # ticket notches and perforation
    for y in range(40,1100,50):
        f.circle(0,y,14,fill=T['bg']); f.circle(2000,y,14,fill=T['bg'])
    for y in range(20,1120,18):
        f.rect(24,y,32,y+8,fill='#C8B8D0'); f.rect(1968,y,1976,y+8,fill='#C8B8D0')
def fig1(D):
    f=new(SL,D,T,deco); panel(f,T,40,130,1400,880); panel(f,T,1430,130,1960,880)
    f.rect(80,165,110,191,fill=SEA); f.text(120,178,'季節型（筆者の分類）',28,T['ink'],'lm')
    f.rect(500,165,530,191,fill=YR); f.text(540,178,'通年型（筆者の分類）',28,T['ink'],'lm')
    vmax=1600; x0,w=420,900
    for i,(name,v,kind) in enumerate(D['rows']):
        yy=230+i*110
        col=SEA if kind=='季節型' else YR
        f.text(x0-16,yy+28,name,28,T['ink'],'rm',bold=True)
        f.rect(x0,yy,x0+w*v/vmax,yy+56,fill=col)
        f.text(x0+w*v/vmax+12,yy+28,D['sub'][i],30,T['ink'],'lm',bold=True)
    f.text(80,820,D['her'],28,T['ink'],'lm')
    f.text(1765,220,'合計（筆者計算）',28,T['ink'],'mm')
    f.text(1765,280,f"{D['sum']:,}",54,T['ink'],'mm',bold=True)
    f.text(1765,340,'下限値の合計',28,T['ink'],'mm')
    f.text(1765,430,D['co'],28,T['ink'],'mm',bold=True)
    f.rect(1500,500,1890,560,fill=SEA)
    f.text(1695,530,f"季節型 {D['sea'][0]:,}（{D['sea'][1]}）",28,'#FFFCF7','mm',bold=True)
    f.rect(1500,580,1890,640,fill=YR)
    f.text(1695,610,f"通年型 {D['yr'][0]:,}（{D['yr'][1]}）",28,'#FFFCF7','mm',bold=True)
    f.text(1695,710,'時点は揃っていない。',28,T['ink'],'mm')
    f.text(1695,750,'「超」の下限値。',28,T['ink'],'mm')
    foot(f,T,D['notes'],y=910)
    return f
def fig2(D):
    f=new(SL,D,T,deco); panel(f,T,40,175,1320,860); panel(f,T,1350,175,1960,860)
    z=720; s=0.30
    f.line(120,z,1260,z,T['ink'],3)
    cx=400; v=D['before'][1]
    f.rect(cx-90,z-v*s,cx+90,z,fill=YR)
    f.text(cx,z-v*s-10,'650超',34,T['ink'],'mb',bold=True)
    f.text(cx,(z+z-v*s)/2,"Spencer's",28,'#FFFCF7','mm',bold=True)
    for j,l in enumerate(f.wrap(D['before'][0],28,360)): f.text(cx,z+16+j*34,l,28,T['ink'],'mt',bold=True)
    cx=980; run=0
    cols=[YR,'#6B4A7A','#8A6A9A']
    for k,(name,val) in enumerate(D['after']):
        f.rect(cx-90,z-(run+val)*s,cx+90,z-run*s,fill=cols[k])
        f.text(cx,z-(run+val/2)*s,f'{name} {val}',28,'#FFFCF7','mm',bold=True)
        run+=val
    f.text(cx,z-run*s-12,f"{D['aftert']:,}",36,T['ink'],'mb',bold=True)
    chip(f,680,280,D['x'],30,YR,fg='#FFFCF7',anchor='m')
    f.text(cx,z+16,'買収後の通年型（下限値の合計）',28,T['ink'],'mt',bold=True)
    f.text(1655,230,D['done'],28,T['ink'],'mm',bold=True)
    f.text(1655,300,'下限値と会社概要',28,T['ink'],'mm')
    vmax=1000; y=380
    for i,(lab,v) in enumerate(D['cmp']):
        for j,l in enumerate(f.wrap(lab,28,500)):
            f.text(1655,y+j*34,l,28,T['ink'],'mm')
        bw=400*v/vmax
        f.rect(1655-bw/2,y+70,1655+bw/2,y+126,fill=YR if i==0 else LP)
        f.text(1655,y+98,f'{v}',34,'#FFFCF7' if i==0 else T['ink'],'mm',bold=True)
        y+=200
    f.text(1655,790,'季節型を含む合計 3,139',28,T['ink'],'mm',bold=True)
    foot(f,T,D['notes'],y=900)
    return f
