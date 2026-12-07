import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import *

OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figs'))


def box(f, x0, y0, x1, y1, title, sub=None):
    f.rect(x0, y0, x1, y1, fill=PALE, outline=FOREST, width=3, r=10)
    cx = (x0 + x1) / 2
    if sub:
        f.text(cx, (y0 + y1) / 2 - 16, title, 26, FOREST, 'mm', bold=True)
        f.text(cx, (y0 + y1) / 2 + 16, sub, 24, INK, 'mm')
    else:
        f.text(cx, (y0 + y1) / 2, title, 26, FOREST, 'mm', bold=True)


def inn(f, cx, cy):
    f.poly([(cx - 72, cy - 8), (cx, cy - 58), (cx + 72, cy - 8)], FOREST)
    f.rect(cx - 58, cy - 8, cx + 58, cy + 58, fill=WOOD)
    f.rect(cx - 58, cy - 8, cx + 58, cy + 58, outline=FOREST, width=3)
    f.rect(cx - 14, cy + 16, cx + 14, cy + 58, fill=FOREST)
    f.rect(cx - 44, cy + 6, cx - 22, cy + 28, fill=KINARI)
    f.rect(cx + 22, cy + 6, cx + 44, cy + 28, fill=KINARI)
    f.text(cx, cy + 76, '宿の建物', 24, FOREST, 'mm', bold=True)


def fig1(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 22)

    box(f, 40, 210, 240, 370, '投資家')
    box(f, 500, 190, 800, 390, '星野リゾート・リート', '投資法人（土地と建物を所有）')
    inn(f, 920, 270)
    box(f, 1040, 190, 1300, 390, '運営会社', '星野リゾート')
    box(f, 1380, 210, 1560, 370, '宿泊客')

    # 出資 as two lines in the gap, above the arrow
    f.arrow(240, 320, 490, 320, FOREST, 4, 16)
    f.text(365, 268, '出資：', 24, FOREST, 'mm', bold=True)
    f.text(365, 294, '投資口を購入', 24, FOREST, 'mm', bold=True)
    # 分配金 higher, back
    f.arrow(500, 230, 250, 230, WOOD, 4, 16)
    f.text(365, 206, '分配金', 24, WOOD, 'mm', bold=True)
    # 建物を貸す
    f.arrow(800, 260, 848, 260, FOREST, 4, 14)
    f.arrow(992, 260, 1032, 260, FOREST, 4, 14)
    f.text(920, 148, '建物を貸す', 24, FOREST, 'mm', bold=True)
    # 賃料
    f.arrow(1040, 370, 800, 370, WOOD, 4, 16)
    f.text(920, 412, '賃料＝固定賃料＋売上・利益に連動する変動賃料', 24, WOOD, 'mm', bold=True)
    # 宿泊代金
    f.arrow(1380, 300, 1310, 300, VERM, 4, 16)
    f.text(1345, 250, '宿泊代金', 24, VERM, 'mm', bold=True)

    f.rect(40, 460, 1560, 650, fill=PALE, outline=FOREST, width=3, r=12)
    f.rect(40, 460, 1560, 498, fill=FOREST)
    f.text(60, 479, '会社の説明', 24, KINARI, 'lm', bold=True)
    f.para(70, 528, '「' + D['quote'] + '」', 26, 1460, INK, lh=1.4, bold=True)
    sources(f, D['source'], 680)
    return f

def fig2(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 22)
    f.text(1550, 40, D['author'], 24, WOOD, 'ra', bold=True)

    steps = [
        ('1', 'マルチタスクのサービスチーム', 'フロント・レストラン・客室清掃・調理', '現場の情報が集まる'),
        ('2', '情報公開', '売上・収益・キャッシュフロー・顧客満足度', 'を月次で共有'),
        ('3', '教科書通りの経営', '経営理論という共通言語で議論する', '＝Flatな組織文化'),
        ('4', '立候補制', 'プレゼン大会で総支配人・', 'ユニットディレクターを担う'),
    ]
    cx, cy, R = 800, 410, 118
    f.circle(cx, cy, R, fill=FOREST)
    yy = cy - 22
    for ln in ('現場が考え、', '改善を続ける'):
        f.text(cx, yy, ln, 26, KINARI, 'mm', bold=True)
        yy += 36

    cards = [
        (520, 70, 1080, 198),
        (1120, 240, 1550, 418),
        (520, 590, 1080, 720),
        (50, 240, 480, 418),
    ]
    for (x0, y0, x1, y1), (n, a, b, c) in zip(cards, steps):
        f.rect(x0, y0, x1, y1, fill=PALE, outline=FOREST, width=3, r=10)
        f.circle(x0 + 28, y0 + 28, 18, fill=VERM)
        f.text(x0 + 28, y0 + 28, n, 24, KINARI, 'mm', bold=True)
        f.text((x0 + x1) / 2 + 10, y0 + 28, a, 26, FOREST, 'mm', bold=True)
        f.text((x0 + x1) / 2, y0 + 68, b, 24, INK, 'mm')
        f.text((x0 + x1) / 2, y0 + 100, c, 24, INK, 'mm')

    f.arrow(1088, 148, 1180, 240, VERM, 4, 16)
    f.arrow(1300, 426, 1120, 590, VERM, 4, 16)
    f.arrow(512, 660, 420, 426, VERM, 4, 16)
    f.arrow(300, 240, 512, 148, VERM, 4, 16)
    f.text(360, 178, '1へ戻る', 24, VERM, 'mm', bold=True)

    f.dashrect(50, 70, 300, 150, FOREST, 2, 8, 6)
    f.text(175, 96, '本社がない', 24, FOREST, 'mm', bold=True)
    f.text(175, 126, '役職に特権なし', 24, FOREST, 'mm', bold=True)

    sources(f, D['source'], 728)
    return f

