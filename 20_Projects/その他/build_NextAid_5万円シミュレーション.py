# Next Aid 代理店報酬 毎月5万円シミュレーション（ざっくり版・図解）
# 元資料：Next Aid プレゼンガイドブック（2025年5月発行）p.29-46
import sys
from pptx import Presentation
from pptx.util import Inches as In, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\その他\NextAid_毎月5万円シミュレーション_ざっくり版_v0.2.pptx"
if len(sys.argv) > 1:
    OUT = sys.argv[1]


def C(h): return RGBColor.from_string(h)


BLUE, NAVY, DEEP, TXT, BG = C("74B2E0"), C("1A3A5C"), C("2E6BA6"), C("4A4A4A"), C("F2F8FC")
PALE, TEAL, AMBER, GL, GT, WHITE = C("DCEBF7"), C("5BBFB5"), C("F0AD00"), C("E9ECEF"), C("7A8794"), C("FFFFFF")
PINK, GREEN, RED = C("F4C6D6"), C("CDEBC5"), C("D9534F")
FONT = "Meiryo"
L, CEN = PP_ALIGN.LEFT, PP_ALIGN.CENTER
TOP, MID = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE

prs = Presentation()
prs.slide_width, prs.slide_height = In(13.333), In(7.5)


def fill_text(tf, lines, size, color, bold, align, anchor, spacing):
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = In(0.08)
    tf.margin_top = tf.margin_bottom = In(0.04)
    if isinstance(lines, str):
        lines = lines.split("\n")
    for i, ln in enumerate(lines):
        t, sz, co, bo = (ln, size, color, bold) if isinstance(ln, str) else (list(ln) + [None] * 4)[:4]
        sz, co, bo = sz or size, co or color, bold if bo is None else bo
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = t
        r.font.name, r.font.size, r.font.bold = FONT, Pt(sz), bo
        r.font.color.rgb = co


def tx(s, x, y, w, h, lines, size=16, color=TXT, bold=False, align=L, anchor=TOP, spacing=1.15):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    fill_text(tb.text_frame, lines, size, color, bold, align, anchor, spacing)
    return tb


def sh(s, x, y, w, h, fill=None, line=None, lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12,
       lines=None, size=16, color=NAVY, bold=False, align=CEN, anchor=MID, spacing=1.1, dash=False):
    o = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        o.adjustments[0] = adj
    if fill is None:
        o.fill.background()
    else:
        o.fill.solid(); o.fill.fore_color.rgb = fill
    if line is None:
        o.line.fill.background()
    else:
        o.line.color.rgb = line; o.line.width = Pt(lw)
        if dash:
            from pptx.enum.dml import MSO_LINE
            o.line.dash_style = MSO_LINE.DASH
    o.shadow.inherit = False
    if lines is not None:
        fill_text(o.text_frame, lines, size, color, bold, align, anchor, spacing)
    return o


def circle(s, x, y, d, fill, t="", size=14, color=WHITE):
    o = sh(s, x, y, d, d, fill, shape=MSO_SHAPE.OVAL, lines=t, size=size, color=color, bold=True)
    tf = o.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = False
    return o


def arrow(s, x, y, w, h, kind="r", fill=BLUE):
    shp = {"r": MSO_SHAPE.RIGHT_ARROW, "d": MSO_SHAPE.DOWN_ARROW}[kind]
    return sh(s, x, y, w, h, fill, shape=shp)


def line(s, x1, y1, x2, y2, color=BLUE, w=2.0, dash=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, In(x1), In(y1), In(x2), In(y2))
    c.line.color.rgb = color
    c.line.width = Pt(w)
    if dash:
        from pptx.enum.dml import MSO_LINE
        c.line.dash_style = MSO_LINE.DASH
    return c


