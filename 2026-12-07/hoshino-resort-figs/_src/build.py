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



NAVY = '#243A4A'


def wrap_center(f, cx, cy, s, size, maxw, fill, bold=False, lh=1.28):
    lines = f.wrap(s, size, maxw, bold)
    h = size * lh
    y0 = cy - (len(lines) - 1) * h / 2
    for i, line in enumerate(lines):
        f.text(cx, y0 + i * h, line, size, fill, 'mm', bold)
    return len(lines)


def ring_arrow(f, cx, cy, r, deg0, deg1, fill, width=6, head=16, steps=24):
    """Clockwise arrow on a circle. 0 deg = top."""
    def pt(d):
        rad = math.radians(d - 90)
        return cx + r * math.cos(rad), cy + r * math.sin(rad)
    pts = [pt(deg0 + (deg1 - deg0) * i / steps) for i in range(steps + 1)]
    for i in range(len(pts) - 1):
        f.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], fill, width)
    f.arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], fill, width, head)


def node_box(f, cx, cy, w, h, text, fill, tfill, maxw=None):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    f.rect(x0, y0, x1, y1, fill=fill, r=10)
    wrap_center(f, cx, cy, text, 24, maxw or (w - 24), tfill, bold=True, lh=1.28)
    return x0, y0, x1, y1


def fig5(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 22)

    # 1992 start box, upper left
    f.rect(40, 68, 430, 200, fill=PALE, outline=FOREST, width=3, r=10)
    wrap_center(f, 235, 110, D['start'], 26, 370, FOREST, bold=True, lh=1.25)
    # break start_sub at fullwidth slash for two short lines
    sub = D['start_sub'].replace('／', '／\n')
    wrap_center(f, 235, 160, sub, 24, 370, INK, bold=False, lh=1.28)

    # cycle
    cx, cy, R = 820, 368, 198
    # faint ring (no gradient)
    f.circle(cx, cy, R, outline=WOOD, width=3)

    n1 = (cx, cy - R)
    n2 = (cx + R, cy)
    n3 = (cx, cy + R)
    n4 = (cx - R, cy)

    # nodes 1-2 forest (運営), 3-4 navy (所有／リート)
    # manual breaks so compounds (優先売買交渉権, ブランドの型) stay together
    node_box(f, n1[0], n1[1], 340, 112,
             '星野リゾートが運営\n（再生・ブランドの型）', FOREST, KINARI, 316)
    node_box(f, n2[0], n2[1], 300, 118,
             '売上・GOPが伸びる →\n変動賃料が増える', FOREST, KINARI, 276)
    node_box(f, n3[0], n3[1], 340, 112,
             'リートの収益・分配が伸びる\n→ 投資家から資金', NAVY, KINARI, 316)
    node_box(f, n4[0], n4[1], 340, 136,
             'リートが新しい物件を取得\n（スポンサーの物件情報・\n優先売買交渉権〔報道〕）', NAVY, KINARI, 316)

    # clockwise arrows on the ring, one-way, bold; skip the boxed cardinals
    ring_arrow(f, cx, cy, R, 28, 62, FOREST, 6, 16)
    ring_arrow(f, cx, cy, R, 118, 152, NAVY, 6, 16)
    ring_arrow(f, cx, cy, R, 208, 242, NAVY, 6, 16)
    ring_arrow(f, cx, cy, R, 298, 332, FOREST, 6, 16)

    # arrow from start box into the cycle (toward node 1)
    f.arrow(430, 130, n1[0] - 175, n1[1], FOREST, 5, 16)

    # callout beside node 1 (upper right)
    f.rect(1174, 64, 1560, 220, fill=PALE, outline=WOOD, width=2, r=10)
    wrap_center(f, 1374, 142,
                '再生の実績 →\n金融機関・ファンドから次の受託\n（2001 リゾナーレ八ヶ岳、\n2005 ゴールドマン・サックス）',
                24, 362, INK, False, 1.26)

    # callout between nodes 2 and 3 (lower right of the cycle)
    f.rect(1188, 236, 1560, 396, fill=PALE, outline=WOOD, width=2, r=10)
    wrap_center(f, 1374, 316,
                '固定賃料が持ち主を守る／\n20年契約・10年改定不可・\n原則解約不可（界 ポロト）',
                24, 350, INK, False, 1.28)

    # number box, lower right
    f.rect(1188, 416, 1560, 658, fill=PALE, outline=FOREST, width=3, r=10)
    wrap_center(f, 1374, 537,
                'リート 2013年\n6物件・150億円\n→ 2026年4月末\n71物件・2,339億円\n\n運営施設（国内）\n2013年 30 → 2026年10月 76',
                24, 348, FOREST, True, 1.28)

    f.para(50, 680, D['note'], 24, 1500, GREY, lh=1.28)
    sources(f, D['source'], 718)
    return f