def fig3(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 22)

    events = [
        # year, label, lines, track (0-1 above, 2-3 below), planned, anchor
        (1991, '1991', ['星野佳路氏が社長に就任'], 1, False, 'mm'),
        (1992, '1992', ['運営特化へ'], 2, False, 'mm'),
        (2001, '2001', ['軽井沢以外で運営開始'], 0, False, 'mm'),
        (2005, '2005', ['星のや軽井沢 開業'], 3, False, 'mm'),
        (2011, '2011', ['界・リゾナーレ'], 1, False, 'mm'),
        (2013, '2013', ['リート上場（7月12日）'], 2, False, 'mm'),
        (2017, '2017', ['星のやバリ 開業'], 0, False, 'mm'),
        (2018, '2018–19', ['OMO／BEB'], 3, False, 'mm'),
        (2020, '2020', ['マイクロツーリズム（5/29）'], 1, False, 'mm'),
        (2025, '2025', ['LUCY'], 0, False, 'mm'),
        (2028, '2028', ['米ニューヨーク州に', '温泉旅館（開業予定）'], 2, True, 'rm'),
    ]
    axis_y = 210
    x1914 = 70
    x_break = 210
    x0, x1 = 400, 1480
    f.line(x1914, axis_y, x_break - 18, axis_y, FOREST, 3)
    f.line(x_break - 12, axis_y - 10, x_break - 4, axis_y + 10, FOREST, 3)
    f.line(x_break + 2, axis_y - 10, x_break + 10, axis_y + 10, FOREST, 3)
    f.line(x0, axis_y, x1, axis_y, FOREST, 3)

    f.circle(x1914 + 8, axis_y, 6, fill=FOREST)
    f.text(x1914 + 8, axis_y - 78, '1914', 24, FOREST, 'lm', bold=True)
    f.text(x1914 + 8, axis_y - 52, '星野温泉旅館を', 24, INK, 'lm')
    f.text(x1914 + 8, axis_y - 28, '開業（軽井沢）', 24, INK, 'lm')

    # tracks: 0,1 above (top then nearer axis); 2,3 below (nearer then lower)
    track_y = {0: -100, 1: -60, 2: 26, 3: 70}
    n = len(events)
    for i, (year, lab, lines, track, planned, anc) in enumerate(events):
        x = x0 + (x1 - x0) * i / (n - 1)
        if planned:
            f.circle(x, axis_y, 7, outline=VERM, width=3)
            if i:
                px = x0 + (x1 - x0) * (i - 1) / (n - 1)
                f.dash(px + 8, axis_y, x - 8, axis_y, VERM, 3, 8, 6)
        else:
            f.circle(x, axis_y, 5, fill=FOREST)
        col = VERM if planned else FOREST
        ink = VERM if planned else INK
        y0 = axis_y + track_y[track]
        f.text(x, y0, lab, 24, col, anc, bold=True)
        for j, ln in enumerate(lines):
            f.text(x, y0 + 26 * (j + 1), ln, 24, ink, anc)

    # ---- bars ----
    f.text(70, 330, '運営施設数の推移', 26, FOREST, 'la', bold=True)
    f.text(360, 330, '各資料の記載値。数え方が資料で異なる場合あり。', 24, GREY, 'la')

    bars = [
        ('2017年9月', 37, 35, 2, True),
        ('2020年5月', 42, None, None, False),
        ('2023年10月末', 68, None, None, False),
        ('2024年10月末', 72, None, None, False),
        ('2026年10月', 81, 76, 5, False),
    ]
    bx0, bx1, base, top = 120, 1500, 740, 360
    ymax = 90
    def H(v):
        return (base - top) * v / ymax
    n = len(bars)
    gap = 36
    bw = (bx1 - bx0 - gap * (n + 1)) / n
    for t in (0, 20, 40, 60, 80):
        y = base - H(t)
        f.line(bx0, y, bx1, y, MIST, 2)
        f.text(bx0 - 10, y, str(t), 24, GREY, 'rm')
    f.line(bx0, base, bx1, base, FOREST, 3)

    for i, (lab, tot, dom, os_, author) in enumerate(bars):
        x = bx0 + gap + i * (bw + gap)
        if dom is not None:
            f.rect(x, base - H(dom), x + bw, base, fill=FOREST)
            f.rect(x, base - H(tot), x + bw, base - H(dom), fill=WOOD)
            if H(dom) > 40:
                f.text(x + bw / 2, base - H(dom) / 2, f'国内{dom}', 24, KINARI, 'mm', bold=True)
            if H(os_) >= 22:
                f.text(x + bw / 2, base - H(dom) - H(os_) / 2, f'海外{os_}', 24, INK, 'mm', bold=True)
            elif author:
                # 2017 sliver is too thin: put 海外2 under the total
                f.text(x + bw / 2, base - H(tot) - 44, f'海外{os_}', 24, WOOD, 'mm', bold=True)
            else:
                f.text(x + bw + 8, base - H(dom) - max(H(os_), 12) / 2, f'海外{os_}', 24, WOOD, 'lm', bold=True)
        else:
            f.rect(x, base - H(tot), x + bw, base, fill=FOREST)
        if author:
            f.text(x + bw / 2, base - H(tot) - 68, f'{tot}（筆者集計）', 24, FOREST, 'mm', bold=True)
        else:
            f.text(x + bw / 2, base - H(tot) - 16, str(tot), 24, FOREST, 'mm', bold=True)
        f.text(x + bw / 2, base + 8, lab, 24, INK, 'mt')

    sources(f, D['source'], 778)
    return f

