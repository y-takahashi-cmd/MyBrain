"""年末特別エネルギーお茶会「2027年、あなたは何を振り切る？」スライド作成（2026-12-24）
- 由香さんの依頼文（12/24）どおり23枚・全ページにノート
- 色：黄金色・シャンパンゴールド・白（紫・茶・赤は使わない／丸い背景も使わない）
- 写真は人の顔を出さない風景・静物（Codex）。絵の上に字を重ねない
- リナシータの料金・日程・URLは未確定なので載せない
"""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "画像")
OUT = os.path.join(BASE, "年末エネルギーお茶会_2027年あなたは何を振り切る_v0.1.pptx")
NOTES = os.path.join(BASE, "notes_v0.1.md")

WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CHAMP = RGBColor(0xF7, 0xEF, 0xDD)     # シャンパン（背景）
CHAMP2 = RGBColor(0xEF, 0xE2, 0xC2)
GOLD = RGBColor(0xC9, 0x9A, 0x2E)      # 黄金色
GOLD_D = RGBColor(0xA8, 0x7C, 0x1E)    # 字に使う濃い金
GOLD_L = RGBColor(0xE9, 0xCF, 0x8A)
INK = RGBColor(0x26, 0x30, 0x40)       # 字（濃い墨紺）
SUB = RGBColor(0x5E, 0x66, 0x72)
GRAY = RGBColor(0xB8, 0xBC, 0xC2)
SKY = RGBColor(0xDC, 0xEB, 0xF5)

HEAD = "UD デジタル 教科書体 N-B"
BODY = "BIZ UDPゴシック"

W, H = 33.867, 19.05
prs = Presentation()
prs.slide_width, prs.slide_height = Cm(W), Cm(H)