def icon_own(f, cx, cy, col):
    s = 13
    f.poly([(cx - s, cy - 1), (cx, cy - s - 2), (cx + s, cy - 1)], col)
    f.rect(cx - s + 2, cy - 1, cx + s - 2, cy + s, fill=col)
    f.rect(cx - 3, cy + 4, cx + 3, cy + s, fill=KINARI)


def icon_mgmt(f, cx, cy, col):
    s = 11
    for dx in (-11, 11):
        f.poly([(cx + dx - s + 2, cy - 1), (cx + dx, cy - s - 1), (cx + dx + s - 2, cy - 1)], col)
        f.rect(cx + dx - s + 4, cy - 1, cx + dx + s - 4, cy + s - 1, fill=col)
    f.line(cx - 4, cy + 4, cx + 4, cy + 4, col, 3)


def icon_lease(f, cx, cy, col):
    s = 13
    f.poly([(cx - s, cy - 3), (cx, cy - s - 4), (cx + s, cy - 3)], col)
    f.rect(cx - s + 2, cy - 3, cx + s - 2, cy + 7, fill=col)
    f.rect(cx - 7, cy + 10, cx + 7, cy + 16, fill=col)


def icon_fc(f, cx, cy, col):
    # hanging plaque / tag — not a brand mark
    f.rect(cx - 11, cy - 10, cx + 11, cy + 14, fill=col, r=3)
    f.circle(cx, cy - 4, 3, fill=KINARI)
    f.line(cx - 6, cy + 5, cx + 6, cy + 5, KINARI, 2)
    f.line(cx - 5, cy + 9, cx + 5, cy + 9, KINARI, 2)