def wedge(f, cx, cy, r, a0, a1, fill, n=64):
    pts = [(cx, cy)]
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    f.poly(pts, fill)


def fig4(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 22)
    f.text(1550, 40, '筆者集計', 24, VERM, 'ra', bold=True)

    # donut: 71% HR, 29% others. Start at 12 o'clock, clockwise.
    cx, cy, r, ri = 430, 430, 250, 148
    start = -math.pi / 2
    a_hr = 0.71 * 2 * math.pi
    wedge(f, cx, cy, r, start, start + a_hr, FOREST)
    wedge(f, cx, cy, r, start + a_hr, start + 2 * math.pi, WOOD)
    f.circle(cx, cy, ri, fill=KINARI)
    # center text
    f.text(cx, cy - 46, '70物件', 28, FOREST, 'mm', bold=True)
    f.text(cx, cy - 12, '取得価格合計', 24, INK, 'mm')
    f.text(cx, cy + 18, '約2,300億円', 26, FOREST, 'mm', bold=True)
    f.text(cx, cy + 50, '（230,046百万円）', 24, GREY, 'mm')

    # slice labels on the ring
    # HR mid angle
    mid1 = start + a_hr / 2
    mid2 = start + a_hr + (2 * math.pi - a_hr) / 2
    # put labels in the right-side boxes instead, plus % on slices if they fit
    rx, ry = cx + (ri + r) / 2 * math.cos(mid1), cy + (ri + r) / 2 * math.sin(mid1)
    f.text(rx, ry, '約71％', 26, KINARI, 'mm', bold=True)
    rx, ry = cx + (ri + r) / 2 * math.cos(mid2), cy + (ri + r) / 2 * math.sin(mid2)
    f.text(rx, ry, '約29％', 26, KINARI, 'mm', bold=True)

    # right boxes
    f.rect(780, 140, 1550, 330, fill=FOREST, r=10)
    f.text(800, 170, '借り手が星野リゾートグループ', 26, KINARI, 'lt', bold=True)
    f.text(800, 214, '29物件・取得価格 約1,637億円', 26, KINARI, 'lt', bold=True)
    f.text(800, 258, '（163,735百万円）・約71％', 26, KINARI, 'lt', bold=True)

    f.rect(780, 360, 1550, 550, fill=WOOD, r=10)
    f.text(800, 390, 'それ以外の借り手', 26, KINARI, 'lt', bold=True)
    f.text(800, 426, 'グリーンズ、ハイアット、IHG・ANA・ホテルズなど', 24, KINARI, 'lt')
    f.text(800, 470, '41物件・約663億円（66,311百万円）・約29％', 26, KINARI, 'lt', bold=True)

    # note
    f.para(50, 620, D['note'], 24, 1500, INK, lh=1.3)
    sources(f, D['source'], 730)
    return f


def main():
    os.makedirs(OUT, exist_ok=True)
    D = load()
    for name, fn in (('fig1', fig1), ('fig2', fig2), ('fig3', fig3), ('fig4', fig4)):
        path = os.path.join(OUT, name + '.png')
        fn(D[name]).save(path)
        print('built', path)


if __name__ == '__main__':
    main()
