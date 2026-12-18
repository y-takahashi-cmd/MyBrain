"""Uワード グローバルオンラインマルシェ 2026-12-26 出展スライド v0.1
- 全ページ右上に ID：81833
- スマホで見る人が多い → 文字は大きく、1枚1メッセージ
- 8月版（金色の光・吹き出し・AI統合分析の図）の「AIっぽさ」をやめ、生成り色の紙＋教科書体の文字に
- 事例は名前なし（Aさん・Bさん）
"""
import sys
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\イベント出展\Uワード_グローバルマルシェ_20261226_スライド_v0.1.pptx"
CARD = sys.argv[1] if len(sys.argv) > 1 else None

PAPER = RGBColor(0xF7, 0xF3, 0xEC)
INK = RGBColor(0x3A, 0x2E, 0x28)
SUB = RGBColor(0x8A, 0x7B, 0x70)
AI = RGBColor(0x2E, 0x4A, 0x6B)       # 藍
ACC = RGBColor(0xC8, 0x5F, 0x3E)      # 朱
CREAM = RGBColor(0xFF, 0xFC, 0xF6)
LINE = RGBColor(0xDD, 0xD3, 0xC6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

HEAD = "UD デジタル 教科書体 N-B"
BODY = "BIZ UDPゴシック"

W, H = 33.867, 19.05
prs = Presentation()
prs.slide_width, prs.slide_height = Cm(W), Cm(H)


def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=1.25):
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
        s.adjustments[0] = 0.12
    return s


def text(sl, x, y, w, h, lines, size=32, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.15):
    """lines: 文字列（\nで改行）または [(文字, size, color, bold, font)] の段落リスト"""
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
        for tag in ("a:ea", "a:latin"):
            el = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag.split(":")[1])
            if el is None:
                el = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag.split(":")[1], {})
                rPr.append(el)
            el.set("typeface", f)
    return tb


