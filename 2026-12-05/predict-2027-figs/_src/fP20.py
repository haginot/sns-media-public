from sk import *
SL='P20-nitori'
T=dict(bg='#F0F2F4',panel='#F7F8FA',ttl='#1B3040',ink='#1B3040',acc='#2A7A6E',hatch='#C9D6D2',r=12,edge='#C8D0D4')
def deco(f):
    # allen-key hex outlines + cam-lock dots (furniture hardware, not store worlds)
    f.rect(0,0,2000,14,fill='#1B3040')
    for x in range(40,1960,90):
        f.circle(x,32,8,outline='#2A7A6E',width=2)
        f.circle(x,32,2,fill='#2A7A6E')
    for x in range(60,1940,120):
        f.line(x,1105,x+20,1118,T['ink'],2)
        f.line(x+20,1118,x+40,1105,T['ink'],2)
        f.line(x+40,1105,x,1105,T['ink'],2)
def fig1(D):
    f=new(SL,D,T,deco)
    # horizontal waterfall 860 +26 -12 =874, then +24 -18 =880
    # scale 850-890? Better 820-900 or 0-900 with cropped? Count charts prefer 0 baseline but 860-880 on 0 would be a tiny sliver. Brief is a waterfall of store counts; a cropped axis must be labeled. I'll use 800-900 and label the crop.
    x0,x1=280,1700
    lo,hi=800,900
    def X(v): return x0+(x1-x0)*(v-lo)/(hi-lo)
    y=260
    f.text(80,150,'国内グループ全業態。軸は800〜900店（途中から表示）。',28,T['ink'],'lt')
    # 期首
    f.rect(X(800),y,X(860),y+90,fill='#1B3040')
    f.text(X(830),y+45,'期首 860店',28,'#fff','mm',bold=True)
    # +26
    f.rect(X(860),y,X(886),y+90,fill='#2A7A6E')
    f.text(X(873),y-16,'出店 ＋26店',28,T['ink'],'mb',bold=True)
    # -12  from 886 to 874
    f.rect(X(874),y,X(886),y+90,fill='#8A4A3A')
    f.text(X(880),y+110,'退店 −12店',28,T['ink'],'mt',bold=True)
    # 中間期末 874
    f.rect(X(800),y+200,X(874),y+290,fill='#1B3040')
    f.text(X(837),y+245,'中間期末 874店',28,'#fff','mm',bold=True)
    f.text(X(874)+12,y+245,'純増 14店',28,T['ink'],'lm',bold=True)
    # remaining hatched to 880: +24 to 898 then -18 to 880? Visual waterfall:
    # from 874 +24 = 898, then -18 = 880
    hatchbar(f,X(874),y+200,X(898),y+290,T['panel'],T['hatch'],edge=T['acc'])
    f.text(X(886),y+184,'残り出店 ＋24店（筆者計算）',28,T['ink'],'mb',bold=True)
    hatchbar(f,X(880),y+200,X(898),y+290,'#F3E8E4','#E2C8C0',edge='#8A4A3A')
    f.text(X(889),y+310,'残り退店 −18店（筆者計算）',28,T['ink'],'mt',bold=True)
    # 期末 outline
    f.dash(X(880),y+340,X(880),y+420,T['acc'],3,8,6)
    hatchbar(f,X(800),y+360,X(880),y+450,T['panel'],T['hatch'],edge=T['acc'])
    f.text(X(840),y+405,'期末 880店（会社計画）',28,T['ink'],'mm',bold=True)
    f.text(X(880)+12,y+405,'純増 6店（筆者計算）',28,T['ink'],'lm',bold=True)
    f.text(80,740,'通期会社計画は出店50店・退店30店・純増20店。中間期までの実績は塗り、残りは輪郭と斜線。',28,T['ink'],'lt')
    foot(f,T,D['notes'],y=800)
    return f
def fig2(D):
    f=new(SL,D,T,deco)
    # two months, three metrics, same scale, dots
    f.text(80,145,'上段：既存店前年比（公表値の丸め）。下段は筆者予想で、将来の数値は置かない。',28,T['ink'],'lt')
    x0,x1=500,1500
    def X(v): return x0+(x1-x0)*(v-94)/10.0  # 94-104
    rows=[
        (250,'2026年10月', [('客数',101.6,'#1B3040'),('客単価',96.1,'#8A4A3A'),('売上高',97.6,'#2A7A6E')]),
        (390,'2026年11月', [('客数',102.4,'#1B3040'),('客単価',100.1,'#8A4A3A'),('売上高',102.4,'#2A7A6E')]),
    ]
    f.line(X(94),210,X(104),210,T['ink'],2)
    f.dash(X(100),210,X(100),470,T['acc'],3,8,6)
    f.text(X(100)+16,200,'前年 100％',28,T['ink'],'lm',bold=True)
    for y,name,pts in rows:
        f.text(x0-16,y+30,name,28,T['ink'],'rm',bold=True)
        f.line(X(94),y+30,X(104),y+30,'#C8D0D4',2)
        # offset labels so equal values (11月 客数=売上高 102.4％) do not stack
        placed=[]
        for lab,v,c in pts:
            f.circle(X(v),y+30,10,fill=c)
            above = v>=100
            # if another label already at nearly the same x, flip side
            if any(abs(v-pv)<2.0 for pv,_,_,_ in placed):
                above = not above
            yy = y+8 if above else y+58
            f.text(X(v),yy,f'{lab} {v}％',28,T['ink'],'mm',bold=True)
            placed.append((v,lab,above,yy))
    # 11月 客数 and 売上 both 102.4 - THEY OVERLAP on the same x! Need to offset labels.
    # I'll fix after if needed - 客数 102.4 and 売上高 102.4 are the SAME value. Must stack labels.
    chip(f,80,500,'客数増が続く場合（筆者予想）',28,T['acc'],'#fff',padx=12,pady=5)
    hatchbar(f,80,550,960,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(110,590,'客単価が前年並み',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('既存店売上は前年を上回りやすい。',28,800)):
        f.text(110,640+j*36,l,28,T['ink'],'lt')
    chip(f,110,720,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    hatchbar(f,1040,550,1920,800,T['panel'],T['hatch'],edge=T['acc'],r=12)
    f.text(1070,590,'客単価の下振れが続く',28,T['ink'],'lt',bold=True)
    for j,l in enumerate(f.wrap('客数が増えても、既存店売上は前年を割りやすい。',28,800)):
        f.text(1070,640+j*36,l,28,T['ink'],'lt')
    chip(f,1070,720,'筆者予想',28,T['acc'],'#fff',padx=10,pady=4)
    foot(f,T,D['notes'],y=840)
    return f
