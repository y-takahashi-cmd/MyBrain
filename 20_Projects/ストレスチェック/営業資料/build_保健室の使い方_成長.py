"""企業のオンライン保健室の使い方｜ストレスを成長の力に（社長向け）v0.1  2026-12-07"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

PRI = RGBColor(0x74, 0xB2, 0xE0); NAVY = RGBColor(0x1B, 0x3A, 0x5C); INK = RGBColor(0x24, 0x30, 0x3C)
GRAY = RGBColor(0x6B, 0x77, 0x85); LIGHT = RGBColor(0xEE, 0xF6, 0xFC); ORANGE = RGBColor(0xE8, 0x91, 0x3A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); PALE_O = RGBColor(0xFD, 0xF1, 0xE4); RED = RGBColor(0xD9, 0x5B, 0x4B)
GREEN = RGBColor(0x4E, 0xA7, 0x7A); LINEC = RGBColor(0xD6, 0xDE, 0xE6)
FONT = "游ゴシック"
ASSET = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\メインプレゼン_素材"
CARD = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\髙橋由香_組織力UP個性伸ばし方カード_おもて.png"
FOOT = "企業のオンライン保健室　LLC株式会社　髙橋 由香"

prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
page = [0]


def tb(s, x, y, w, h, paras, size=14, color=INK, bold=False, align=None, anchor=MSO_ANCHOR.TOP, lsp=1.15):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    t.word_wrap = True; t.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(t, m, Inches(0.04))
    if isinstance(paras, str): paras = paras.split("\n")
    for i, para in enumerate(paras):
        p = t.paragraphs[0] if i == 0 else t.add_paragraph()
        p.line_spacing = lsp
        if align: p.alignment = align
        runs = para if isinstance(para, list) else [(para, {})]
        for text, o in runs:
            r = p.add_run(); r.text = text; f = r.font; f.name = FONT
            f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold); f.color.rgb = o.get("color", color)
    return t


def box(s, x, y, w, h, fill=LIGHT, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.25):
    b = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0] = 0.08
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb = fill
    if line is None: b.line.fill.background()
    else: b.line.color.rgb = line; b.line.width = Pt(lw)
    b.shadow.inherit = False
    return b


def slide(kicker, title, sub=None):
    s = prs.slides.add_slide(prs.slide_layouts[6]); page[0] += 1
    box(s, 0, 0, 13.333, 0.12, fill=PRI, shape=MSO_SHAPE.RECTANGLE)
    tb(s, 0.6, 0.32, 10, 0.35, kicker, size=13, color=PRI, bold=True)
    tb(s, 0.6, 0.62, 12.1, 0.7, title, size=28, color=NAVY, bold=True)
    if sub: tb(s, 0.6, 1.32, 12.1, 0.45, sub, size=15, color=GRAY)
    s.shapes.add_picture(ASSET + r"\logo_mark.png", Inches(0.55), Inches(6.93), height=Inches(0.42))
    tb(s, 1.05, 7.0, 8, 0.3, FOOT, size=10, color=GRAY)
    tb(s, 12.2, 7.0, 0.6, 0.3, str(page[0]), size=10, color=GRAY, align=PP_ALIGN.RIGHT)
    return s


def line(s, x1, y1, x2, y2, color=LINEC, w=1.5):
    c = s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2)); c.line.color.rgb = color; c.line.width = Pt(w)
    return c


# ---------- 1 表紙
s = prs.slides.add_slide(prs.slide_layouts[6]); page[0] += 1
box(s, 0, 0, 13.333, 7.5, fill=LIGHT, shape=MSO_SHAPE.RECTANGLE)
box(s, 0, 0, 0.25, 7.5, fill=PRI, shape=MSO_SHAPE.RECTANGLE)
tb(s, 0.9, 0.9, 8.5, 0.5, "企業のオンライン保健室の使い方", size=20, color=PRI, bold=True)
tb(s, 0.9, 1.5, 8.6, 2.3, ["ストレスを「なくす」保健室ではなく、", [("ストレスを", {}), ("「成長の力」", {"color": ORANGE}), ("に", {})], "変える保健室です。"],
   size=32, color=NAVY, bold=True, lsp=1.25)
tb(s, 0.9, 4.0, 8.3, 1.2, ["人は、プレッシャーがあるから伸びる。", "その負荷が「伸びる負荷」になるように、社員と社長の両方を支えます。"], size=16, color=INK, lsp=1.4)
s.shapes.add_picture(ASSET + r"\nurse_chara.png", Inches(9.6), Inches(0.8), height=Inches(5.6))
s.shapes.add_picture(ASSET + r"\logo_mark.png", Inches(0.9), Inches(5.65), height=Inches(1.0))
tb(s, 2.15, 5.8, 6, 0.9, ["企業のオンライン保健室", "LLC株式会社　髙橋 由香（看護師・ストレスチェック実施者）"], size=14, color=NAVY, lsp=1.3)

# ---------- 2 問い
s = slide("はじめに", "「ストレスチェックをやると、会社が弱くなる」", "そう感じている社長さんに、まずお聞きしたいことがあります。")
qs = [("社員に「ストレス＝悪いもの」と教えるだけになっていませんか？", "負荷をかけること自体が、悪いことのように扱われていないか。"),
      ("結果が「負荷を下げる・休ませる」だけで終わっていませんか？", "それでは人は伸びず、仕事も回らなくなります。"),
      ("年に1回やって、その後は何も変わっていませんか？", "受けて終わりでは、チェックはただの「点」です。")]
for i, (q, a) in enumerate(qs):
    y = 2.05 + i * 1.2
    box(s, 0.6, y, 12.1, 1.0, fill=LIGHT)
    tb(s, 0.8, y + 0.1, 0.7, 0.8, "Q", size=30, color=PRI, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 1.5, y + 0.1, 11, 0.8, [[(q, {"size": 18, "bold": True, "color": NAVY})], [(a, {"size": 14, "color": GRAY})]], anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.6, 5.75, 12.1, 0.95, fill=PALE_O)
tb(s, 0.8, 5.8, 11.7, 0.85, [[("その感覚に、私も賛成です。", {"bold": True, "color": ORANGE, "size": 18})],
                              [("ストレスチェックを「社員を守るだけ」に使えば、会社は伸びません。企業のオンライン保健室は、使い方がちがいます。", {"size": 15})]],
   anchor=MSO_ANCHOR.MIDDLE)

# ---------- 3 私たちの考え（負荷と成長の山）
s = slide("私たちの考え", "人は、負荷があるから伸びる", "見るのは、ストレスの「量」ではなく「伸びる負荷か、折れる負荷か」です。")
X0, Y0, W, H = 1.2, 2.2, 7.0, 3.9  # グラフ領域
line(s, X0, Y0 + H, X0 + W, Y0 + H, GRAY, 1.5); line(s, X0, Y0, X0, Y0 + H, GRAY, 1.5)
# 山なりカーブ
import math
pts = []
for i in range(41):
    t = i / 40
    yv = math.exp(-((t - 0.5) ** 2) / 0.06)
    pts.append((X0 + 0.1 + t * (W - 0.2), Y0 + H - 0.15 - yv * (H - 0.6)))
ff = s.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]))
ff.add_line_segments([(Inches(x), Inches(y)) for x, y in pts[1:]], close=False)
cv = ff.convert_to_shape(); cv.fill.background(); cv.line.color.rgb = NAVY; cv.line.width = Pt(4)
# ゾーン
zones = [(0.0, 0.3, "少なすぎる", "退屈・伸びない\n任されていない", GRAY),
         (0.3, 0.7, "成長ゾーン", "ちょうどいい挑戦\n力が一番出る", GREEN),
         (0.7, 1.0, "回復が追いつかない", "すり減る・折れる\n辞める", RED)]
for a, b, name, desc, col in zones:
    zx = X0 + 0.1 + a * (W - 0.2); zw = (b - a) * (W - 0.2)
    tb(s, zx, Y0 + H + 0.08, zw, 0.35, name, size=14, bold=True, color=col, align=PP_ALIGN.CENTER)
    tb(s, zx, Y0 + H + 0.42, zw, 0.6, desc, size=11, color=GRAY, align=PP_ALIGN.CENTER, lsp=1.0)
line(s, X0 + 0.1 + 0.3 * (W - 0.2), Y0 + 0.2, X0 + 0.1 + 0.3 * (W - 0.2), Y0 + H, LINEC, 1)
line(s, X0 + 0.1 + 0.7 * (W - 0.2), Y0 + 0.2, X0 + 0.1 + 0.7 * (W - 0.2), Y0 + H, LINEC, 1)
tb(s, X0, Y0 - 0.4, W, 0.35, "横：負荷・プレッシャー（右ほど大きい）　縦：成果・成長", size=11, color=GRAY)
# 右の説明
box(s, 8.75, 2.2, 3.95, 4.5, fill=LIGHT)
tb(s, 8.95, 2.35, 3.6, 4.3, [[("負荷をゼロにしても、\n人は伸びません。", {"bold": True, "color": NAVY, "size": 15})], [("", {"size": 6})],
                             [("適度な緊張があるときに成果が一番上がることは、心理学でも古くから知られています（ヤーキーズ・ドッドソンの法則）。", {"size": 13})], [("", {"size": 6})],
                             [("問題は「負荷があること」ではなく、", {"size": 13})],
                             [("回復と支えがないまま、負荷だけが続くこと。", {"size": 13, "bold": True, "color": RED})], [("", {"size": 6})],
                             [("保健室は、社員を成長ゾーンに入れて、そこに居続けられるようにする所です。", {"size": 13, "bold": True, "color": GREEN})]], lsp=1.25)

# ---------- 4 違い（表）
s = slide("ちがい", "チェックで終わる使い方と、保健室の使い方", "ストレスチェックそのものは同じ。ちがうのは、結果の使い方です。")
rows = [("", "チェックで終わる使い方", "企業のオンライン保健室"),
        ("目的", "社員をストレスから守る", "社員が負荷を力に変えて伸びる"),
        ("ストレスの見方", "ストレス＝悪いもの", "伸びる負荷か、折れる負荷かを見分ける"),
        ("結果の使い方", "負荷を下げる・休ませる", "負荷のかけ方・任せ方・支え方を変える"),
        ("関わり方", "年1回受けて、結果を配って終わり", "面談と毎月の報告で、変化を追いかける"),
        ("社員にとって", "「守られる人」", "次の一歩を自分で決める人"),
        ("社長にとって", "義務を果たした記録", "任せ方・育て方を決める判断材料")]
colx = [(0.6, 2.2), (2.85, 4.6), (7.5, 5.2)]
for r, row in enumerate(rows):
    y = 1.95 + r * 0.66
    for c, (x, w) in enumerate(colx):
        if r == 0:
            if c == 0: continue
            b = box(s, x, y, w - 0.05, 0.58, fill=(GRAY if c == 1 else PRI), shape=MSO_SHAPE.RECTANGLE)
            tb(s, x, y, w - 0.05, 0.58, row[c], size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        else:
            fill = WHITE if c == 1 else (LIGHT if c == 2 else None)
            if c == 2: box(s, x, y, w - 0.05, 0.6, fill=LIGHT, shape=MSO_SHAPE.RECTANGLE)
            tb(s, x + 0.1, y, w - 0.25, 0.6, row[c], size=(14 if c == 0 else 15), bold=(c != 1),
               color=(GRAY if c == 0 else (INK if c == 1 else NAVY)), anchor=MSO_ANCHOR.MIDDLE)
    if r > 0: line(s, 0.6, y + 0.62, 12.7, y + 0.62, LINEC, 0.75)

# ---------- 5 成長ゾーンの3条件
s = slide("成長ゾーンに入る3つの条件", "同じ負荷でも、伸びる人と折れる人がいる", "ちがいは「本人の強さ」だけではありません。3つがそろうと、負荷は成長の力になります。")
items = [("挑戦", "ちょうどいい負荷", "少し背伸びすれば届く目標と、\n任された実感。\n負荷は「なくす」のではなく\n「合わせる」もの。", ORANGE),
         ("回復", "体の土台", "睡眠・食事・疲れのとり方。\n体が整っていないと、\n同じ負荷でも折れやすい。\n看護師の目で土台から整えます。", GREEN),
         ("任せ方", "個性に合ったかけ方", "まず任せると伸びる人、\n材料と見通しがあると伸びる人。\n人によって、力が出る\n負荷のかけ方がちがいます。", PRI)]
for i, (h, sub, body, col) in enumerate(items):
    x = 0.6 + i * 4.1
    box(s, x, 2.1, 3.85, 4.1, fill=WHITE, line=col, lw=2)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 1.27), Inches(2.3), Inches(1.3), Inches(1.3)); c.fill.solid(); c.fill.fore_color.rgb = col; c.line.fill.background()
    tb(s, x + 1.27, 2.3, 1.3, 1.3, h, size=22 if len(h) < 3 else 19, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.2, 3.7, 3.45, 0.45, sub, size=17, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    tb(s, x + 0.25, 4.2, 3.35, 1.9, body, size=13.5, color=INK, align=PP_ALIGN.CENTER, lsp=1.3)
    if i < 2: tb(s, x + 3.8, 3.7, 0.4, 0.5, "×", size=26, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
tb(s, 0.6, 6.33, 12.1, 0.5, [[("保健室は、この3つを「社員本人」と「社長」の両方から整えます。", {"bold": True, "color": NAVY})]], size=16, align=PP_ALIGN.CENTER)

# ---------- 6 使い方の全体像
s = slide("使い方の全体像", "1年間の流れ", "チェックを入口にして、面談と毎月の報告で「伸びる組織」をつくっていきます。")
steps = [("1", "社長と話す", "目指す会社の姿と\n社員への期待を\n最初に確かめる"),
         ("2", "ストレスチェック", "スマホで約10分。\n配信・集計は\n保健室が代行"),
         ("3", "個性伸ばし方\nカード", "一人ひとりの\n持ち味と力の出る\nかけ方を1枚に"),
         ("4", "個別面談", "看護師が\nオンラインで。\n本人が次の一歩を\n自分で決める"),
         ("5", "毎月の社長報告", "組織の傾向と\n任せ方・声かけの\nヒントをお渡し"),
         ("6", "変化を見て次へ", "半年・1年で\n変化をくらべ、\n次の挑戦を決める")]
for i, (n, h, body) in enumerate(steps):
    x = 0.6 + i * 2.05
    box(s, x, 2.15, 1.85, 3.6, fill=LIGHT if i % 2 == 0 else WHITE, line=PRI, lw=1)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.6), Inches(2.3), Inches(0.65), Inches(0.65)); c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background()
    tb(s, x + 0.6, 2.3, 0.65, 0.65, n, size=20, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.05, 3.0, 1.75, 0.8, h, size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.05, 3.9, 1.75, 1.8, body, size=11.5, color=INK, align=PP_ALIGN.CENTER, lsp=1.3)
    if i < 5: tb(s, x + 1.8, 3.6, 0.3, 0.5, "›", size=26, bold=True, color=PRI, align=PP_ALIGN.CENTER)
box(s, 0.6, 6.0, 12.1, 0.75, fill=PALE_O)
tb(s, 0.8, 6.0, 11.7, 0.75, [[("3〜5を毎月くり返すから、", {"size": 15}), ("「受けて終わり」ではなく、変化を追いかけられます。", {"size": 15, "bold": True, "color": ORANGE})]], anchor=MSO_ANCHOR.MIDDLE)

# ---------- 7 結果の読み方
s = slide("チェック結果の読み方", "「高ストレス＝弱い人」ではありません", "ストレスチェックの質問にも、「仕事の負担」「自分で決められる度合い」「周りの支え」が入っています。")
gx, gy, cw, ch = 1.6, 2.15, 3.3, 1.95
cells = [(0, 0, "伸びている", "負担は大きいが、自分で決められる\n→ 挑戦している状態", GREEN),
         (1, 0, "すり減る", "負担が大きく、自分で決められない\n→ ここに手を打つ", RED),
         (0, 1, "もっと任せられる", "余裕があり、自分で決められる\n→ 次の挑戦を渡すとき", PRI),
         (1, 1, "受け身になる", "負担も、決められる幅も小さい\n→ やる気が下がりやすい", GRAY)]
for cx, cy, h, body, col in cells:
    x = gx + cx * (cw + 0.1); y = gy + cy * (ch + 0.1)
    box(s, x, y, cw, ch, fill=WHITE, line=col, lw=2)
    tb(s, x + 0.15, y + 0.12, cw - 0.3, 0.5, h, size=18, bold=True, color=col)
    tb(s, x + 0.15, y + 0.7, cw - 0.3, 1.2, body, size=12.5, color=INK, lsp=1.25)
tb(s, gx, gy - 0.4, cw, 0.35, "自分で決められる", size=12, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
tb(s, gx + cw + 0.1, gy - 0.4, cw, 0.35, "自分で決められない", size=12, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
tb(s, 0.45, gy, 1.1, ch, "負担\n大きい", size=12, bold=True, color=GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.45, gy + ch + 0.1, 1.1, ch, "負担\n小さい", size=12, bold=True, color=GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s, 8.6, 2.15, 4.1, 4.0, fill=LIGHT)
tb(s, 8.8, 2.3, 3.75, 3.8, [[("負担を下げる前に、", {"bold": True, "color": NAVY, "size": 16})],
                           [("「任せる」と「支える」を足す。", {"bold": True, "color": ORANGE, "size": 16})], [("", {"size": 6})],
                           [("同じ「負担が大きい」でも、自分で決められて、周りの支えがある人は伸びています（仕事の要求度－コントロールモデル）。", {"size": 13})], [("", {"size": 6})],
                           [("保健室は結果を「守るべき人のリスト」としてではなく、「どこで任せ方・支え方を変えるか」の地図として読みます。", {"size": 13})]], lsp=1.25)
tb(s, 0.6, 6.3, 12, 0.4, "※ 医療が必要なサインがある方には、法律どおり医師の面接指導をご案内します。そこは保健室が責任をもって見ます。", size=11.5, color=GRAY)

# ---------- 8 個性伸ばし方カード
s = slide("組織力UP 個性伸ばし方カード", "同じ言葉でも、届き方は人によってちがう", "一人ひとりの「力が出るかけ方」を1枚にして、社長・上司が任せ方に迷わないようにします。")
s.shapes.add_picture(CARD, Inches(0.6), Inches(2.0), width=Inches(6.6))
tb(s, 0.6, 6.0, 6.6, 0.4, "例：髙橋由香のカード", size=12, color=GRAY, align=PP_ALIGN.CENTER)
pts8 = [("パワーカラー・心のエンジン", "その人が何で動くか、何を大事にするか"),
        ("利き脳タイプ", "切りひらく／組み立てる／支える／つなぐ"),
        ("動き出し方", "まず体が動くか、納得するまで集めてから動くか"),
        ("伝わり方", "気持ちで受け取るか、理屈・データで受け取るか"),
        ("心のテンポ", "過去の経験から考えるか、心がゆっくり動くか早いか"),
        ("わたしへのひとこと", "本人の言葉で「こうしてもらえると走れる」")]
for i, (h, b) in enumerate(pts8):
    y = 1.95 + i * 0.66
    box(s, 7.55, y, 0.12, 0.55, fill=PRI, shape=MSO_SHAPE.RECTANGLE)
    tb(s, 7.8, y - 0.03, 4.9, 0.7, [[(h, {"bold": True, "color": NAVY, "size": 15})], [(b, {"size": 12.5, "color": INK})]], lsp=1.1)
box(s, 7.55, 5.95, 5.15, 0.75, fill=PALE_O)
tb(s, 7.7, 5.95, 4.9, 0.75, [[("たとえば由香は、", {"size": 13}), ("材料をたっぷり渡すと、決まったら先頭で走るタイプ。", {"size": 13, "bold": True, "color": ORANGE})]], anchor=MSO_ANCHOR.MIDDLE)

# ---------- 9 面談
s = slide("個別面談でやること", "甘やかす場所ではなく、自分で決める場所", "看護師がオンラインでじっくり話を聴きます。でも、答えを出すのは本人です。")
flow = [("今を整理する", "仕事・体・気持ちの\n今の状態を一緒に整理"),
        ("体の土台を見る", "睡眠・食事・疲れ方。\n力が出ない原因を\n体の側からも見る"),
        ("どうしたいか", "本人が「本当は\nどうしたいか」を\n自分の言葉にする"),
        ("次の一歩を決める", "次の面談までに\nやることを\n本人が決める")]
for i, (h, b) in enumerate(flow):
    x = 0.6 + i * 3.1
    box(s, x, 2.05, 2.8, 2.55, fill=LIGHT)
    tb(s, x + 0.15, 2.2, 2.5, 0.5, h, size=17, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    tb(s, x + 0.15, 2.8, 2.5, 1.8, b, size=13.5, color=INK, align=PP_ALIGN.CENTER, lsp=1.3)
    if i < 3: tb(s, x + 2.78, 3.0, 0.35, 0.5, "›", size=28, bold=True, color=PRI, align=PP_ALIGN.CENTER)
box(s, 0.6, 4.95, 5.95, 1.5, fill=WHITE, line=ORANGE, lw=1.5)
tb(s, 0.8, 5.0, 5.6, 1.65, [[("保健室を「逃げ場」にしません", {"bold": True, "color": ORANGE, "size": 15})],
                           [("体調や仕事のことを上司に伝えるのは本人です。保健室が代わりに言うのではなく、本人が自分で言えるように支えます。", {"size": 13})]], lsp=1.25)
box(s, 6.75, 4.95, 5.95, 1.5, fill=WHITE, line=PRI, lw=1.5)
tb(s, 6.95, 5.0, 5.6, 1.65, [[("安全の線は、しっかり守ります", {"bold": True, "color": NAVY, "size": 15})],
                            [("保健室は診断や治療はしません。\n医療が必要なサインがあるときは、医師につなぎます。", {"size": 13})]], lsp=1.25)

# ---------- 10 社長が受け取るもの
s = slide("社長が受け取るもの", "毎月の報告で、「任せ方」と「育て方」が決めやすくなる")
gets = [("組織の今", "負担・裁量・支えのバランスを、部署ごと・全国平均とくらべて見える形に。"),
        ("どこに手を打つか", "「すり減っている所」と「もっと任せられる所」。負荷を下げる所と、上げてよい所の両方をお伝えします。"),
        ("一人ひとりへのかけ方", "「この人にはこう伝えると動きやすい」「次の挑戦を渡すタイミング」のヒント。"),
        ("変化の記録", "前回とくらべて、何が変わったか。手を打った結果が見えるので、次の判断ができます。")]
for i, (h, b) in enumerate(gets):
    x = 0.6 + (i % 2) * 6.15; y = 1.6 + (i // 2) * 2.15
    box(s, x, y, 5.95, 1.95, fill=LIGHT)
    tb(s, x + 0.25, y + 0.15, 5.5, 0.5, h, size=18, bold=True, color=NAVY)
    tb(s, x + 0.25, y + 0.7, 5.5, 1.2, b, size=14, color=INK, lsp=1.3)
box(s, 0.6, 5.95, 12.1, 0.8, fill=WHITE, line=LINEC, lw=1)
tb(s, 0.8, 5.95, 11.7, 0.8, [[("個人のストレスチェック結果は、法律どおり本人の同意なしに会社へは出しません。面談で話したことも、そのままではなく「社長の判断に役立つ形」にしてお伝えします。だから社員は本音を話せます。", {"size": 13})]], anchor=MSO_ANCHOR.MIDDLE, lsp=1.25)

# ---------- 11 わたしについて
s = slide("わたしについて", "髙橋 由香（看護師・ストレスチェック実施者）")
s.shapes.add_picture(ASSET + r"\nurse_chara.png", Inches(0.6), Inches(1.55), height=Inches(5.1))
about = [("医療の現場から、会社へ", "看護師として医療現場の経験を積んだ後、予防医学・NLP心理学・コーチング・プロファイリングを統合した独自の「海音式メソッド」で、人を丸ごと見る支援をしています。"),
         ("「体が資本」を誰より知っている", "実は、過去に6回ほど死にかけています。だからこそ、体の土台が整っていないと人は力を出せないことを、身をもって知っています。"),
         ("会社で起きた変化", "来られなくなった社員の回復を支え、右腕社員の退職を防ぎ、残業を減らしながら売上を保てた会社があります。"),
         ("わたしの願い", "日本中の働く人が、心も体もイキイキと働き続けられる社会をつくること。")]
for i, (h, b) in enumerate(about):
    y = 1.55 + i * 1.3
    box(s, 4.6, y + 0.05, 0.12, 1.05, fill=ORANGE if i == 3 else PRI, shape=MSO_SHAPE.RECTANGLE)
    tb(s, 4.85, y, 7.9, 1.25, [[(h, {"bold": True, "color": NAVY, "size": 16})], [(b, {"size": 13.5})]], lsp=1.2)

# ---------- 12 プランと料金・はじめかた
s = slide("プランと料金・はじめかた", "まずは社長と30分お話しするところから")
plans = [("ライト", "2,600円", "ストレスチェック（年1回）\n集団分析レポート（簡易版）\n報告書（PDF）\n※面談・フォローは含みません", GRAY),
         ("スタンダード", "5,400円", "ストレスチェック（年1回）\n集団分析レポート（詳細版）\n会社のご担当者さまへの\n相談サポート", PRI),
         ("プレミアム（おすすめ）", "14,400円", "ストレスチェック（年1回）\n集団分析レポート（詳細版）\n高ストレスの方との面談・相談\n継続フォロー・組織サポート", ORANGE)]
for i, (n, price, body, col) in enumerate(plans):
    x = 0.6 + i * 2.75
    box(s, x, 1.55, 2.6, 0.5, fill=col, shape=MSO_SHAPE.RECTANGLE)
    tb(s, x, 1.55, 2.6, 0.5, n, size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    box(s, x, 2.05, 2.6, 3.2, fill=WHITE, line=col, shape=MSO_SHAPE.RECTANGLE, lw=1.25)
    tb(s, x + 0.1, 2.15, 2.4, 0.6, [[(price, {"size": 24, "bold": True, "color": col}), ("／人・年", {"size": 11, "color": GRAY})]], align=PP_ALIGN.CENTER)
    tb(s, x + 0.15, 2.85, 2.35, 2.35, body, size=11.5, color=INK, lsp=1.35)
tb(s, 0.6, 5.32, 8.1, 0.75, ["初期費用 50,000円（2年目からはかかりません）。", "面談・毎月の報告・個性伸ばし方カードを含む継続支援は、人数と回数に合わせてお見積りします。"], size=11.5, color=GRAY, lsp=1.25)
box(s, 9.0, 1.55, 3.7, 4.5, fill=LIGHT)
tb(s, 9.2, 1.65, 3.3, 0.45, "はじめかた", size=17, bold=True, color=NAVY)
st = [("1", "社長と30分お話", "会社の目指す姿と、今のお悩み"),
      ("2", "小さく始める", "人数・部署をしぼってもOK"),
      ("3", "報告会で確かめる", "効果を見てから広げる")]
for i, (n, h, b) in enumerate(st):
    y = 2.2 + i * 1.2
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.2), Inches(y + 0.08), Inches(0.5), Inches(0.5)); c.fill.solid(); c.fill.fore_color.rgb = PRI; c.line.fill.background()
    tb(s, 9.2, y + 0.08, 0.5, 0.5, n, size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 9.85, y, 2.8, 1.0, [[(h, {"bold": True, "color": NAVY, "size": 14})], [(b, {"size": 12})]], lsp=1.15)
box(s, 0.6, 6.15, 12.1, 0.6, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
tb(s, 0.6, 6.15, 12.1, 0.6, "TEL　042-306-6630　／　MAIL　info@kokorocare.business　／　WEB　https://kokorocare.business/", size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

prs.save(sys.argv[1]); print("saved")