def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=1.0, adj=None):
    s = sl.shapes.add_shape(shape, Cm(x), Cm(y), Cm(w), Cm(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    s.shadow.inherit = False
    if adj is not None:
        s.adjustments[0] = adj
    return s


def text(sl, x, y, w, h, lines, size=28, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.15):
    tb = sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if isinstance(lines, str):
        lines = [(ln, size, color, bold, font) for ln in lines.split("\n")]
    for i, item in enumerate(lines):
        t, sz, col, b, f = (list(item) + [size, color, bold, font][len(item) - 1:])[:5]
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = t
        r.font.size = Pt(sz)
        r.font.color.rgb = col
        r.font.bold = b
        r.font.name = f
        rPr = r._r.get_or_add_rPr()
        for tag in ("latin", "ea"):
            el = rPr.find(qn("a:" + tag))
            if el is None:
                el = rPr.makeelement(qn("a:" + tag), {})
                rPr.append(el)
            el.set("typeface", f)
    return tb


def pic_fill(sl, name, x, y, w, h, fx=0.5, fy=0.5):
    path = os.path.join(IMG, name + ".png")
    if not os.path.exists(path):
        box(sl, x, y, w, h, fill=CHAMP2)
        text(sl, x, y, w, h, f"（写真：{name}）", size=18, color=SUB, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        return None
    iw, ih = Image.open(path).size
    p = sl.shapes.add_picture(path, Cm(x), Cm(y), Cm(w), Cm(h))
    br, ir = w / h, iw / ih
    if ir > br:
        keep = br / ir
        p.crop_left, p.crop_right = (1 - keep) * fx, (1 - keep) * (1 - fx)
    else:
        keep = ir / br
        p.crop_top, p.crop_bottom = (1 - keep) * fy, (1 - keep) * (1 - fy)
    return p


def arrow(sl, x1, y1, x2, y2, color=GOLD, lw=3.0):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(x1), Cm(y1), Cm(x2), Cm(y2))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return c


def page(bg=WHITE):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    box(sl, 0, 0, W, H, fill=bg)
    return sl


def gold_rule(sl, x, y, w):
    box(sl, x, y, w, 0.12, fill=GOLD)


def footer(sl):
    text(sl, 1.4, H - 1.1, 20, 0.7, "2027年、あなたは何を振り切る？　｜　髙橋由香", size=12, color=SUB)


def title(sl, t, y=1.0, size=40, x=1.6, w=None):
    w = w or (W - 3.2)
    n = t.count("\n") + 1
    h = size * 0.0353 * 1.3 * n + 0.3
    text(sl, x, y, w, h, t, size=size, font=HEAD, color=INK, anchor=MSO_ANCHOR.TOP)
    gold_rule(sl, x, y + h + 0.15, 4.0)


def bullets(sl, x, y, w, items, size=28, gap=1.55, mark="◆", mcol=GOLD):
    for i, it in enumerate(items):
        yy = y + i * gap
        text(sl, x, yy, 1.0, gap, mark, size=size - 8, color=mcol, anchor=MSO_ANCHOR.MIDDLE)
        text(sl, x + 1.1, yy, w - 1.1, gap, it, size=size, color=INK, anchor=MSO_ANCHOR.MIDDLE)


def split_img(sl, name, side="L", iw=13.0, fx=0.5):
    x = 0 if side == "L" else W - iw
    pic_fill(sl, name, x, 0, iw, H, fx=fx)
    box(sl, (iw - 0.12) if side == "L" else (W - iw), 0, 0.12, H, fill=GOLD)
    return (iw + 1.4, W - iw - 2.8) if side == "L" else (1.6, W - iw - 2.8)


# ======================================================================
# 1 表紙
sl = page(WHITE)
pic_fill(sl, "01_cover", 0, 0, W, 11.6, fy=0.45)
box(sl, 0, 11.6, W, 0.14, fill=GOLD)
text(sl, 1.6, 12.2, W - 3.2, 2.6, "2027年、あなたは何を振り切る？", size=54, font=HEAD, color=INK,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 14.9, W - 3.2, 1.3, "〜2027年を最高の一年にするためのエネルギーの使い方〜", size=24, color=GOLD_D,
     align=PP_ALIGN.CENTER, bold=True)
text(sl, 1.6, 16.6, W - 3.2, 1.2, "年末特別エネルギーお茶会　｜　講師　髙橋由香", size=20, color=SUB, align=PP_ALIGN.CENTER)

# 2 2027年はどんな一年に
sl = page(WHITE)
tx, tw = split_img(sl, "02_road", "L", 12.5)
title(sl, "2027年は、\nどんな一年になる？", x=tx, w=tw, size=34, y=0.6)
text(sl, tx, 4.6, tw, 2.6, "エネルギー的な見立てでは、\n「厳しい年」とも言われています", size=24, color=SUB, spacing=1.25)
box(sl, tx, 7.4, (tw - 0.8) / 2, 5.6, fill=CHAMP, line=GRAY, lw=1)
text(sl, tx, 7.4, (tw - 0.8) / 2, 5.6, [("周りに", 26, SUB, False), ("流される", 34, SUB, True), ("生き方", 26, SUB, False)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
bx = tx + (tw - 0.8) / 2 + 0.8
box(sl, bx, 7.4, (tw - 0.8) / 2, 5.6, fill=GOLD, line=GOLD, lw=1)
text(sl, bx, 7.4, (tw - 0.8) / 2, 5.6, [("自分で", 26, WHITE, False), ("流れをつくる", 34, WHITE, True), ("生き方", 26, WHITE, False)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, tx, 14.0, tw, 1.6, "あなたは、どちらを選びますか？", size=32, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
text(sl, tx, 16.4, tw, 1.0, "※エネルギー的な見立ては、科学的な未来予測ではありません", size=14, color=SUB, align=PP_ALIGN.CENTER)

# 3 振り切るとは
sl = page(WHITE)
tx, tw = split_img(sl, "05_flight", "R", 12.5)
title(sl, "振り切るとは、\nただ頑張ることではない", x=tx, w=tw, size=36, y=0.9)
bullets(sl, tx, 5.2, tw, ["自分の能力を、出し惜しみしない", "自分の可能性を、自分で制限しない",
                          "本当に望む方向へ、エネルギーを注ぐ", "自分の性質に合った生き方を選ぶ"], size=27, gap=2.4)
footer(sl)

# 4 アクセルとブレーキ
sl = page(WHITE)
title(sl, "アクセルとブレーキを、同時に踏んでいませんか？", size=36)
# 車の図
cx, cy = 2.4, 6.0
box(sl, cx + 2.2, cy, 7.6, 2.4, fill=GOLD_L, shape=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, adj=0.45)
box(sl, cx, cy + 2.2, 12.0, 3.0, fill=GOLD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.25)
for wx in (cx + 1.6, cx + 8.0):
    box(sl, wx, cy + 4.4, 2.4, 2.4, fill=INK, shape=MSO_SHAPE.OVAL)
    box(sl, wx + 0.7, cy + 5.1, 1.0, 1.0, fill=GRAY, shape=MSO_SHAPE.OVAL)
text(sl, cx, cy + 2.4, 12.0, 2.6, "あなた", size=30, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
arrow(sl, cx + 12.4, cy + 3.7, cx + 15.6, cy + 3.7, GOLD, 6)
text(sl, cx + 12.2, cy + 1.6, 4.0, 1.4, "進みたい", size=22, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
arrow(sl, cx - 0.2, cy + 3.7, cx - 2.0, cy + 3.7, GRAY, 6)
text(sl, cx - 2.3, cy + 1.6, 3.0, 1.4, "止める", size=20, bold=True, color=SUB, align=PP_ALIGN.CENTER)
text(sl, 1.6, 14.2, 16.0, 2.4, "前に進む力が、\nブレーキで消えていく", size=26, bold=True, color=INK, align=PP_ALIGN.CENTER,
     spacing=1.2)
box(sl, 18.4, 4.6, 14.0, 12.6, fill=CHAMP)
bullets(sl, 19.0, 5.0, 13.0, ["やりたいのに、人の目が気になる", "能力があるのに、遠慮する", "変わりたいのに、今にしがみつく",
                              "豊かになりたいのに、受け取れない", "自分の人生なのに、許可を待つ"], size=21, gap=2.35, mark="▶",
        mcol=GRAY)
footer(sl)

# 5 エネルギーはどこに
sl = page(WHITE)
title(sl, "あなたのエネルギーは、どこに使われていますか？", size=36)
# 左：分散
box(sl, 1.6, 4.6, 14.8, 12.4, fill=CHAMP)
text(sl, 1.6, 4.8, 14.8, 1.2, "ちらばっている", size=24, bold=True, color=SUB, align=PP_ALIGN.CENTER)
ccx, ccy = 9.0, 11.0
box(sl, ccx - 2.0, ccy - 0.9, 4.0, 1.8, fill=GOLD_L, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.3)
text(sl, ccx - 2.0, ccy - 0.9, 4.0, 1.8, "わたし", size=22, bold=True, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
spots = [("過去への後悔", 2.0, 6.4), ("未来への不安", 11.0, 6.4), ("他人の評価", 1.9, 10.4),
         ("人への気遣い", 12.4, 10.4), ("失敗への恐れ", 2.0, 14.6), ("やりたいこと", 11.0, 14.6)]
for lab, lx, ly in spots:
    col = GOLD_D if lab == "やりたいこと" else SUB
    text(sl, lx, ly, 4.6, 1.2, lab, size=19, bold=True, color=col, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tx_, ty_ = lx + 2.3, ly + 0.6           # ラベルの中心
    dx, dy = tx_ - ccx, ty_ - ccy
    d = (dx * dx + dy * dy) ** 0.5
    s0, s1 = 2.2 / d, 1 - (2.9 if abs(dy) < 1 else 1.4) / d           # 「わたし」の外から、ラベルの手前まで
    arrow(sl, ccx + dx * s0, ccy + dy * s0, ccx + dx * s1, ccy + dy * s1, GOLD if lab == "やりたいこと" else GRAY, 2)
# 右：集中
box(sl, 17.4, 4.6, 14.8, 12.4, fill=WHITE, line=GOLD, lw=1.5)
text(sl, 17.4, 4.8, 14.8, 1.2, "望む方向に集まっている", size=24, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
box(sl, 18.4, 9.6, 4.0, 1.8, fill=GOLD_L, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.3)
text(sl, 18.4, 9.6, 4.0, 1.8, "わたし", size=22, bold=True, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for dy in (-1.4, -0.5, 0.4, 1.3):
    arrow(sl, 22.6, 10.5 + dy * 0.6, 26.2, 10.5 + dy * 0.25, GOLD, 4)
box(sl, 26.4, 8.6, 5.2, 3.8, fill=GOLD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.15)
text(sl, 26.4, 8.6, 5.2, 3.8, "本当に\nやりたいこと", size=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 17.8, 13.6, 14.0, 2.6, "意識・時間・労力が\nひとつの方向へ", size=22, color=INK, align=PP_ALIGN.CENTER, spacing=1.2)
footer(sl)

# 6 振り切る方向は人によって違う
sl = page(WHITE)
title(sl, "振り切る方向は、人によって違う", size=38)
rows = [("人に尽くしすぎる人", "自分の喜びを優先する"), ("アイデアが豊富な人", "実行することに振り切る"),
        ("完璧主義な人", "完璧を待たずに挑戦する"), ("リーダーの資質がある人", "遠慮せず人を率いる"),
        ("人を楽しませる才能がある人", "自分自身も楽しむ"), ("頑張りすぎる人", "休む・人に任せる"),
        ("人の評価が気になる人", "自分の価値観で生きる")]
for i, (a, b) in enumerate(rows):
    y = 4.5 + i * 1.72
    box(sl, 1.6, y, 13.6, 1.5, fill=CHAMP)
    text(sl, 2.0, y, 13.2, 1.5, a, size=22, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    arrow(sl, 15.6, y + 0.75, 17.6, y + 0.75, GOLD, 3)
    box(sl, 18.0, y, 14.2, 1.5, fill=WHITE, line=GOLD, lw=1.25)
    text(sl, 18.4, y, 13.8, 1.5, b, size=23, bold=True, color=GOLD_D, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 16.6, W - 3.2, 1.2, "全員が同じ方向に頑張らなくていい。まず、自分の性質を知る。", size=22, bold=True, color=INK,
     align=PP_ALIGN.CENTER)

# 7 能力を何％
sl = page(WHITE)
title(sl, "あなたは、自分の能力を\n何％使えていますか？", size=40, y=0.8)
bx, by, bw = 2.4, 7.6, 29.0
box(sl, bx, by, bw, 1.6, fill=CHAMP2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.5)
box(sl, bx, by, bw * 0.42, 1.6, fill=GOLD, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.5)
for pct in (0, 25, 50, 75, 100):
    text(sl, bx + bw * pct / 100 - 1.5, by + 1.9, 3.0, 1.0, f"{pct}%", size=18, color=SUB, align=PP_ALIGN.CENTER)
box(sl, bx + bw * 0.42 - 1.6, by - 2.2, 3.2, 1.8, fill=WHITE, line=GOLD, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.3)
text(sl, bx + bw * 0.42 - 1.6, by - 2.2, 3.2, 1.8, "？％", size=28, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)
qs = ["自分の強みを、知っていますか？", "その才能を、十分に使えていますか？", "もっと発揮できたら、人生はどう変わる？"]
for i, q in enumerate(qs):
    text(sl, 3.0, 11.4 + i * 1.75, W - 6, 1.6, q, size=26, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 16.8, W - 3.2, 0.9, "※数字は、あなたの感覚でかまいません", size=15, color=SUB, align=PP_ALIGN.CENTER)

# 8 なぜ変われないのか
sl = page(WHITE)
title(sl, "なぜ、変わりたいのに変われないのか？", size=38)
bullets(sl, 1.8, 4.6, 16.0, ["頭ではわかっているのに、動けない", "同じ悩みを、くり返す", "決意しても、元に戻る",
                             "強みを知っていても、使えない", "頑張っているのに、結果につながらない"], size=23, gap=2.0, mark="▶",
        mcol=GRAY)
box(sl, 18.6, 4.6, 13.6, 10.0, fill=CHAMP)
text(sl, 19.2, 5.0, 12.4, 1.4, "そこに関係していること", size=22, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
for i, k in enumerate(["思考のくせ", "感情", "過去の経験", "身体の状態", "行動パターン"]):
    yy = 6.8 + i * 1.5
    box(sl, 20.4, yy, 10.0, 1.2, fill=WHITE, line=GOLD_L, lw=1)
    text(sl, 20.4, yy, 10.0, 1.2, k, size=22, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 15.4, W - 3.2, 1.8, "自分を責めるのではなく、自分の「仕組み」を知る", size=30, bold=True, color=GOLD_D,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 9 振り切る≠無謀
sl = page(WHITE)
tx, tw = split_img(sl, "06_path", "L", 12.5)
title(sl, "振り切ることと、\n無謀になることは違う", x=tx, w=tw, size=36, y=0.9)
bullets(sl, tx, 5.0, tw, ["自分の本質を活かす", "自分の可能性を信じる", "自分で選ぶ", "必要な行動を起こす",
                          "心と体・生活を犠牲にしない"], size=26, gap=1.85)
box(sl, tx, 14.6, tw, 2.4, fill=GOLD)
text(sl, tx, 14.6, tw, 2.4, "楽しむこと・休むことに振り切ってもいい", size=26, bold=True, color=WHITE,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 10-14 書き出しワーク
works = ["2026年、\n本当はやりたかったのに\nできなかったことは？", "何が、自分に\nブレーキをかけていた？",
         "2027年、もうやめたい\n生き方は？", "誰にも遠慮しなくていいなら、\n何をしたい？",
         "2027年12月31日、\nどんな自分に\nなっていたら最高？"]
for i, q in enumerate(works, 1):
    sl = page(WHITE)
    pic_fill(sl, "03_work", 0, 0, 7.0, H, fx=0.5)
    box(sl, 6.88, 0, 0.12, H, fill=GOLD)
    text(sl, 8.6, 2.2, 10, 1.4, f"書き出しワーク　Q{i} / 5", size=22, bold=True, color=GOLD_D)
    text(sl, 8.6, 5.0, W - 10.2, 7.0, q, size=42, font=HEAD, color=INK, anchor=MSO_ANCHOR.MIDDLE, spacing=1.3)
    gold_rule(sl, 8.6, 12.8, 4.0)
    text(sl, 8.6, 14.6, W - 10.2, 1.4, "ノートに、思いつくまま書いてみてください", size=22, color=SUB)

# 15 一人ひとりへ
sl = page(WHITE)
pic_fill(sl, "08_tea", 0, 0, W, 6.4, fy=0.55)
box(sl, 0, 6.4, W, 0.12, fill=GOLD)
text(sl, 1.6, 7.0, W - 3.2, 2.0, "あなたの生まれ持った性質と、エネルギーの使い方", size=36, font=HEAD, color=INK,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 9.2, W - 3.2, 1.2, "おひとりずつ、ワンポイントアドバイス（1人 約10分）", size=22, color=GOLD_D, bold=True,
     align=PP_ALIGN.CENTER)
cards = ["本来持っている\n強み", "手放したい\n思考", "エネルギーを\n注ぐ方向", "2027年の\n振り切りポイント"]
cw = (W - 3.2 - 3 * 0.8) / 4
for i, c in enumerate(cards):
    x = 1.6 + i * (cw + 0.8)
    box(sl, x, 11.2, cw, 4.6, fill=CHAMP, line=GOLD_L, lw=1)
    box(sl, x, 11.2, cw, 0.25, fill=GOLD)
    text(sl, x, 11.4, cw, 4.4, c, size=25, bold=True, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.2)
text(sl, 1.6, 16.5, W - 3.2, 1.0, "話したくないことは、話さなくて大丈夫です", size=18, color=SUB, align=PP_ALIGN.CENTER)

# 16 振り切り宣言
sl = page(CHAMP)
title(sl, "2027年　私の振り切り宣言", size=40)
box(sl, 2.4, 4.6, W - 4.8, 9.4, fill=WHITE, line=GOLD, lw=2)
lines = [("私は2027年、", ""), ("「　　　　　　　　　」を振り切り、", ""), ("「　　　　　　　　　」にエネルギーを注ぎ、", ""),
         ("「　　　　　　　　　」な一年にします！", "")]
for i, (t, _) in enumerate(lines):
    text(sl, 4.0, 5.2 + i * 2.1, W - 8.0, 1.9, t, size=32, font=HEAD, color=INK, anchor=MSO_ANCHOR.MIDDLE)
box(sl, 2.4, 14.6, W - 4.8, 2.4, fill=GOLD)
text(sl, 2.4, 14.6, W - 4.8, 2.4, "最初の一歩：「　　　　　　　　　　」から始めます", size=28, bold=True, color=WHITE,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 17 知る≠使いこなす（階段）
sl = page(WHITE)
title(sl, "自分を知ることと、\n自分を使いこなすことは違う", size=36, y=0.8)
steps = ["自分を知る", "自分を理解する", "思考・行動の\nくせに気づく", "自分に合った\n方法を学ぶ", "実践する", "本来の能力を\n発揮する"]
sw = 4.9
for i, s in enumerate(steps):
    x = 1.6 + i * (sw + 0.3)
    hh = 3.0 + i * 1.6
    y = 17.4 - hh
    last = i == len(steps) - 1
    box(sl, x, y, sw, hh, fill=GOLD if last else (GOLD_L if i >= 3 else CHAMP2))
    text(sl, x, y + 0.2, sw, 2.2, s, size=18, bold=True, color=WHITE if last else INK, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)
text(sl, 1.6, 9.0, 10.0, 1.4, "今日のお茶会は、ここまで", size=20, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
arrow(sl, 6.6, 10.5, 6.6, 12.6, GOLD, 2.5)

# 18 可能性を広げるために
sl = page(WHITE)
tx, tw = split_img(sl, "04_door", "R", 12.5)
title(sl, "自分の可能性を、\nもっと広げるために", x=tx, w=tw, size=36, y=0.9)
qs = ["今まで何度、変わりたいと思いましたか？", "同じ悩みを、くり返していませんか？", "自分に合った生き方を、知りたくありませんか？",
      "自分の力を、もっと発揮したくありませんか？"]
for i, q in enumerate(qs):
    text(sl, tx, 5.0 + i * 2.2, tw, 2.0, q, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)
box(sl, tx, 14.4, tw, 2.6, fill=CHAMP)
text(sl, tx + 0.4, 14.4, tw - 0.8, 2.6, "自分に合った方法を学ぶこと、\n伴走者がいることも、ひとつの選択肢", size=22, bold=True, color=GOLD_D,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.2)

# 19 ラボラトーリオ・リナシータ（神殿の図）
sl = page(WHITE)
text(sl, 1.6, 0.8, W - 3.2, 1.6, "ラボラトーリオ・リナシータ", size=42, font=HEAD, color=INK, align=PP_ALIGN.CENTER)
text(sl, 1.6, 2.5, W - 3.2, 1.2, "自分を知り、自分を理解し、自分を使いこなす　─　カノンメソッドの集大成", size=21, color=GOLD_D,
     bold=True, align=PP_ALIGN.CENTER)
# 屋根＝本来の能力
box(sl, 7.4, 4.2, 19.0, 1.8, fill=GOLD, shape=MSO_SHAPE.TRAPEZOID, adj=0.25)
text(sl, 7.4, 4.2, 19.0, 1.8, "本来の能力を発揮する", size=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)
box(sl, 8.2, 6.2, 17.4, 1.7, fill=GOLD_L)
text(sl, 8.2, 6.2, 17.4, 1.7, "行動　（戦略的コーチング）", size=22, bold=True, color=INK, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)
pillars = [("思考", "言葉の使い方\nNLP"), ("感情", "心理学"), ("エネルギー", "エネルギーの\n理解")]
for i, (a, b) in enumerate(pillars):
    x = 9.0 + i * 5.6
    box(sl, x, 8.1, 4.6, 6.0, fill=CHAMP, line=GOLD_L, lw=1)
    text(sl, x, 8.4, 4.6, 1.4, a, size=24, bold=True, color=GOLD_D, align=PP_ALIGN.CENTER)
    text(sl, x, 10.2, 4.6, 3.4, b, size=18, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.15)
box(sl, 8.2, 14.3, 17.4, 1.7, fill=GOLD_L)
text(sl, 8.2, 14.3, 17.4, 1.7, "身体　（予防医学）", size=22, bold=True, color=INK, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)
box(sl, 1.6, 6.2, 5.6, 9.8, fill=WHITE, line=GOLD, lw=1.5)
text(sl, 1.6, 6.4, 5.6, 9.4, [("ライフ", 20, GOLD_D, True), ("プロファイリング", 18, GOLD_D, True), ("", 10, INK, False),
                               ("自分の\n設計図を知る", 18, INK, False)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
arrow(sl, 7.3, 11.1, 8.1, 11.1, GOLD, 2.5)
text(sl, 26.6, 6.2, 5.8, 9.8, "身体・思考・感情・\nエネルギー・行動は\nつながっている", size=19, color=SUB, anchor=MSO_ANCHOR.MIDDLE,
     spacing=1.3)
footer(sl)

# 20 目指す未来
sl = page(WHITE)
title(sl, "リナシータで目指す未来", size=40)
goals = ["自分の性質や才能を理解する", "くり返してきた思考のくせに気づく", "自分に合った行動ができるようになる",
         "自分の能力を、仕事や人生に活かす", "自分が望む人生に向かって進む", "自分の可能性を、自分で広げていく"]
gw = (W - 3.2 - 0.8) / 2
for i, g in enumerate(goals):
    x = 1.6 + (i % 2) * (gw + 0.8)
    y = 4.8 + (i // 2) * 3.4
    box(sl, x, y, gw, 2.8, fill=CHAMP if i % 2 == 0 else WHITE, line=GOLD_L, lw=1)
    box(sl, x, y, 0.3, 2.8, fill=GOLD)
    text(sl, x + 1.0, y, gw - 1.4, 2.8, g, size=22, color=INK, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 15.4, W - 3.2, 1.6, "知識で終わらせず、毎日の暮らしと仕事で使える力に", size=28, bold=True, color=GOLD_D,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 21 本気で変わりたい方へ
sl = page(WHITE)
tx, tw = split_img(sl, "06_path", "R", 11.5, fx=0.5)
title(sl, "2027年、本気で\n自分を変えたい方へ", x=tx, w=tw, size=38, y=0.9)
for i, t in enumerate(["もっと自分を知りたい", "自分の能力を発揮したい", "同じ悩みをくり返す生き方から、変わりたい"]):
    text(sl, tx, 5.2 + i * 2.1, tw, 2.0, "▶ " + t, size=22, color=INK, anchor=MSO_ANCHOR.MIDDLE)
box(sl, tx, 11.8, tw, 2.6, fill=GOLD)
text(sl, tx, 11.8, tw, 2.6, "ご希望の方に、個別に講座の内容をご説明します", size=24, bold=True, color=WHITE,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, tx, 14.8, tw, 1.2, "→ このあとのアンケートから、お申し込みいただけます", size=20, color=GOLD_D, bold=True)
text(sl, tx, 16.2, tw, 1.4, "エネルギーをもっと深く知りたい方には「タマラ」もご案内できます", size=17, color=SUB)

# 22 最後のメッセージ
sl = page(WHITE)
pic_fill(sl, "07_finale", 0, 0, 13.5, H, fx=0.1)
box(sl, 13.38, 0, 0.12, H, fill=GOLD)
msg = [("何を振り切るのか。", 30, INK, False, HEAD), ("何に振り切るのか。", 30, INK, False, HEAD),
       ("どこまで振り切るのか。", 30, INK, False, HEAD), ("", 14, INK, False, BODY),
       ("自分で、自分の可能性を制限しない。", 26, INK, True, BODY), ("まだ自分を諦めきれないあなたへ。", 26, INK, True, BODY),
       ("", 14, INK, False, BODY), ("2027年、", 30, GOLD_D, True, HEAD), ("自分の人生に、", 30, GOLD_D, True, HEAD), ("挑戦の火を灯しましょう。", 30, GOLD_D, True, HEAD)]
text(sl, 15.2, 1.6, W - 16.8, 14.0, msg, anchor=MSO_ANCHOR.MIDDLE, spacing=1.3)
text(sl, 15.2, 16.4, W - 16.8, 1.2, "髙橋由香", size=24, color=INK, font=HEAD, align=PP_ALIGN.RIGHT)

# 23 アンケート
sl = page(CHAMP)
title(sl, "アンケートのお願い", size=40)
text(sl, 1.6, 4.6, 19.0, 6.0, "本日はご参加いただき、ありがとうございました。\n\n今日感じたことや、2027年に向けて学びたいことを教えてください。\nこれからの活動に活かしていきます。",
     size=22, color=INK, spacing=1.3)
box(sl, 1.6, 11.4, 19.0, 2.0, fill=GOLD)
text(sl, 1.6, 11.4, 19.0, 2.0, "回答時間：約3分", size=28, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.6, 14.2, 19.0, 1.4, "URL：（アンケートのURLを入れる）", size=20, color=SUB)
text(sl, 1.6, 15.6, 19.0, 1.4, "Zoomのチャット欄にも貼っています", size=20, color=SUB)
box(sl, 22.4, 4.6, 9.8, 9.8, fill=WHITE, line=GOLD, lw=2)
text(sl, 22.4, 4.6, 9.8, 9.8, "QRコード\n（差し替え）", size=22, color=GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- ノート
import re
src = open(NOTES, encoding="utf-8").read()
parts = re.split(r"^【(\d+)】.*$", src, flags=re.M)
notes = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
for i, s in enumerate(prs.slides, 1):
    if i in notes:
        s.notes_slide.notes_text_frame.text = notes[i]
prs.save(OUT)
print(OUT, len(prs.slides), "notes", len(notes))