def page(dark=False):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    box(sl, 0, 0, W, H, fill=AI if dark else PAPER)
    # 左の細い帯（紙の綴じ目のような）
    box(sl, 0, 0, 0.45, H, fill=ACC)
    # ID（全ページ・右上）
    b = box(sl, W - 8.6, 0.6, 7.9, 2.0, fill=WHITE if dark else AI, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(sl, W - 8.6, 0.6, 7.9, 2.0, "ID：81833", size=34, bold=True, font=BODY,
         color=AI if dark else WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # 店名（下）
    text(sl, 1.4, H - 1.5, 20, 1.0, "海音（かのん）〜心体の調律〜　髙橋由香", size=14,
         color=RGBColor(0xC9, 0xD4, 0xE2) if dark else SUB)
    return sl


def title(sl, t, y=1.0, size=48, color=INK):
    text(sl, 1.6, y, W - 11.5, 3.0, t, size=size, font=HEAD, color=color, anchor=MSO_ANCHOR.MIDDLE)


# 1 表紙 -------------------------------------------------------------
sl = page()
text(sl, 1.6, 3.2, 28, 1.4, "Uワード グローバルオンラインマルシェ　12/26", size=24, color=SUB)
text(sl, 1.6, 4.8, 30, 4.0, "自己性質分析", size=96, font=HEAD, color=INK)
text(sl, 1.6, 9.4, 30, 2.4, "生まれ持った「自分の使い方」を、60分で。", size=40, font=HEAD, color=ACC)
box(sl, 1.6, 12.6, 12, 0.08, fill=LINE)
text(sl, 1.6, 13.2, 30, 3.0, [("タマラヒーラー・看護師", 26, SUB, False, BODY),
                               ("髙橋由香（ゆっち）", 38, INK, True, BODY)])

# 2 問いかけ -----------------------------------------------------------
sl = page()
text(sl, 1.6, 3.6, 30, 2.0, "いきなりですが、", size=36, color=SUB, font=HEAD)
text(sl, 1.6, 6.0, 30, 8.0, "自分の「使い方」\n説明できますか？", size=80, font=HEAD, color=INK, spacing=1.2)

# 3 こんなこと --------------------------------------------------------
sl = page()
title(sl, "こんなこと、ありませんか？")
items = ["頑張っているのに、空回りする", "なぜか、いつも疲れている", "人に合わせすぎて、\n自分がわからない"]
y = 5.0
for t in items:
    box(sl, 1.6, y, 30.6, 3.6 if "\n" in t else 3.0, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    box(sl, 2.4, y + 0.95, 1.1, 1.1, fill=None, line=ACC, shape=MSO_SHAPE.OVAL, lw=3)
    text(sl, 4.4, y, 27, 3.6 if "\n" in t else 3.0, t, size=40, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
    y += (3.6 if "\n" in t else 3.0) + 0.6

# 4 ズレ ---------------------------------------------------------------
sl = page()
text(sl, 1.6, 3.4, 30, 3.0, "それは、努力不足ではありません。", size=48, font=HEAD, color=INK)
box(sl, 1.6, 7.4, 30.6, 7.8, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(sl, 2.8, 7.4, 28.5, 7.8, [("生まれ持った性質と", 44, INK, False, HEAD),
                               ("今の動き方が", 44, INK, False, HEAD),
                               ("少しズレているだけ。", 52, ACC, True, HEAD)], anchor=MSO_ANCHOR.MIDDLE, spacing=1.25)

# 5 わかること ---------------------------------------------------------
sl = page()
title(sl, "生年月日と生まれた場所から\nわかること", size=42)
tiles = [("パワーカラー", "人から、どう見えているか"), ("心のエンジン", "本当は、何で動く人か"),
         ("動き出し方", "考えてから動く？\n体が先に動く？"), ("伝わり方", "気持ちで伝わる？\n理屈で伝わる？")]
for i, (h_, d) in enumerate(tiles):
    x = 1.6 + (i % 2) * 15.6
    y = 5.4 + (i // 2) * 6.2
    box(sl, x, y, 15.0, 5.6, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(sl, x + 0.9, y + 0.5, 13.5, 1.8, h_, size=38, bold=True, color=AI, font=BODY)
    text(sl, x + 0.9, y + 2.4, 13.5, 3.0, d, size=30, color=INK, spacing=1.1)

# 6 わたしの話 ---------------------------------------------------------
sl = page()
title(sl, "わたしも、空回りしていました", size=40)
lines = [("看護師20年。", 36, INK, True, BODY),
         ("頑張りすぎて体をこわし、", 36, INK, False, BODY),
         ("がんで「余命1年」と言われました。", 36, INK, False, BODY),
         ("", 18, INK, False, BODY),
         ("自分の性質を知って、頑張り方を変えた。", 36, ACC, True, BODY),
         ("いま、ここで話しています。", 36, INK, False, BODY)]
text(sl, 1.6, 4.6, 30.6, 12, lines, spacing=1.25)

# 7 事例A --------------------------------------------------------------


def case(label, who, before, found, after):
    sl = page()
    text(sl, 1.6, 1.0, 22, 1.6, label, size=28, color=ACC, bold=True)
    text(sl, 1.6, 2.6, 22, 1.6, who, size=30, color=SUB)
    rows = [("前", before, SUB), ("わかった", found, AI), ("いま", after, ACC)]
    y = 4.8
    for tag, body_, col in rows:
        box(sl, 1.6, y, 30.6, 3.9, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        box(sl, 1.6, y, 5.2, 3.9, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        text(sl, 1.6, y, 5.2, 3.9, tag, size=32, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE)
        text(sl, 7.6, y, 24, 3.9, body_, size=34, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)
        y += 4.3
    return sl


case("事例 Aさん", "女性起業家・とにかく行動が早い人",
     "目標はある。\nでも、誰と組めばいいか曖昧",
     "決めたらすぐ動ける。\nむずかしい話を、やさしく伝え直せる",
     "一緒に組みたい人の姿がはっきり。\n交流会で「探す人」が決まった")

case("事例 Bさん", "健康の仕事をしている個人事業主",
     "道は見えている。\nでも、一歩が出ない",
     "省エネタイプ。動けないのは怠けではなく\n情報がそろうと、一気に動ける人",
     "「何の情報が足りない？」と自分に聞く。\nやりたいことを口に出し始めた")

# 9 60分でやること ----------------------------------------------------
sl = page()
title(sl, "60分で、やること")
steps = [("1", "生年月日と生まれた場所から分析"), ("2", "画面を見ながら、わかりやすく解説"),
         ("3", "今の悩みを、あなたの性質で\nどう動くか一緒に考える")]
y = 5.0
for n, t in steps:
    hh = 3.8 if "\n" in t else 3.0
    box(sl, 1.6, y + (hh - 2.4) / 2, 2.4, 2.4, fill=AI, shape=MSO_SHAPE.OVAL)
    text(sl, 1.6, y + (hh - 2.4) / 2, 2.4, 2.4, n, size=36, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 5.0, y, 27, hh, t, size=40, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)
    y += hh + 0.8

# 10 商品① ------------------------------------------------------------
sl = page()
text(sl, 1.6, 1.2, 22, 1.8, "【グローバル限定】", size=34, color=ACC, bold=True)
text(sl, 1.6, 3.2, 30, 3.0, "自己性質分析（Zoom 60分）", size=56, font=HEAD, color=INK)
box(sl, 1.6, 7.0, 30.6, 6.6, fill=CREAM, line=ACC, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=2.5)
text(sl, 1.6, 7.3, 30.6, 6.0, [("ALL", 40, INK, True, BODY), ("5,500P", 110, ACC, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
box(sl, 9.4, 14.3, 15.0, 2.6, fill=AI, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(sl, 9.4, 14.3, 15.0, 2.6, "限定 12名", size=44, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
     anchor=MSO_ANCHOR.MIDDLE)

# 11 商品② ------------------------------------------------------------
sl = page()
text(sl, 1.6, 1.2, 22, 1.8, "【グローバル限定】", size=34, color=ACC, bold=True)
text(sl, 1.6, 3.2, 31, 3.0, "個性伸ばし方カード（解説なし）", size=50, font=HEAD, color=INK)
if CARD:
    # カードを少し傾けて「実物」の感じに
    pic = sl.shapes.add_picture(CARD, Cm(1.8), Cm(7.0), width=Cm(16.5))
    pic.rotation = -3
    pic.line.color.rgb = LINE
    pic.line.width = Pt(1)
text(sl, 19.6, 6.8, 13.0, 4.0, [("ALL", 34, INK, True, BODY), ("2,000P", 84, ACC, True, BODY)],
     align=PP_ALIGN.CENTER, spacing=0.95)
box(sl, 19.6, 12.2, 12.6, 4.6, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(sl, 20.2, 12.2, 11.4, 4.6, "名刺の裏に使うと\n面白いです！", size=36, font=HEAD, color=AI,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.15)

# 12 カードの使い方（名刺の裏） --------------------------------------
sl = page()
title(sl, "名刺の裏に、このカード")
text(sl, 1.6, 5.2, 30.6, 11, [("初めて会った人に", 44, INK, False, BODY),
                               ("「わたしは、こういう人です」が", 44, INK, False, BODY),
                               ("ひと目で伝わります。", 48, ACC, True, BODY),
                               ("", 20, INK, False, BODY),
                               ("話のきっかけにもなります。", 40, INK, False, BODY)], spacing=1.3)

# 13 買い方 -------------------------------------------------------------
sl = page()
title(sl, "お申込みは、2ステップ")
for i, (n, t) in enumerate([("1", "店舗ページを開く\n海音（かのん）〜心体の調律〜"),
                            ("2", "「メニュー」から【グローバル限定】を\n選んで、カートへ")]):
    y = 5.2 + i * 5.6
    box(sl, 1.6, y, 30.6, 4.8, fill=CREAM, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    box(sl, 2.4, y + 1.2, 2.4, 2.4, fill=ACC, shape=MSO_SHAPE.OVAL)
    text(sl, 2.4, y + 1.2, 2.4, 2.4, n, size=36, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 5.8, y, 26, 4.8, t, size=38, anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)

# 14 さいご -------------------------------------------------------------
sl = page(dark=True)
text(sl, 1.6, 3.6, 30.6, 3.0, "今日ここで会えたのも、ご縁です。", size=50, font=HEAD, color=WHITE)
text(sl, 1.6, 6.6, 30.6, 4.6, "ID：81833", size=120, bold=True, color=WHITE, font=BODY)
text(sl, 1.6, 13.0, 30.6, 3.6, [("自己性質分析は、先着12名さまです。", 36, RGBColor(0xF3, 0xC9, 0xB5), True, BODY),
                                 ("お待ちしています。", 36, WHITE, False, BODY)], spacing=1.25)

prs.save(OUT)
print(OUT, len(prs.slides))

# 発表原稿をノート欄へ ------------------------------------------------------
import re
MD = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\イベント出展\Uワード_グローバルマルシェ_20261226_発表原稿_v0.1.md"
src = open(MD, encoding="utf-8").read().split("## 由香さんに確かめたいこと")[0]
parts = re.split(r"【(\d+)】\n", src)
notes = {int(parts[i]): parts[i + 1].strip().rstrip("-").strip() for i in range(1, len(parts), 2)}
for i, sl in enumerate(prs.slides, 1):
    if i in notes:
        sl.notes_slide.notes_text_frame.text = notes[i]
prs.save(OUT)
print("notes", len(notes))
