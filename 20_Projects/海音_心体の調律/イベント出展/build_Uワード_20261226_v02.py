"""Uワード グローバルオンラインマルシェ 2026-12-26 出展スライド v0.2
v0.1（文字だけ）→「絵がなくてわかりにくい」「AIっぽくなく、ワクワクするパワポに」（12/18 由香さん）
- 全ページ右上に ID：81833（黄色の札）
- スマホ向け：文字は大きく、1枚1メッセージ
- 絵：Codexで作った手描き風の絵本イラスト（金色・光・キラキラなし）
- カードは利き脳なしのマルシェ版
- 発表は10分（16枚）
"""
import os
import re
from PIL import Image
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BASE = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\イベント出展"
IMG = os.path.join(BASE, "20261226_Uワード画像")
OUT = os.path.join(BASE, "Uワード_グローバルマルシェ_20261226_スライド_v0.2.pptx")
MD = os.path.join(BASE, "Uワード_グローバルマルシェ_20261226_発表原稿_v0.2.md")
CARD_F = os.path.join(BASE, "見本カード_髙橋由香_マルシェ版_表.png")
CARD_B = os.path.join(BASE, "見本カード_髙橋由香_マルシェ版_裏.png")

CREAM = RGBColor(0xFF, 0xF8, 0xEC)
NAVY = RGBColor(0x24, 0x39, 0x5C)
CORAL = RGBColor(0xF0, 0x6E, 0x50)
YELLOW = RGBColor(0xF6, 0xC3, 0x43)
TEAL = RGBColor(0x2F, 0xA0, 0x93)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUB = RGBColor(0x6B, 0x60, 0x58)

HEAD = "UD デジタル 教科書体 N-B"
BODY = "BIZ UDPゴシック"

W, H = 33.867, 19.05
prs = Presentation()
prs.slide_width, prs.slide_height = Cm(W), Cm(H)


def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=1.5, rot=0, adj=0.15):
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
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = adj
    s.rotation = rot
    return s


def text(sl, x, y, w, h, lines, size=32, color=NAVY, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.15, rot=0):
    tb = sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tb.rotation = rot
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
        for tag in ("ea", "latin"):
            el = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag)
            if el is None:
                el = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag, {})
                rPr.append(el)
            el.set("typeface", f)
    return tb