def new_slide(title, sub=None, page=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background.fill
    bg.solid(); bg.fore_color.rgb = WHITE
    sh(s, 0, 0, 13.333, 0.12, BLUE, shape=MSO_SHAPE.RECTANGLE)
    tx(s, 0.55, 0.35, 12.2, 0.7, title, size=28, color=NAVY, bold=True)
    if sub:
        tx(s, 0.58, 1.05, 12.2, 0.45, sub, size=16, color=GT)
    if page:
        tx(s, 11.8, 7.0, 1.3, 0.35, str(page), size=11, color=GT, align=PP_ALIGN.RIGHT)
    tx(s, 0.55, 7.0, 10, 0.35, "※ざっくり試算です。細かい条件（加入商品・ポイント・人の入り方）で金額は変わります",
       size=11, color=GT)
    return s


# 円→インチ（棒グラフ用）：5万円＝4.0インチ
SC = 4.0 / 50000


def stack_bar(s, x, base, w, segs, label_w=3.2, show_labels=True):
    """segs = [(金額, ラベル, 色)] 下から積む"""
    y = base
    for v, lab, col in segs:
        h = v * SC
        y -= h
        sh(s, x, y, w, h, col, line=WHITE, lw=1.5, shape=MSO_SHAPE.RECTANGLE,
           lines=f"{v:,}円" if h > 0.3 else None, size=13, color=NAVY, bold=True)
        if show_labels:
            tx(s, x + w + 0.1, y + h / 2 - 0.2, label_w, 0.4, lab, size=13, color=TXT, anchor=MID)
    return y


def goal_line(s, x1, x2, base):
    yy = base - 50000 * SC
    line(s, x1, yy, x2, yy, RED, 2.25, dash=True)
    tx(s, x2 - 1.6, yy - 0.42, 1.6, 0.4, "目標 5万円", size=14, color=RED, bold=True, align=PP_ALIGN.RIGHT)


# ---------------------------------------------------------------- 1 表紙
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
sh(s, 0, 0, 13.333, 0.25, BLUE, shape=MSO_SHAPE.RECTANGLE)
tx(s, 0.9, 1.5, 11.5, 0.6, "Next Aid 代理店報酬", size=24, color=DEEP, bold=True)
tx(s, 0.9, 2.2, 11.5, 1.2, "毎月5万円になるには？", size=48, color=NAVY, bold=True)
tx(s, 0.9, 3.5, 11.5, 0.6, "直紹介2人の場合・6人の場合　ざっくりシミュレーション", size=22, color=TXT)
for i, (n, c) in enumerate([("2人", PALE), ("6人", BLUE)]):
    circle(s, 0.9 + i * 1.6, 4.6, 1.3, c, n, size=24, color=NAVY if i == 0 else WHITE)
tx(s, 4.3, 4.75, 8.2, 1.2, ["元資料：Next Aid プレゼンガイドブック（2025年5月発行）",
                           "細かい条件で金額は変わります。考え方をつかむための資料です"], size=15, color=GT)

# ---------------------------------------------------------------- 2 毎月入る報酬
s = new_slide("毎月入ってくる報酬は、この3つ", "「一度きりのボーナス」は5万円の計算に入れていません", 2)
cards = [
    ("ベーシックボーナス", "紹介した人の契約\n（共済・SIM・Nextハート）の\nポイント×％", "段の深さに上限あり\n（直紹介の人数で決まる）", BLUE),
    ("バイナリーボーナス", "左右2列の代理店の人数で\nタイトルが決まり\n定額がもらえる", "CA1 4,000円 → CA5 5万円\n（直紹介の人数で上限あり）", TEAL),
    ("リーダーシップボーナス", "CA5以上になると\n下の代理店のバイナリーの\n2〜5％", "今回の5万円の\n段階ではまだ出ない", GT),
]
for i, (t, body, note, col) in enumerate(cards):
    x = 0.6 + i * 4.1
    sh(s, x, 1.75, 3.8, 0.8, col, lines=t, size=20, color=WHITE, bold=True)
    sh(s, x, 2.6, 3.8, 2.0, BG, line=col, lines=body, size=16, color=NAVY)
    sh(s, x, 4.75, 3.8, 1.1, WHITE, line=col, dash=True, lines=note, size=14, color=TXT)
sh(s, 0.6, 6.05, 12.1, 0.75, GL, lines="入れていないもの：リクルート・ワンタイム・アプローチ（一度きり）／シェアリング（2026年12月末で受付終了）",
   size=14, color=TXT)

# ---------------------------------------------------------------- 3 カギは直紹介の人数
s = new_slide("カギは「直紹介の人数」", "直紹介が少ないと、どれだけ下に広がっても報酬が出る範囲が止まります", 3)
tx(s, 0.6, 1.65, 6, 0.5, "① ベーシック：何段目まで報酬が出るか", size=18, color=NAVY, bold=True)
steps = [("1人", "2段目まで"), ("3人", "3段目まで"), ("5人", "4段目まで"), ("7人", "5段目まで"), ("10人", "6段目まで")]
for i, (n, d) in enumerate(steps):
    h = 0.55 + i * 0.4
    x = 0.6 + i * 1.25
    sh(s, x, 5.1 - h, 1.1, h, BLUE if i in (0, 2) else PALE, shape=MSO_SHAPE.RECTANGLE,
       lines=d, size=12, color=WHITE if i in (0, 2) else NAVY, bold=True)
    tx(s, x, 5.15, 1.1, 0.4, f"直紹介\n{n}", size=13, color=NAVY, bold=True, align=CEN)
tx(s, 0.6, 6.05, 6.2, 0.8, "※直紹介が3人未満だと、契約口数が多くても3段目から下は出ません",
   size=13, color=RED)

tx(s, 7.1, 1.65, 6, 0.5, "② バイナリー：どのタイトルまで上がれるか", size=18, color=NAVY, bold=True)
caps = [("直紹介 2人", "CA2（左右3人ずつ）まで", "月 8,000円が上限", PALE, NAVY),
        ("直紹介 3人", "CA5（左右30人ずつ）まで", "月 5万円まで", BLUE, WHITE),
        ("直紹介 5人", "MCA1（左右350人ずつ）まで", "月 50万円まで", DEEP, WHITE)]
for i, (a, b, c, f, tc) in enumerate(caps):
    y = 2.3 + i * 1.2
    sh(s, 7.1, y, 1.9, 1.0, f, lines=a, size=16, color=tc, bold=True)
    arrow(s, 9.1, y + 0.3, 0.4, 0.4)
    sh(s, 9.6, y, 3.2, 1.0, WHITE, line=BLUE, lines=[(b, 15, NAVY, True), (c, 14, TXT, False)])
sh(s, 0.6, 6.45, 12.1, 0.45, None, lines="→ 2人と6人では「掘っていい深さ」も「上がれるタイトル」も違う", size=16, color=DEEP, bold=True)

# ---------------------------------------------------------------- 4 直紹介2人
s = new_slide("直紹介 2人の場合", "下にたくさん広がっても、報酬が出るのは2段目まで・バイナリーは8,000円で止まる", 4)
# 木の図
cx = 3.2
circle(s, cx - 0.45, 1.75, 0.9, NAVY, "自分", size=15)
tx(s, 0.3, 2.85, 1.3, 0.4, "1段目", size=13, color=GT, bold=True)
tx(s, 0.3, 3.95, 1.3, 0.4, "2段目", size=13, color=GT, bold=True)
tx(s, 0.1, 5.05, 1.0, 0.4, "3段目〜", size=13, color=GT, bold=True)
for j, x in enumerate([1.9, 4.5]):
    line(s, cx, 2.65, x, 2.8)
    circle(s, x - 0.35, 2.8, 0.7, BLUE, "代理店", size=11)
    for k in range(3):
        xx = x - 0.9 + k * 0.6
        line(s, x, 3.5, xx + 0.25, 3.95, BLUE, 1.25)
        circle(s, xx, 3.95, 0.5, PALE, "", size=10)
        line(s, xx + 0.25, 4.45, xx + 0.25, 5.05, GL, 1.25)
        circle(s, xx, 5.05, 0.5, GL, "", size=10)
sh(s, 1.0, 3.85, 4.5, 0.7, None, line=TEAL, lw=2, lines=None)
sh(s, 1.0, 4.95, 4.5, 0.7, None, line=GL, lw=1)
tx(s, 0.6, 5.75, 5.3, 0.9, [("3段目から下は、何人いても0円", 15, RED, True),
                            ("バイナリーはCA3以上に上がれない（直紹介3人が条件）", 13, TXT, False)])
# 棒グラフ
base = 6.5
stack_bar(s, 7.0, base, 1.5, [(2500, "家族の加入分（2,500円）", PALE), (4480, "1段目（2人×8,000P×28％）", BLUE),
                               (8000, "バイナリー CA2（上限）", TEAL)], label_w=3.0)
sh(s, 7.0, base - 50000 * SC, 1.5, (50000 - 14980) * SC, None, line=RED, dash=True,
   lines=["足りない", "約35,000円"], size=14, color=RED, bold=True)
goal_line(s, 6.6, 12.8, base)
tx(s, 8.7, 2.85, 4.2, 1.6, [("合計 約15,000円", 22, NAVY, True),
                            ("残りを2段目で埋めると", 14, TXT, False),
                            ("1人400円 → 約88人 必要", 18, RED, True)])

# ---------------------------------------------------------------- 5 2人の場合の近道
s = new_slide("直紹介 2人なら「下へ掘る」より、こちらが近道", None, 5)
routes = [
    ("近道①", "3人目の直紹介を出す", "3段目まで報酬が出る＋\nバイナリーをCA3（月15,000円）以上へ\n上げられるようになる", BLUE),
    ("近道②", "直接の会員（マインクラブ）を\n増やす", "1人あたり 約2,240円\n（8,000P×28％）\n→ あと16人ほどで届く", TEAL),
    ("遠回り", "2段目を増やす", "1人あたり 約400円\n→ 約88人必要\n（3段目から下は0円）", GT),
]
for i, (tag, t, b, col) in enumerate(routes):
    x = 0.6 + i * 4.1
    circle(s, x + 1.4, 1.5, 1.0, col, tag, size=14)
    sh(s, x, 2.7, 3.8, 1.2, col, lines=t, size=19, color=WHITE, bold=True)
    sh(s, x, 4.0, 3.8, 1.9, BG, line=col, lines=b, size=16, color=NAVY)
sh(s, 0.6, 6.1, 12.1, 0.7, PALE, lines="直紹介2人のまま5万円は、現実的にはかなり大変", size=18, color=NAVY, bold=True)

# ---------------------------------------------------------------- 6 直紹介6人
s = new_slide("直紹介 6人の場合", "4段目まで報酬が出る・バイナリーはCA5まで上がれる → CA4（左右15人ずつ）で約5万円", 6)
# 左右の三角
sh(s, 0.7, 2.6, 2.6, 3.1, PINK, shape=MSO_SHAPE.ISOSCELES_TRIANGLE, lines=None)
sh(s, 3.3, 2.6, 2.6, 3.1, GREEN, shape=MSO_SHAPE.ISOSCELES_TRIANGLE, lines=None)
circle(s, 2.85, 1.55, 0.9, NAVY, "自分", size=15)
tx(s, 0.7, 4.6, 2.6, 1.0, [("左 15人", 22, NAVY, True)], align=CEN)
tx(s, 3.3, 4.6, 2.6, 1.0, [("右 15人", 22, NAVY, True)], align=CEN)
tx(s, 0.6, 5.8, 5.5, 1.0, ["自分の直紹介6人を左右3人ずつ置き、", "その下に合わせて24人 → 合計30人"], size=14, color=TXT)
base = 6.6
stack_bar(s, 7.0, base, 1.5, [(2500, "家族の加入分（2,500円）", PALE), (13440, "1段目（6人×8,000P×28％）", BLUE),
                               (9600, "2〜4段目（24人×約400円）", C("A9D0EE")),
                               (25000, "バイナリー CA4", TEAL)], label_w=3.2)
goal_line(s, 6.6, 12.8, base)
tx(s, 9.0, 1.55, 3.9, 0.6, "合計 約50,500円", size=22, color=NAVY, bold=True)

# ---------------------------------------------------------------- 7 掘り方の例
s = new_slide("6人の場合「どこまで掘るか」　同じ30人でも並べ方は2通り", None, 7)
circle(s, 0.6, 1.13, 0.28, NAVY)
tx(s, 0.92, 1.05, 3.0, 0.45, "＝自分の直紹介 6人", size=15, color=TXT, anchor=MID)
circle(s, 3.7, 1.13, 0.28, BLUE)
tx(s, 4.02, 1.05, 5.5, 0.45, "＝その人たちが紹介した 24人", size=15, color=TXT, anchor=MID)
# 左：ユニレベル（ベーシック用）
sh(s, 0.5, 1.6, 5.9, 0.55, BLUE, lines="ユニレベルの並べ方（ベーシックボーナス）", size=15, color=WHITE, bold=True)
urows = [("1段目", 6, NAVY, "6人（直紹介は全員ここ）"), ("2段目", 12, BLUE, "12人（6人が2人ずつ）"),
         ("3段目", 12, BLUE, "12人（12人が1人ずつ）")]
for i, (lv, n, col, note) in enumerate(urows):
    y = 2.35 + i * 0.95
    sh(s, 0.5, y, 0.95, 0.75, PALE, lines=lv, size=13, color=NAVY, bold=True)
    for k in range(n):
        circle(s, 1.6 + k * 0.4, y + 0.08, 0.32, col)
    tx(s, 1.55, y + 0.42, 4.9, 0.35, note, size=12, color=TXT)
y = 2.35 + 3 * 0.95
sh(s, 0.5, y, 0.95, 0.75, GL, lines="4段目", size=13, color=GT, bold=True)
tx(s, 1.55, y + 0.05, 4.9, 0.7, ["ここまで報酬が出る", "（5段目からは直紹介7人が条件）"], size=12, color=GT)

# 右：バイナリー（バイナリー用）
X0, W = 6.9, 6.0
sh(s, X0, 1.6, W, 0.55, TEAL, lines="バイナリーの並べ方（バイナリーボーナス）", size=15, color=WHITE, bold=True)
sh(s, X0, 2.95, W / 2 - 0.03, 2.75, PINK, shape=MSO_SHAPE.RECTANGLE)
sh(s, X0 + W / 2 + 0.03, 2.95, W / 2 - 0.03, 2.75, GREEN, shape=MSO_SHAPE.RECTANGLE)
tx(s, X0 + 0.05, 2.97, 1.6, 0.35, "左 15人", size=13, color=NAVY, bold=True)
tx(s, X0 + W - 1.65, 2.97, 1.6, 0.35, "右 15人", size=13, color=NAVY, bold=True, align=PP_ALIGN.RIGHT)
LY = [2.25, 3.35, 4.1, 4.75, 5.3]  # 自分, 1〜4段目
DOT = [0.5, 0.36, 0.32, 0.27, 0.24]
pos = {}
for lvl in range(5):
    n = 2 ** lvl
    for i in range(n):
        cx = X0 + (i + 0.5) * W / n
        pos[(lvl, i)] = cx
        if lvl > 0:
            pcx = pos[(lvl - 1, i // 2)]
            line(s, pcx, LY[lvl - 1] + DOT[lvl - 1] / 2, cx, LY[lvl] + DOT[lvl] / 2, GT, 0.75)
for lvl in range(5):
    n = 2 ** lvl
    for i in range(n):
        d = DOT[lvl]
        col = NAVY if lvl in (1, 2) else BLUE
        if lvl == 0:
            circle(s, pos[(0, 0)] - d / 2, LY[0], d, NAVY, "自分", size=11)
        else:
            circle(s, pos[(lvl, i)] - d / 2, LY[lvl], d, col)
tx(s, X0, 5.72, W, 0.4, "1段目2人 → 2段目4人（ここまで直紹介6人）→ 3段目8人 → 4段目16人", size=12, color=TXT, align=CEN)

sh(s, 0.5, 6.2, 12.4, 0.7, PALE,
   lines="どちらも合計30人。バイナリーは左右の合計人数で決まるので、金額は同じ（左15人：右15人 → CA4）",
   size=15, color=NAVY, bold=True)

# ---------------------------------------------------------------- 8 比べる
s = new_slide("2人と6人を並べると", "同じ「毎月の報酬」でも、届くかどうかが変わる", 8)
base = 6.5
stack_bar(s, 2.2, base, 1.8, [(2500, "", PALE), (4480, "", BLUE), (8000, "", TEAL)], show_labels=False)
stack_bar(s, 6.2, base, 1.8, [(2500, "", PALE), (13440, "", BLUE), (9600, "", C("A9D0EE")), (25000, "", TEAL)],
          show_labels=False)
goal_line(s, 1.6, 8.8, base)
tx(s, 2.0, base + 0.02, 2.2, 0.4, "直紹介 2人", size=16, color=NAVY, bold=True, align=CEN)
tx(s, 6.0, base + 0.02, 2.2, 0.4, "直紹介 6人", size=16, color=NAVY, bold=True, align=CEN)
tx(s, 2.0, base - 14980 * SC - 0.5, 2.2, 0.45, "約15,000円", size=18, color=NAVY, bold=True, align=CEN)
tx(s, 4.1, base - 50540 * SC + 0.1, 2.0, 0.45, "約50,500円", size=18, color=NAVY, bold=True, align=PP_ALIGN.RIGHT)
legend = [(TEAL, "バイナリー"), (C("A9D0EE"), "2〜4段目"), (BLUE, "1段目"), (PALE, "家族の加入分")]
for i, (col, t) in enumerate(legend):
    sh(s, 9.4, 2.0 + i * 0.55, 0.35, 0.35, col, shape=MSO_SHAPE.RECTANGLE)
    tx(s, 9.85, 1.95 + i * 0.55, 3, 0.45, t, size=14)
sh(s, 9.3, 4.5, 3.5, 1.7, BG, line=BLUE, lines=["一番の違いは", "バイナリーの上限", "（8,000円 と 25,000円）"],
   size=15, color=NAVY, bold=True)

# ---------------------------------------------------------------- 9 気をつけること
s = new_slide("気をつけたいこと", None, 9)
cautions = [
    ("手取りはもっと少ない", "システム使用料 月8,800円がかかる\n→ CA4の約5万円でも、手元は約41,700円", RED),
    ("全員が払い続けることが条件", "左右15人は「毎月8,800円を払っている代理店」\nやめる人が出るとタイトルが下がる", AMBER),
    ("ガイドブックの試算は甘め", "ステップ3「2段目以降15人で1〜2万円」は\n計算すると 6,000〜8,400円ほど", DEEP),
    ("ほかにも引かれるもの", "ベーシックの1〜5％は財団へ寄付\n振込手数料・税金は未確認", GT),
]
for i, (t, b, col) in enumerate(cautions):
    x = 0.6 + (i % 2) * 6.15
    y = 1.6 + (i // 2) * 2.6
    sh(s, x, y, 0.25, 2.2, col, shape=MSO_SHAPE.RECTANGLE)
    sh(s, x + 0.25, y, 5.7, 2.2, BG, shape=MSO_SHAPE.RECTANGLE,
       lines=[(t, 19, col, True), ("", 8, TXT, False)] + [(ln, 15, TXT, False) for ln in b.split("\n")],
       align=L, anchor=MID)

# ---------------------------------------------------------------- 10 前提と必要な情報
s = new_slide("この試算の前提と、正確にするために必要な情報", None, 10)
tx(s, 0.6, 1.5, 5.8, 0.5, "今回の前提（ガイドブックと同じ置き方）", size=18, color=NAVY, bold=True)
pre = ["自分はダブルプラン・研修済み", "生命共済3口・損害共済3口\n→ 1段目28％／2段目5％", "1人あたり 8,000ポイント（仮）",
       "家族の加入分 月2,500円", "一度きりのボーナスは入れない"]
for i, p in enumerate(pre):
    sh(s, 0.6, 2.1 + i * 0.92, 5.8, 0.8, BG, line=PALE, lines=p, size=14, color=TXT, align=L)
tx(s, 6.9, 1.5, 6, 0.5, "正確に出すために欲しい情報", size=18, color=NAVY, bold=True)
need = [("1", "概要書面（商品ごとのポイント）", "一番大きく効く"),
        ("2", "自分の加入状況（口数）", "1段目が15〜28％のどこか"),
        ("3", "紹介する人の平均的な入り方", "SIMだけ？共済も？"),
        ("4", "5万円は手取り？額面？", "8,800円を引くか"),
        ("5", "左右の置き方・上からの人", "スピルオーバーの見込み"),
        ("6", "やめる人の割合", "アップラインに聞く")]
for i, (n, t, sub) in enumerate(need):
    y = 2.1 + i * 0.76
    circle(s, 6.9, y + 0.05, 0.55, BLUE, n, size=14)
    tx(s, 7.6, y - 0.03, 5.4, 0.75, [(t, 15, NAVY, True), (sub, 12, GT, False)], spacing=1.0)

prs.save(OUT)
print("saved", OUT)