def fig6(D):
    f = Fig(KINARI, *paths()); f.need(*D['check']); deco(f)
    title(f, D['title'], 20)

    x0, x1 = 36, 1564
    y_head = 58
    y_table_end = 618
    stub_w = 268
    col_w = (x1 - x0 - stub_w) / 4
    xs = [x0 + stub_w + i * col_w for i in range(5)]
    head_h = 118
    row_h = (y_table_end - y_head - head_h) / 5

    col_fill = [FOREST, WOOD, NAVY, GREY]
    icons = [icon_own, icon_mgmt, icon_lease, icon_fc]
    # muted body tints: ②④ greyer to mark 一般論／筆者の整理
    body_bg = [PALE, MIST, PALE, MIST]

    # stub header
    f.rect(x0, y_head, xs[0], y_head + head_h, fill=FOREST)
    col_labs = [
        '①自社所有・自社運営\n（昔の旅館）',
        '②運営委託\n（マネジメント契約）',
        '③賃貸借\n（固定＋変動賃料。\n星野リゾート・リートとの契約）',
        '④フランチャイズ\n（一般論）',
    ]
    # column headers
    for i, lab in enumerate(col_labs):
        xa, xb = xs[i], xs[i + 1]
        f.rect(xa, y_head, xb, y_head + head_h, fill=col_fill[i])
        # icon at the left so 3-line header ③ does not collide with it
        icons[i](f, xa + 22, y_head + head_h / 2, KINARI)
        wrap_center(f, (xa + xb) / 2 + 10, y_head + head_h / 2, lab, 24, col_w - 52, KINARI, True, 1.18)

    # rows
    for r, row in enumerate(D['rows']):
        ya = y_head + head_h + r * row_h
        yb = ya + row_h
        row_heads = [
            '建物・土地を持つ',
            '事業の主体\n（売上が立つ先）',
            '運営会社が受け取る／\n払うもの',
            '営業の波を主に\nかぶるのは',
            '星野リゾートでの\n確認状況',
        ]
        cell_wraps = [
            ['運営会社', '持ち主', '持ち主（リート）', '持ち主'],
            ['運営会社', '持ち主',
             '運営会社\n（星野リゾートグループの\n賃借人）', '持ち主または運営会社'],
            ['―', '運営手数料を受け取る', '固定賃料＋変動賃料を払う',
             'ブランド料などを払う側\n（一般論）'],
            ['運営会社', '持ち主寄り',
             '両者で分担\n（固定分は運営側、\n変動分は持ち主側）', '持ち主または運営会社'],
            ['1992年以前の家業', '星野氏の説明あり\n（条件は非公表）',
             '開示あり\n（界 ポロトの例）', '本稿の資料では\n確認できず'],
        ]
        f.rect(x0, ya, xs[0], yb, fill='#E8E2D6')
        wrap_center(f, (x0 + xs[0]) / 2, (ya + yb) / 2, row_heads[r], 24, stub_w - 16, INK, True, 1.22)
        for i, cell in enumerate(cell_wraps[r]):
            xa, xb = xs[i], xs[i + 1]
            f.rect(xa, ya, xb, yb, fill=body_bg[i])
            if i in (1, 3):
                f.hatch(xa, ya, xb, yb, '#D4CFC4', step=14, width=1)
            wrap_center(f, (xa + xb) / 2, (ya + yb) / 2, cell, 24, col_w - 16, INK, False, 1.22)
            f.line(xa, ya, xa, yb, WOOD, 1)
        f.line(x0, yb, x1, yb, WOOD, 1)
        f.line(x0, ya, x0, yb, WOOD, 1)
        f.line(x1, ya, x1, yb, WOOD, 1)

    f.line(x0, y_head, x1, y_head, FOREST, 2)
    f.line(x0, y_head + head_h, x1, y_head + head_h, FOREST, 2)

    # formula for ③
    f.rect(36, 628, 1564, 718, fill=PALE, outline=NAVY, width=2, r=8)
    f.para(50, 640,
           '変動賃料＝(GOP−8,350.8万円)×81％（2.36億円まで）＋(GOP−2.36億円)×50％（超過分）。\n固定賃料 年7,205.5万円。契約20年・10年改定不可（界 ポロト）',
           24, 1498, INK, lh=1.28, bold=False)

    f.para(50, 728, D['note'], 24, 1500, GREY, lh=1.28)
    sources(f, D['source'], 762)
    return f


def contact_sheet(out_jpg, out_png=None):
    """3x2 of 800x450 tiles = 2400x900, same tile size as the earlier 2x2 sheet."""
    from PIL import Image as PImage
    tw, th = 800, 450
    sheet = PImage.new('RGB', (tw * 3, th * 2), (47, 74, 58))
    for i in range(6):
        p = os.path.join(OUT, f'fig{i + 1}.png')
        im = PImage.open(p).convert('RGB').resize((tw, th), PImage.Resampling.LANCZOS)
        sheet.paste(im, ((i % 3) * tw, (i // 3) * th))
    sheet.save(out_jpg, 'JPEG', quality=92, optimize=True)
    if out_png:
        sheet.save(out_png, 'PNG', optimize=True)
    print('built', out_jpg, sheet.size)
    return sheet


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    D = load()
    jobs = (('fig1', fig1), ('fig2', fig2), ('fig3', fig3), ('fig4', fig4),
            ('fig5', fig5), ('fig6', fig6))
    for name, fn in jobs:
        if only and name not in only:
            continue
        path = os.path.join(OUT, name + '.png')
        fn(D[name]).save(path)
        print('built', path)
    contact_sheet(os.path.join(OUT, 'contact_sheet.jpg'),
                  os.path.join(OUT, 'contact_sheet.png'))


if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a.startswith('fig')]
    main(only or None)
