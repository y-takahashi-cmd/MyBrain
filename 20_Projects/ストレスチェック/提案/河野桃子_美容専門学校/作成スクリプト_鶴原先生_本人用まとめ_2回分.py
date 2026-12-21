# 鶴原先生 本人用まとめ1枚（12/21 第2回）。姫野先生12/20版と同じ型（水色・3枚のカード・イラスト・下に本人の言葉）
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

DIR = r"C:\Users\y-takahashi\MyBrain\20_Projects\ストレスチェック\提案\河野桃子_美容専門学校"
SRC = os.path.join(DIR, "鶴原明佳音_本人用まとめ素材_2回分")
OUT = os.path.join(DIR, "鶴原明佳音様_本人用まとめ_2回分_20261221.pptx")

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
BLUE = RGBColor(0x74, 0xB2, 0xE0)
BG = RGBColor(0xEA, 0xF4, 0xFB)
GOLD = RGBColor(0xE0, 0xB0, 0x40)
TEXT = RGBColor(0x33, 0x33, 0x33)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Meiryo UI"

CARDS = [
    ("鶴原先生の強み", [
        "出会ってすぐ「あれ？」と気づく観察力",
        "1日1つ・メモ・「起きるよ」…工夫と振り返りを重ねてきた",
        "気持ちでも理屈でも受け取れる「通訳」ができる人",
        "障害児保育の学びが、今の関わりに生きている",
    ]),
    ("ご家族との関わり方", [
        "ご主人：「何の情報があったら動ける？」と聞く",
        "KANATOくん：やって見せて、少し待つ",
        "RINKAちゃん：「だめ」より「こっちならいいよ」",
        "RINKAちゃん：上手に失敗させてあげる",
    ]),
    ("これからのこと", [
        "学生さんが相談に来たら、本当の気持ちを聞く",
        "周りに「理由と気持ち、両方そえてもらえると動けます」",
        "疲れたら口を10秒あける・朝のおなかのマッサージ",
        "レトルトを少し減らす・疲れたら自分と対話する",
    ]),
]

IMG_W, IMG_H = 3.75, 1.85


def crop(n):
    raw = os.path.join(SRC, f"raw{n}.png")
    dst = os.path.join(SRC, f"img{n}.png")
    im = Image.open(raw)
    w, h = im.size
    r = IMG_W / IMG_H
    if w / h > r:
        nw = int(h * r); left = (w - nw) // 2
        im = im.crop((left, 0, left + nw, h))
    else:
        nh = int(w / r); top = (h - nh) // 2
        im = im.crop((0, top, w, top + nh))
    im.save(dst)
    return dst


def text(slide, x, y, w, h, s, size, color, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.02)
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = s
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
s = prs.slides.add_slide(prs.slide_layouts[6])
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = BG

text(s, 0.55, 0.2, 8, 0.4, "鶴原先生へ｜11月18日・12月21日 2回のセッションから", 16, TEXT)
text(s, 0.55, 0.55, 12, 0.8, "自分で自分を褒めてあげる", 34, NAVY, bold=True)
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.32), Inches(12.33), Inches(0.05))
ln.fill.solid(); ln.fill.fore_color.rgb = GOLD; ln.line.fill.background()

for i, (title, items) in enumerate(CARDS):
    x = 0.5 + i * 4.19
    card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.6), Inches(3.95), Inches(4.6))
    card.adjustments[0] = 0.05
    card.fill.solid(); card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = BLUE; card.line.width = Pt(1.5)
    s.shapes.add_picture(crop(i + 1), Inches(x + 0.1), Inches(1.72), Inches(IMG_W), Inches(IMG_H))
    badge = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x + 0.15), Inches(3.72), Inches(0.42), Inches(0.42))
    badge.fill.solid(); badge.fill.fore_color.rgb = NAVY; badge.line.fill.background()
    tf = badge.text_frame; tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = str(i + 1); r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = FONT
    text(s, x + 0.68, 3.68, 3.2, 0.5, title, 19, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    tb = s.shapes.add_textbox(Inches(x + 0.18), Inches(4.25), Inches(3.65), Inches(1.9))
    tf = tb.text_frame; tf.word_wrap = True
    for k, it in enumerate(items):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run(); r.text = "・" + it
        r.font.size = Pt(13); r.font.color.rgb = TEXT; r.font.name = FONT

band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(6.45), prs.slide_width, Inches(1.05))
band.fill.solid(); band.fill.fore_color.rgb = NAVY; band.line.fill.background()
text(s, 0.55, 6.55, 9, 0.5, "「自分で自分を褒めてあげることができた」", 20, WHITE, bold=True)
text(s, 0.55, 7.0, 9, 0.35, "― 12/21 鶴原先生の言葉より（11/18「できるならやりたいなって」から）", 12, WHITE)
text(s, 9.3, 6.6, 3.5, 0.35, "企業のオンライン保健室", 12, WHITE, align=PP_ALIGN.RIGHT)
text(s, 9.3, 6.9, 3.5, 0.5, "髙橋 由香", 20, WHITE, bold=True, align=PP_ALIGN.RIGHT)

prs.save(OUT)
print("saved", OUT)