def pic_fill(sl, name, x, y, w, h, focus=0.5):
    """枠いっぱいに絵を敷く（はみ出しは切る）。focus=横方向の中心"""
    path = os.path.join(IMG, name + ".png")
    if not os.path.exists(path):
        box(sl, x, y, w, h, fill=RGBColor(0xE8, 0xE0, 0xD0))
        text(sl, x, y, w, h, f"（絵：{name}）", size=20, color=SUB, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        return None
    iw, ih = Image.open(path).size
    p = sl.shapes.add_picture(path, Cm(x), Cm(y), Cm(w), Cm(h))
    box_r, img_r = w / h, iw / ih
    if img_r > box_r:      # 横長すぎ → 左右を切る
        keep = box_r / img_r
        left = (1 - keep) * focus
        p.crop_left, p.crop_right = left, 1 - keep - left
    else:                  # 縦長 → 上下を切る
        keep = img_r / box_r
        p.crop_top, p.crop_bottom = (1 - keep) * 0.4, (1 - keep) * 0.6
    return p


def id_badge(sl):
    # 黄色の札（少し傾けてシール風）
    box(sl, W - 8.9, 0.55, 8.3, 2.3, fill=YELLOW, line=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=2.5, rot=2)
    text(sl, W - 8.9, 0.55, 8.3, 2.3, "ID：81833", size=40, bold=True, color=NAVY,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, rot=2)


def footer(sl, color=SUB, x=1.2):
    text(sl, x, H - 1.3, 22, 0.9, "海音（かのん）〜心体の調律〜　髙橋由香", size=14, color=color)


def page(bg=CREAM):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    box(sl, 0, 0, W, H, fill=bg)
    return sl


def finish(sl, fcolor=SUB, fx=1.2):
    footer(sl, fcolor, fx)
    id_badge(sl)


def split(img, title_lines, body=None, img_left=False, focus=0.5, tsize=54, bsize=34, accent=CORAL):
    """半分絵・半分文字。スマホで見ても文字が潰れないように文字側は大きく"""
    sl = page()
    iw = 16.0
    ix = 0 if img_left else W - iw
    pic_fill(sl, img, ix, 0, iw, H, focus)
    tx = iw + 1.4 if img_left else 1.4
    tw = W - iw - 2.8
    # 文字側の色帯
    box(sl, (iw if img_left else 0), 0, 0.5, H, fill=accent) if not img_left else box(sl, iw, 0, 0.5, H, fill=accent)
    text(sl, tx, 3.6, tw, 8.5, title_lines, size=tsize, font=HEAD, color=NAVY, spacing=1.2, anchor=MSO_ANCHOR.TOP)
    if body:
        text(sl, tx, 11.4, tw, 6.0, body, size=bsize, color=SUB, spacing=1.2)
    finish(sl, fx=tx)
    return sl


# 1 表紙 -------------------------------------------------------------
sl = page()
pic_fill(sl, "01_cover", 0, 0, W, H)
box(sl, 13.6, 4.0, 19.4, 12.2, fill=CREAM, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.08)
text(sl, 14.6, 4.7, 18, 1.6, "Uワード グローバルマルシェ 12/26", size=22, color=TEAL, bold=True)
text(sl, 14.6, 6.6, 18, 3.6, "自己性質分析", size=80, font=HEAD, color=NAVY)
text(sl, 14.6, 10.3, 18, 2.6, "生まれ持った\n「自分の使い方」を知ろう", size=32, font=HEAD, color=CORAL, spacing=1.1)
text(sl, 14.6, 13.5, 18, 2.0, [("タマラヒーラー・看護師　", 22, SUB, False, BODY),
                               ("髙橋由香（ゆっち）", 30, NAVY, True, BODY)], spacing=1.0)
id_badge(sl)

# 2 質問 ---------------------------------------------------------------
split("02_question", [("いきなりですが", 32, CORAL, True, BODY),
                      ("自分の「使い方」", 44, NAVY, False, HEAD),
                      ("説明できますか？", 44, NAVY, False, HEAD)],
      body="家電には説明書がある。\nでも、自分にはない。", img_left=True)

# 3 あるある -------------------------------------------------------------
split("03_struggle", [("こんなこと", 54, NAVY, False, HEAD), ("ありませんか？", 54, NAVY, False, HEAD)],
      focus=0.62, body=[("・頑張っても空回り", 36, NAVY, True, BODY), ("・いつも疲れている", 36, NAVY, True, BODY),
            ("・人に合わせすぎる", 36, NAVY, True, BODY)], img_left=False)

# 4 ズレ ---------------------------------------------------------------
split("04_gap", [("努力不足じゃない。", 42, NAVY, False, HEAD), ("ちょっと", 42, NAVY, False, HEAD),
                 ("ズレているだけ。", 48, CORAL, False, HEAD)],
      body="頑張り方を変えるだけで\nずいぶん楽になります。", img_left=True, accent=TEAL, focus=0.12)

# 5 わたしの話（左＝疲れていた頃／右＝いまの姿 が両方見えるよう、絵は切らずに全面） ----
sl = page()
pic_fill(sl, "05_story", 0, 0, W, H)
box(sl, 0.9, 0.7, 23.2, 5.6, fill=CREAM, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12)
text(sl, 1.7, 0.9, 22, 2.6, "わたしも、空回りしていました", size=44, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.7, 3.5, 22, 2.6, [("看護師20年 → 余命1年 → ", 28, SUB, True, BODY)], anchor=MSO_ANCHOR.MIDDLE)
text(sl, 13.6, 3.5, 10.4, 2.6, "頑張り方を変えた", size=32, bold=True, color=CORAL, anchor=MSO_ANCHOR.MIDDLE)
finish(sl, WHITE)

# 6 わかる4つ -----------------------------------------------------------
sl = page()
text(sl, 1.4, 1.0, 22, 3.0, "生年月日と生まれた場所で\nわかる、4つのこと", size=40, font=HEAD, color=NAVY,
     anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)
tiles = [("パワーカラー", "人から\nどう見える？", YELLOW, NAVY), ("心のエンジン", "本当は\n何で動く？", CORAL, WHITE),
         ("動き出し方", "考えて？\n体が先？", TEAL, WHITE), ("伝わり方", "気持ちで？\n理屈で？", NAVY, WHITE)]
for i, (h_, d, col, fc) in enumerate(tiles):
    x = 1.4 + i * 7.85
    box(sl, x, 5.0, 7.35, 11.8, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.1, rot=(-2 if i % 2 else 2))
    text(sl, x + 0.4, 6.2, 6.55, 2.4, h_, size=30, bold=True, color=fc, align=PP_ALIGN.CENTER,
         rot=(-2 if i % 2 else 2))
    box(sl, x + 1.2, 9.0, 4.95, 0.12, fill=fc, rot=(-2 if i % 2 else 2))
    text(sl, x + 0.4, 10.0, 6.55, 5.5, d, size=32, color=fc, align=PP_ALIGN.CENTER, spacing=1.2,
         rot=(-2 if i % 2 else 2))
finish(sl)

# 7 わたしのカード -------------------------------------------------------
sl = page(RGBColor(0xFD, 0xEF, 0xC9))
text(sl, 1.4, 1.0, 22, 2.6, "たとえば、わたしはこう！", size=48, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
p = sl.shapes.add_picture(CARD_F, Cm(2.0), Cm(4.4), width=Cm(21.0))
p.rotation = -3
p.line.color.rgb = NAVY
p.line.width = Pt(1.5)
box(sl, 24.0, 6.0, 8.8, 9.6, fill=WHITE, line=CORAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=3, rot=3)
text(sl, 24.4, 6.0, 8.0, 9.6, [("黄色", 40, NAVY, True, BODY), ("＝目立つ", 30, SUB, False, BODY),
                               ("炎", 40, CORAL, True, BODY), ("＝情熱", 30, SUB, False, BODY),
                               ("思考型", 40, TEAL, True, BODY), ("＝決めたら走る", 26, SUB, False, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05, rot=3)
finish(sl)


# 8・9 事例 --------------------------------------------------------------
def case(img, label, who, before, after, img_left, accent, focus=0.5):
    sl = page()
    iw = 14.5
    ix = 0 if img_left else W - iw
    pic_fill(sl, img, ix, 0, iw, H, focus)
    tx = iw + 1.2 if img_left else 1.2
    tw = W - iw - 2.4
    box(sl, tx, 3.4, 7.0, 1.8, fill=accent, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.3)
    text(sl, tx, 3.4, 7.0, 1.8, label, size=30, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)
    text(sl, tx + 7.4, 3.4, tw - 7.4, 1.8, who, size=24, color=SUB, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, tx, 5.9, tw, 1.4, "前", size=26, bold=True, color=SUB)
    text(sl, tx, 7.2, tw, 3.2, before, size=36, color=NAVY, spacing=1.1)
    text(sl, tx, 10.3, tw, 1.4, "▼", size=28, color=accent, align=PP_ALIGN.CENTER)
    text(sl, tx, 11.6, tw, 1.4, "いま", size=26, bold=True, color=accent)
    text(sl, tx, 12.9, tw, 4.0, after, size=36, bold=True, color=NAVY, spacing=1.1)
    finish(sl, fx=tx)


case("06_caseA", "Aさん", "女性起業家", "誰と組めばいいか\nぼんやり", "組みたい人の姿が\nはっきりした！", False, CORAL)
case("07_caseB", "Bさん", "健康の仕事", "道は見えるのに\n一歩が出ない", "情報がそろえば動ける\nと分かった！", True, TEAL, 0.72)

# 10 60分 ----------------------------------------------------------------
sl = page()
pic_fill(sl, "08_zoom", W - 14.5, 0, 14.5, H, 0.42)
text(sl, 1.4, 2.0, 18, 2.8, "Zoomで60分", size=54, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
for i, (n, t, col) in enumerate([("1", "あなたを分析", YELLOW), ("2", "画面を見ながら解説", CORAL),
                                  ("3", "悩みを一緒に考える", TEAL)]):
    y = 6.0 + i * 3.8
    box(sl, 1.4, y, 2.8, 2.8, fill=col, shape=MSO_SHAPE.OVAL)
    text(sl, 1.4, y, 2.8, 2.8, n, size=40, bold=True, color=NAVY if col == YELLOW else WHITE,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 4.8, y, 14.0, 2.8, t, size=38, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
finish(sl)

# 11 商品① ------------------------------------------------------------
sl = page(NAVY)
text(sl, 1.4, 1.2, 22, 1.8, "グローバルマルシェ限定", size=32, color=YELLOW, bold=True)
text(sl, 1.4, 3.2, 30, 3.0, "自己性質分析（Zoom 60分）", size=54, font=HEAD, color=WHITE)
box(sl, 1.4, 7.0, 20.5, 9.6, fill=CREAM, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.1)
text(sl, 1.4, 7.4, 20.5, 9.0, [("ALL", 44, NAVY, True, BODY), ("5,500P", 120, CORAL, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
# 限定12名（傾けたシール）
box(sl, 23.0, 7.6, 9.6, 8.4, fill=YELLOW, shape=MSO_SHAPE.OVAL, rot=-8)
text(sl, 23.0, 7.6, 9.6, 8.4, [("限定", 40, NAVY, True, BODY), ("12名", 72, NAVY, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95, rot=-8)
finish(sl, RGBColor(0xC9, 0xD4, 0xE2))

# 12 商品② ------------------------------------------------------------
sl = page(RGBColor(0xFD, 0xEF, 0xC9))
text(sl, 1.4, 1.2, 22, 1.8, "グローバルマルシェ限定", size=32, color=CORAL, bold=True)
text(sl, 1.4, 3.2, 31, 3.0, "個性伸ばし方カード（解説なし）", size=48, font=HEAD, color=NAVY)
p = sl.shapes.add_picture(CARD_F, Cm(1.6), Cm(7.2), width=Cm(17.5))
p.rotation = -4
p.line.color.rgb = NAVY
p.line.width = Pt(1.5)
box(sl, 20.0, 6.8, 13.0, 7.0, fill=CORAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.15, rot=3)
text(sl, 20.0, 6.8, 13.0, 7.0, [("ALL", 34, WHITE, True, BODY), ("2,000P", 68, WHITE, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95, rot=3)
text(sl, 20.4, 14.0, 12.2, 3.2, "あなたの分を\n1枚お作りします", size=32, bold=True, color=NAVY,
     align=PP_ALIGN.CENTER, spacing=1.1)
finish(sl)

# 13 名刺の裏 -----------------------------------------------------------
sl = page()
text(sl, 1.4, 1.0, 22, 2.8, "名刺の裏に使うと面白い！", size=50, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
# 名刺（表）→ 裏返すとカード
box(sl, 2.0, 6.0, 12.0, 7.3, fill=WHITE, line=SUB, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.04, rot=-5, lw=1.5)
text(sl, 2.0, 6.0, 12.0, 7.3, [("名刺", 26, SUB, False, BODY), ("髙橋由香", 44, NAVY, True, HEAD)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, rot=-5)
text(sl, 14.2, 7.8, 4.0, 3.0, "➜", size=80, color=CORAL, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 13.4, 6.2, 5.4, 1.5, "うらがえすと", size=22, color=CORAL, bold=True, align=PP_ALIGN.CENTER)
p = sl.shapes.add_picture(CARD_F, Cm(18.6), Cm(5.4), width=Cm(14.2))
p.rotation = 4
p.line.color.rgb = NAVY
p.line.width = Pt(1.5)
box(sl, 4.0, 14.6, 26.0, 2.6, fill=YELLOW, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.4)
text(sl, 4.0, 14.6, 26.0, 2.6, "「えっ、これ何？」から話がはずむ", size=36, bold=True, color=NAVY,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
finish(sl)

# 14 こんな方に -------------------------------------------------------
sl = page()
text(sl, 1.4, 1.0, 22, 2.8, "こんな方に、おすすめ", size=50, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
for i, (t, col) in enumerate([("頑張っているのに、空回りしている", CORAL), ("自分の強みを、ひと言で言えない", TEAL),
                              ("人とのつながりを、もっと楽しみたい", YELLOW)]):
    y = 5.0 + i * 4.2
    box(sl, 1.4, y, 31.0, 3.5, fill=WHITE, line=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=4, adj=0.3)
    box(sl, 2.2, y + 0.65, 2.2, 2.2, fill=col, shape=MSO_SHAPE.OVAL)
    text(sl, 2.2, y + 0.65, 2.2, 2.2, "✓", size=36, bold=True, color=WHITE if col != YELLOW else NAVY,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 5.2, y, 26.5, 3.5, t, size=38, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
finish(sl)

# 15 2ステップ -------------------------------------------------------
sl = page()
text(sl, 1.4, 1.0, 22, 2.8, "お申込みは、2ステップ", size=50, font=HEAD, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
for i, (n, t1, t2, col) in enumerate([("1", "店舗ページを開く", "海音（かのん）〜心体の調律〜", CORAL),
                                      ("2", "「メニュー」から", "【グローバル限定】を選んで\nカートへ", TEAL)]):
    x = 1.4 + i * 15.9
    box(sl, x, 5.2, 15.0, 11.4, fill=WHITE, line=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=4, adj=0.08)
    box(sl, x + 5.7, 6.0, 3.6, 3.6, fill=col, shape=MSO_SHAPE.OVAL)
    text(sl, x + 5.7, 6.0, 3.6, 3.6, n, size=54, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)
    text(sl, x + 0.6, 10.2, 13.8, 6.0, [(t1, 36, NAVY, True, BODY), (t2, 28, SUB, False, BODY)],
         align=PP_ALIGN.CENTER, spacing=1.3)
finish(sl)

# 16 さいご -------------------------------------------------------------
sl = page()
pic_fill(sl, "09_finale", 0, 0, W, H)
box(sl, 3.0, 3.6, W - 6.0, 12.6, fill=CREAM, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.1)
text(sl, 3.0, 4.2, W - 6.0, 2.4, "今日ここで会えたのも、ご縁です", size=40, font=HEAD, color=NAVY, align=PP_ALIGN.CENTER)
text(sl, 3.0, 6.6, W - 6.0, 5.0, "ID：81833", size=110, bold=True, color=CORAL, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)
text(sl, 3.0, 12.2, W - 6.0, 3.6, [("自己性質分析は 先着12名さま", 36, NAVY, True, BODY),
                                    ("お待ちしています！", 32, SUB, False, BODY)], align=PP_ALIGN.CENTER, spacing=1.2)
id_badge(sl)

# 発表原稿をノート欄へ ------------------------------------------------------
src = open(MD, encoding="utf-8").read().split("## 由香さんに確かめたいこと")[0]
parts = re.split(r"【(\d+)】\n", src)
notes = {int(parts[i]): parts[i + 1].strip().rstrip("-").strip() for i in range(1, len(parts), 2)}
for i, s in enumerate(prs.slides, 1):
    if i in notes:
        s.notes_slide.notes_text_frame.text = notes[i]
prs.save(OUT)
print(OUT, len(prs.slides), "notes", len(notes))
