# -*- coding: utf-8 -*-
# 姫野太一様 保健室セッション 第2回（2026-12-20）スライド作成
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
import os

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "姫野太一様_保健室セッション資料_第2回_20261220.pptx")

BLUE = RGBColor(0x74, 0xB2, 0xE0)
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
PALE = RGBColor(0xEA, 0xF4, 0xFB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x55, 0x55, 0x55)
FONT = "Meiryo UI"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BL = prs.slide_layouts[6]


def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = line; sh.line.width = Pt(2)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def text(s, x, y, w, h, lines, size=24, color=NAVY, bold=False, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    if isinstance(lines, str):
        lines = [lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(10)
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = color; r.font.bold = bold
    return tb


def page(title, notes=None):
    s = prs.slides.add_slide(BL)
    box(s, 0, 0, 13.333, 1.2, fill=BLUE)
    text(s, 0.6, 0.22, 12, 0.9, title, size=32, color=WHITE, bold=True)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def question(q, sub=None, notes=None):
    s = prs.slides.add_slide(BL)
    box(s, 0, 0, 13.333, 7.5, fill=PALE)
    box(s, 1.2, 2.2, 10.9, 2.6, fill=WHITE, line=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 1.4, 2.75, 10.5, 1.5, q, size=40, bold=True, align=PP_ALIGN.CENTER)
    if sub:
        text(s, 1.4, 5.2, 10.5, 1.2, sub, size=22, color=GRAY, align=PP_ALIGN.CENTER)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


# 1 表紙
s = prs.slides.add_slide(BL)
box(s, 0, 0, 13.333, 7.5, fill=PALE)
box(s, 0, 2.3, 13.333, 2.6, fill=BLUE)
text(s, 0.8, 2.6, 11.7, 1.2, "姫野 太一 様　保健室セッション（2回目）", size=40, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
text(s, 0.8, 3.7, 11.7, 0.8, "2026年12月20日（日）12:00〜", size=26, color=WHITE, align=PP_ALIGN.CENTER)
text(s, 0.8, 5.6, 11.7, 0.8, "企業のオンライン保健室　髙橋 由香", size=22, color=NAVY, align=PP_ALIGN.CENTER)

# 2 前回お話しいただいたこと
s = page("前回（12/11）お話しいただいたこと",
         "出典：12/11文字起こし。体調0〜15%・せめて60〜70[00:22:21]。")
items = [
    "体調は、理想を100%とすると　ここ2週間は 0〜15% くらい",
    "朝4〜5時に目が覚める・眠りが浅い・疲れやだるさ・吐き気",
    "生徒さんが一番の生きがい（実技は7年連続100%の合格を支えてこられた）",
    "職場のことは、これまで一人で抱えてこられた",
]
y = 1.7
for it in items:
    box(s, 0.8, y, 0.25, 0.6, fill=BLUE)
    text(s, 1.3, y - 0.02, 11.3, 0.9, it, size=24)
    y += 1.2

# 3 先生の言葉
s = page("前回の、先生ご自身の言葉",
         "原文：[00:22:21]「せめて六十七十ぐらいになってたら」／[01:27:16]「ああ、自分は体調が悪いんだなと」／[01:29:42]「誰にも話せなかった部分をたくさん話をさせていただいて」")
quotes = [
    "「せめて60、70ぐらいになってたら」",
    "「ああ、自分は体調が悪いんだなと」",
    "「誰にも話せなかった部分を　たくさん話をさせていただいて」",
]
y = 1.7
for q in quotes:
    box(s, 0.9, y, 11.5, 1.3, fill=PALE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 1.2, y + 0.3, 11, 0.9, q, size=28, bold=True)
    y += 1.65

# 4 目指すところ
s = page("目指すところ")
box(s, 1.5, 2.0, 10.3, 2.2, fill=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 1.7, 2.5, 9.9, 1.4, "体調が 60〜70% になること", size=44, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
text(s, 1.5, 4.8, 10.3, 1.5, "どうなるにしても、まず体を回復させましょう", size=28, align=PP_ALIGN.CENTER)

# 5〜8 1枚1問
question("この10日間、いかがでしたか？", "体のこと・気持ちのこと、どちらからでも")
question("今の体調は、何%くらいですか？", "前回は 0〜15%")
question("眠りと吐き気は、変わりましたか？", "朝4〜5時に目が覚める／吐き気")

# 8 やってみたこと（画像）
s = page("前回お伝えした「やってみること」　試してみてどうでしたか？")
imgs = [("姫野太一_あくび_20261211.png", "① 口を10秒開ける（あくび）"),
        ("姫野太一_お腹のマッサージ_1.png", "② お腹と背中のマッサージ"),
        ("姫野太一_お腹のマッサージ_2.png", "")]
x = 0.6
for fn, cap in imgs:
    p = os.path.join(D, fn)
    if os.path.exists(p):
        pic = s.shapes.add_picture(p, Inches(x), Inches(1.6), height=Inches(4.3))
        if pic.width > Inches(4.0):
            ratio = Inches(4.0) / pic.width
            pic.width = Inches(4.0); pic.height = int(pic.height * ratio)
    if cap:
        text(s, x, 6.1, 4.2, 0.8, cap, size=20)
    x += 4.2
text(s, 0.6, 6.7, 12, 0.6, "③ 眠れるときは眠る", size=20)

question("これから、どうしていきたいですか？", "今すぐ決めなくて大丈夫です")

# 10 体を回復させる2つの道
s = page("体を回復させるための道",
         "病院候補（大分市・要確認）：星生クリニック／大分駅南クリニック／馬場クリニック（神経内科＋心療内科）。住んでいる所を聞いてから。電話で慢性疲労症候群・傷病手当金の書類を確認。")
for i, (h, body) in enumerate([
    ("① セルフケアを続ける", ["あくび・マッサージ・眠れる時に眠る", "「こうなったら病院へ」の目安を決めておく"]),
    ("② 病院で今の状態を診てもらう", ["精神科・神経内科で", "「慢性疲労症候群」を診られる所", "電話で確かめてから行く"]),
]):
    x = 0.7 + i * 6.1
    box(s, x, 1.6, 5.8, 1.0, fill=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.2, 1.75, 5.4, 0.8, h, size=26, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    box(s, x, 2.8, 5.8, 3.6, fill=PALE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.3, 3.1, 5.2, 3.2, body, size=22)

# 11 休みながら支える制度
s = page("休みながら支えてもらえる制度（傷病手当金）",
         "言い方：『もし体も心も本当につらいなら、お医者さんに今の状態を診てもらって、休んだ方がいいと言われたら…』。休むよう勧めた形にしない。協会けんぽか私学共済かは保険証で確認。最初の3日間は出ない・最長1年6か月・条件がそろえば退職後も継続。")
lines = [
    "お医者さんが「仕事を休む必要がある」と判断したら使える制度",
    "休んでいる間、お給料のおよそ3分の2が出ます",
    "社会保険料（健康保険・年金）と住民税は休んでいる間も自分で払います",
    "申請の書類には学校が書く欄があります（休むことは学校に伝わります）",
]
y = 1.6
for it in lines:
    box(s, 0.8, y, 0.25, 0.6, fill=BLUE)
    text(s, 1.3, y - 0.02, 11.3, 1.0, it, size=23)
    y += 1.15
text(s, 0.8, 6.3, 11.8, 0.8, "「そういう道もある」と知っておいてください", size=24, bold=True)

# 12 無料で話を聞いてもらえる所
s = page("つらい時に、無料で話を聞いてもらえる所",
         "番号は使う前に公式サイトで最新を確認（こころの耳は時間帯あり）。")
lines = [
    "こころの耳（働く人のための相談窓口）　0120-565-455",
    "よりそいホットライン（24時間）　0120-279-338",
    "#いのちSOS　0120-061-338",
    "いつでも、保健室（髙橋）にもご連絡ください",
]
y = 1.7
for it in lines:
    box(s, 0.8, y, 11.7, 1.0, fill=PALE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 1.1, y + 0.18, 11.2, 0.8, it, size=24)
    y += 1.25

# 13 プロファイリング
question("先生の強み", "プロファイリングから（資料：姫野太一_プロファイリング.pdf）")

# 14 今日のまとめ
s = page("今日、決めたこと")
for i, h in enumerate(["次にやること", "体調の目安（こうなったら〇〇）", "次に連絡するとき"]):
    y = 1.6 + i * 1.8
    text(s, 0.8, y, 11.5, 0.6, h, size=24, bold=True)
    box(s, 0.8, y + 0.6, 11.7, 1.0, fill=None, line=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)

prs.save(OUT)
print(OUT)
