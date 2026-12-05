from hx import *
SL='41-house-ichibanya'
BG='#F3F0E8'; INK='#2A241C'; NAVY='#1F4A6E'; BRICK='#8B3A2A'; GOLD='#C48A3A'
FOG='#E4DCCE'; PALE='#F8F4EC'; GREY='#5C564C'
def deco(f):
    # share-certificate perforation + bid-form checkbox ticks (unused world)
    f.rect(0,0,2000,18,fill=FOG); f.rect(0,1107,2000,1125,fill=FOG)
    for x in range(28,1972,22):
        f.circle(x,9,3,fill=NAVY)
        f.circle(x,1116,3,fill=NAVY)
    for x,y in ((36,48),(1964,48),(36,1078),(1964,1078)):
        f.rect(x-10,y-10,x+10,y+10,outline=NAVY,width=3)
        f.line(x-5,y,x+5,y,NAVY,3); f.line(x,y-5,x,y+5,NAVY,3)
def stamp(f,x,y,s):
    f.dashrect(x,y,x+f.tw(s,28,True)+28,y+44,BRICK,3,8,6)
    f.text(x+14,y+22,s,28,BRICK,'lm',bold=True)
def box(f,x0,y0,x1,y1,fill,title,lines,fg=INK):
    f.rect(x0,y0,x1,y1,fill=fill)
    f.hatch(x0+4,y0+4,x1-4,y1-4,'#E8D8C0',step=16,width=2)
    f.dashrect(x0,y0,x1,y1,NAVY,3,10,7)
    f.text((x0+x1)/2,y0+28,title,28,fg,'mm',bold=True)
    yy=y0+56
    for ln in lines:
        f.text((x0+x1)/2,yy,ln,28,fg,'mm')
        yy+=32
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    stamp(f,70,118,'予定・12/4時点でTOB未開始')
    # four downward/rightward steps
    xs=[70,545,1020,1495]; w=435; y0,y1=190,430
    steps=[
        (NAVY,'#F4F7FA','① KJ011によるTOB',['1,250円／株','買い手：KJ011','売り手：応募株主']),
        (GOLD,'#F8F3E6','② 株式併合',['成立・決済後に','取得し切れなければ','端数が残る割合で実施']),
        (NAVY,'#F4F7FA','③ 増資と分配可能額',['KJ011が引受人','の第三者割当増資','と分配可能額の確保']),
        (BRICK,'#F8EFEA','④ 自己株式取得',['873円／株（併合前換算）','買い手：壱番屋','売り手：ハウス（端数除く）']),
    ]
    for i,(col,fill,ttl,lns) in enumerate(steps):
        x=xs[i]
        box(f,x,y0,x+w,y1,fill,ttl,lns)
        if i<3:
            f.arrow(x+w+4,(y0+y1)/2,xs[i+1]-8,(y0+y1)/2,NAVY,4,16)
    # side facts under the flow
    f.rect(70,460,1930,760,fill=PALE)
    f.dashrect(70,460,1930,760,GREY,2,10,7)
    rows=[
        'ハウス保有 81,411,000株（51.00％、併合前）はTOBに応募しない契約。自己株式取得の対象は併合に伴う端数を除く保有分。端数はKJ011が取得する扱い。',
        '壱番屋とハウスを除く未応募株主への端数処理の交付額は、併合前の保有株数×TOB価格と同額になる予定。',
        '会社説明：ハウスの税引後手取りが、TOBに応募する場合と同等になるよう自己株式取得価格を設定した。',
        '筆者計算（税引前）：873円 ÷ 1,250円 × 100 ＝ 69.84％。',
    ]
    yy=480
    for r in rows:
        yy=f.para(90,yy,'・'+r,28,1800,INK,lh=1.28)+8
    notes(f,D['notes'],70,790,28,1860,INK,lh=1.22)
    f.source('出典：壱番屋・ハウス食品グループ本社・KJ011の開示。価格比は筆者計算。',GREY,1080)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,28,36,INK,maxw=1860)
    D1='#1F4A6E'; D1b='#5A7FA0'; O1='#8B3A2A'; O1b='#C47A4A'
    ymax=1600
    def H(v): return v/ymax*540
    base=800
    # shared axis at far left
    ax=120
    for tck in (0,400,800,1200,1600):
        y=base-H(tck)
        f.line(ax,y,1860,y,FOG,2)
        f.text(ax-12,y,f'{tck:,}',28,GREY,'rm')
    # left
    lx,lw=280,260
    f.text(lx+lw/2,128,'2026年10月末',28,INK,'mm',bold=True)
    f.text(lx+lw/2,160,'地域別・全業態',28,GREY,'mm')
    y=base
    f.rect(lx,y-H(1231),lx+lw,y,fill=D1)
    f.text(lx+lw/2,y-H(1231)/2,'国内本体 1,231店',28,'#fff','mm',bold=True)
    y-=H(1231)
    f.rect(lx,y-H(63),lx+lw,y,fill=D1b)
    f.text(lx+lw+16,y-H(63)/2,'国内子会社 63店',28,D1,'lm',bold=True)
    y-=H(63)
    f.rect(lx,y-H(223),lx+lw,y,fill=O1)
    f.text(lx+lw/2,y-H(223)/2,'海外 223店',28,'#fff','mm',bold=True)
    f.text(lx+lw/2,base-H(1517)-24,'合計 1,517店',28,INK,'mm',bold=True)
    f.text(lx+lw/2,base+40,'国内 1,294店（筆者計算）',28,D1,'mm',bold=True)
    # right
    rx,rw=1180,260
    f.text(rx+rw/2,128,'2026年2月末',28,INK,'mm',bold=True)
    f.text(rx+rw/2,160,'運営形態別・全業態',28,GREY,'mm')
    segs=[(167,D1,'国内直営 167店','#fff',True),
          (1118,D1b,'国内FC 1,118店',INK,True),
          (85,O1,'海外直営 85店',O1,False),
          (133,O1b,'海外FC 133店',INK,True)]
    y=base
    for v,col,lab,fg,inside in segs:
        f.rect(rx,y-H(v),rx+rw,y,fill=col)
        if inside and H(v)>50:
            f.text(rx+rw/2,y-H(v)/2,lab,28,fg,'mm',bold=True)
        else:
            f.text(rx+rw+16,y-H(v)/2,lab,28,col,'lm',bold=True)
        y-=H(v)
    tot=167+1118+85+133
    f.text(rx+rw/2,base-H(tot)-24,f'合計 {tot:,}店',28,INK,'mm',bold=True)
    notes(f,D['notes'],70,870,28,1860,INK,lh=1.2)
    f.source('出典：壱番屋の開示（10月度月次、2026年2月末の全業態集計）。国内合計は筆者計算。',GREY,1080)
    return f
