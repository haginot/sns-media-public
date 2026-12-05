from hx import *
SL='35-nvidia-huggingface'
BG='#F2EFE8'; INK='#1C1D22'; COP='#B56A3A'; SLATE='#4A5560'; PALE='#E4DFD4'; CARD='#FBF9F4'; HATCH='#C48A60'; GREY='#6A6E74'; MAXC='#8A5A38'
def deco(f):
    # model-card ruled boxes + index tabs (new world; no brand green)
    f.rect(0,0,2000,22,fill=PALE)
    for x,lab in ((80,'A'),(200,'B'),(320,'C'),(1680,'A'),(1800,'B'),(1920,'C')):
        f.rect(x,0,x+90,28,fill=CARD,outline=SLATE,width=2,r=4)
        f.text(x+45,14,lab,28,SLATE,'mm',bold=True)
    for y in (1088,1104,1120):
        f.line(40,y,1960,y,PALE,1)
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,40,36,INK,maxw=1860)
    f.text(70,200,'ブログの総額',28,SLATE,'lt',bold=True)
    f.text(70,236,D['blog_s']+'（約129.3億ドル）',36,INK,'lt',bold=True)
    x0,x1,y,h=90,1760,360,140
    # scale so 12.9303 is near the right, stack 12.9 ends short of it
    def X(v): return x0+(x1-x0)*v/13.4
    # total marker, not aligned with stack end
    xt=X(D['blog'])
    f.line(xt,y-8,xt,y+h+24,COP,3)
    f.text(xt-8,y-44,'総額 '+D['blog_s'],28,COP,'rb',bold=True)
    xs=X(D['p']); xe=X(D['p']+D['r'])
    f.rect(x0,y,xs,y+h,fill=SLATE)
    f.rect(xs,y,xe,y+h,fill='#E8D4C4',outline=MAXC,width=3)
    f.hatch(xs+4,y+4,xe-4,y+h-4,MAXC,step=16,width=3)
    f.dashrect(xs,y,xe,y+h,MAXC,3,12,8)
    f.text((x0+xs)/2,y+h/2-16,D['lab_p'],28,'#fff','mm',bold=True)
    f.text((x0+xs)/2,y+h/2+22,'約92％（筆者計算）',28,'#F2EFE8','mm')
    # right segment may be tight — put labels above/beside
    f.text(xs,y+h+16,'最大約10億ドル（確約ではない）',28,MAXC,'lt',bold=True)
    f.text(xs,y+h+48,'約8％（筆者計算）',28,MAXC,'lt')
    f.text(xe+16,y+h/2,'2項目の和\n約129億ドル',28,SLATE,'lm') if False else None
    f.para(xe+20,y+30,'2項目の和は\n約129億ドル',28,200,SLATE,lh=1.25,bold=True)
    # axis
    ay=y+h+110
    f.line(x0,ay,X(13.4),ay,INK,2)
    for t,lab,anc in ((0,'0','mt'),(5,'5','mt'),(10,'10','mt'),(11.9,'11.9','mt'),(12.9303,'12.9303','lt')):
        x=X(t); f.line(x,ay,x,ay+8,INK,2)
        f.text(x+(8 if anc=='lt' else 0),ay+12,lab,28,GREY,anc)
    f.text(x0,ay+48,'単位：億ドル',28,GREY,'lt')
    notes(f,D['notes'],70,800,28,1860,INK,lh=1.26)
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check']); deco(f)
    title(f,D['title'],70,40,36,INK,maxw=1860)
    panels=[
        (70,'モデル',D['m_all'],D['m_nv'],D['rm'],'Hugging Face上 300万超','NVIDIAが公開 500超'),
        (1030,'データセット',D['d_all'],D['d_nv'],D['rd'],'Hugging Face上 50万','NVIDIAが公開 250超'),
    ]
    for x,kind,allv,nv,ratio,lall,lnv in panels:
        f.rect(x,175,x+900,780,fill=CARD,outline=PALE,width=3,r=12)
        f.text(x+40,205,kind,34,INK,'lt',bold=True)
        # ratio bar almost a sliver
        bx,bw,by,bh=x+40,820,300,48
        f.rect(bx,by,bx+bw,by+bh,fill=PALE)
        sl=max(6, bw*0.00017 if kind=='モデル' else bw*0.0005)
        f.rect(bx,by,bx+sl,by+bh,fill=COP)
        f.text(bx+sl+16,by+bh/2,f'NVIDIA分はごく一部　{ratio}（筆者計算）',28,INK,'lm',bold=True)
        f.text(x+40,400,lall,30,SLATE,'lt',bold=True)
        f.text(x+40,448,allv,52,INK,'lt',bold=True)
        f.text(x+40,540,lnv,30,COP,'lt',bold=True)
        f.text(x+40,588,nv,52,COP,'lt',bold=True)
        f.text(x+40,690,f'{nv} ÷ {allv} ≒ {ratio}',30,INK,'lt',bold=True)
    notes(f,D['notes'],70,820,28,1860,INK,lh=1.28)
    return f
