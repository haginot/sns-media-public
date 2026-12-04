from figlib import *
SL='03-compa-series-b'
BG='#F5F0E6'; BLUE='#2B4BD0'; ORG='#FF6A36'; INK='#14161F'; GREY='#8A8A92'
def fig1(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=BLUE)
    f.text(70,48,D['title'],60,INK,bold=True)
    bw=390; gap=62; x0=80
    def lane(y,L,col,fillc,txtc,n):
        f.rect(70,y,1930,y+360,fill='#fff',outline=col,width=4)
        f.text(100,y+20,L['tag'],42,col,bold=True)
        badge=L['badge']
        # badge sits on the header row, to the right of the lane title
        tx=100+f.tw(L['tag'],42,True)+20
        if '（' in badge and len(badge)>12:
            a,b=badge.split('（',1); b='（'+b
            badgew=max(f.tw(a,30,True),f.tw(b,28,True))+32
            f.rect(tx,y+12,tx+badgew,y+80,fill=col)
            f.text(tx+badgew/2,y+22,a,30,'#fff','ma',bold=True)
            f.text(tx+badgew/2,y+50,b,28,'#fff','ma')
        else:
            badgew=f.tw(badge,30,True)+32
            f.rect(tx,y+20,tx+badgew,y+68,fill=col)
            f.text(tx+badgew/2,y+44,badge,30,'#fff','mm',bold=True)
        by=y+124; bh=214
        for i,t in enumerate(L['boxes']):
            x=x0+30+i*(bw+gap)
            if col==ORG or True:
                pass
            f.rect(x+8,by+8,x+bw+8,by+bh+8,fill=col) if col==ORG else None
            f.rect(x,by,x+bw,by+bh,fill=fillc,outline=col,width=4)
            lines=[l for part in t.split('\n') for l in f.wrap(part,34,bw-40,bold=True)] if False else None
            ls=t.split('\n'); sz=38; tot=len(ls)*sz*1.3; yy=by+bh/2-tot/2
            for l in ls:
                bold=l.startswith('*'); l=l.lstrip('*')
                f.text(x+bw/2,yy,l,sz,txtc,'ma',bold=bold); yy+=sz*1.3
            if i<len(L['boxes'])-1:
                f.arrow(x+bw+12,by+bh/2,x+bw+gap-8,by+bh/2,col,5,22)
    lane(140,D['lane1'],GREY,'#F0EEEA','#222',3)
    lane(540,D['lane2'],BLUE,'#EEF1FF',INK,4)
    f.text(70,950,D['note'],34,'#333')
    f.source(D['source'])
    return f
def fig2(D):
    f=Fig(BG,*paths(SL)); f.need(*D['check'])
    f.rect(0,0,W,14,fill=BLUE)
    f.text(70,48,D['title'],60,INK,bold=True)
    f.text(70,134,D['unit_note'],34,'#555')
    x0=520; unit=900/D['axis_max']; y=225; bh=100; step=195
    f.line(x0,220,x0,880,INK,3)
    shades=['#2B4BD0','#6F86E6','#A3B3F0','#CBD4F7']
    for b in D['bars']:
        f.text(x0-26,y+bh/2-22,b['name'],38,INK,'rm',bold=True)
        f.text(x0-26,y+bh/2+24,b['when'],32,'#555','rm')
        if 'parts' not in b:
            w=b['v']*unit; f.rect(x0,y,x0+w,y+bh,fill=ORG)
            f.text(x0+w+22,y+bh/2,b['label'],46,INK,'lm',bold=True)
            if 'mult' in b:
                f.text(x0+w-24,y+bh/2-24,b['mult'][0],36,INK,'rm',bold=True)
                f.text(x0+w-24,y+bh/2+24,b['mult'][1],36,INK,'rm',bold=True)
        else:
            x=x0
            for i,p in enumerate(b['parts']):
                w=p['v']*unit
                fill=('#1A2F7A' if p.get('debt') else shades[i])
                f.rect(x,y,x+w,y+bh,fill=fill)
                if p.get('debt'):
                    f.hatch(x,y,x+w,y+bh,'#C9D4F5',16,3)
                if i: f.line(x,y,x,y+bh,BG,3)
                if i==0: f.text(x+w/2,y+bh/2,'1,400',40,'#fff','mm',bold=True)
                x+=w
            f.text(x+22,y+bh/2,b['label'],46,INK,'lm',bold=True)
            ly=y+bh+16
            if D.get('debt_legend'):
                # two swatches
                f.rect(x0,ly+4,x0+30,ly+34,fill='#1A2F7A'); f.hatch(x0,ly+4,x0+30,ly+34,'#C9D4F5',10,2)
                f.text(x0+42,ly,'斜線＝クレジットファシリティ（借入枠）',30,'#222')
                f.rect(x0+620,ly+4,x0+650,ly+34,fill=shades[1])
                f.text(x0+662,ly,'塗り＝株式調達（シード・プレシード）',30,'#222')
                ly+=48
            for i,p in enumerate(b['parts']):
                xx=x0; yy=ly+i*38
                fill=('#1A2F7A' if p.get('debt') else shades[i])
                f.rect(xx,yy+4,xx+28,yy+32,fill=fill)
                if p.get('debt'): f.hatch(xx,yy+4,xx+28,yy+32,'#C9D4F5',10,2)
                f.text(xx+40,yy,p['n']+'　'+p['t'],30,'#222')
        y+=step
    f.text(70,948,D['calc_note'],28,'#333')
    f.para(70,986,D['note'],28,1860,'#333',lh=1.25)
    f.source(D['source'])
    return f
