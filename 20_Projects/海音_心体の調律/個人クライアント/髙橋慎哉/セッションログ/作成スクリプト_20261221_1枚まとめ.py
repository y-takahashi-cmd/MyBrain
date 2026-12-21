from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image

D = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\個人クライアント\髙橋慎哉\セッションログ" + "\\"
OUT = D + "20261221_慎哉さんへ_1枚まとめ.pptx"
import sys
G = ""
IMG = sys.argv[1:4]

PX = 9525
prs = Presentation()
prs.slide_width = Emu(12192000); prs.slide_height = Emu(6858000)
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor(0xF0, 0xF5, 0xFA)

NAVY = RGBColor(0x1F, 0x3A, 0x5F); BLUE = RGBColor(0x2E, 0x6D, 0xA4); GRAY = RGBColor(0x4B, 0x55, 0x63)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); GREEN = RGBColor(0x4F, 0xB8, 0x9E)
YEL = RGBColor(0xFF, 0xF4, 0xD6); LBLUE = RGBColor(0xDD, 0xEA, 0xF6)
F = "Yu Gothic UI"

def box(x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.05):
    sh = s.shapes.add_shape(shape, Emu(x*PX), Emu(y*PX), Emu(w*PX), Emu(h*PX))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill; sh.line.fill.background(); sh.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = adj
    return sh

def text(x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Emu(x*PX), Emu(y*PX), Emu(w*PX), Emu(h*PX))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, (t, size, bold, color) in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(3)
        r = p.add_run(); r.text = t
        r.font.name = F; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    return tb

def pic(path, x, y, w, h):
    im = Image.open(path); iw, ih = im.size
    target = w / h
    if iw / ih > target:
        cw = ih * target; l = (iw - cw) / 2 / iw; cr = l; ct = cb = 0
    else:
        ch = iw / target; ct = (ih - ch) / 2 / ih; cb = ct; l = cr = 0
    p = s.shapes.add_picture(path, Emu(x*PX), Emu(y*PX), Emu(w*PX), Emu(h*PX))
    p.crop_left, p.crop_right, p.crop_top, p.crop_bottom = l, cr, ct, cb



text(48, 25, 900, 39, [("髙橋 慎哉さんへ　｜　2026年12月21日 セッションから", 19, True, BLUE)])
text(48, 67, 1190, 73, [("「家は、壊したくない」── 自分の気持ちが、ひとつ見えた日", 30, True, NAVY)])

# 列1
box(48, 155, 379, 460, WHITE)
text(72, 171, 331, 39, [("1　ファーストを受けて", 19, True, NAVY)])
pic(IMG[0], 72, 218, 331, 120)
text(72, 350, 331, 150, [
    ("●　体のこわばりが、多少ほぐれた", 12.5, False, GRAY),
    ("●　写真で見ると", 12.5, False, GRAY),
    ("　　左肩の下がりが整った", 12.5, False, GRAY),
    ("　　顔のむくみが違う・自然な目に", 12.5, False, GRAY),
    ("●　瞑想会では、たくさん書けた", 12.5, False, GRAY),
])
box(72, 510, 331, 90, YEL)
text(85, 518, 305, 78, [
    ("今夜は中野さんの「整え」", 12.5, True, NAVY),
    ("ご家族と話すときに、変化を", 11.5, False, GRAY),
    ("感じるかもしれません", 11.5, False, GRAY),
])

# 列2
box(446, 155, 393, 460, WHITE)
text(470, 171, 345, 39, [("2　実家のこと ── 見えた答え", 19, True, NAVY)])
pic(IMG[1], 470, 218, 345, 110)
text(470, 338, 345, 120, [
    ("●　田んぼ・りんご畑は", 12.5, False, GRAY),
    ("　　「手放すのは全然オッケー」", 13, True, BLUE),
    ("●　家は「壊したくない」", 13, True, BLUE),
    ("　　ご両親とだったら、一緒に住めるかも", 12.5, False, GRAY),
])
box(470, 468, 345, 132, LBLUE)
text(485, 476, 316, 120, [
    ("次の問い", 13.5, True, NAVY),
    ("家を全部壊さないで、どうできる？", 12, False, NAVY),
    ("そのためにも、まずは", 11.5, False, NAVY),
    ("お父さま・お母さまが「どうしたいか」", 11.5, False, NAVY),
])

# 列3
box(859, 155, 372, 460, WHITE)
text(883, 171, 324, 39, [("3　年末の帰省で", 19, True, NAVY)])
pic(IMG[2], 883, 218, 324, 100)
items = [
    ("即決しない", "その場で決めて後悔しない"),
    ("ちょっとずつ、軽く話す", "まずはご両親の反応を見る"),
    ("ご両親に「どうしたい？」を聞く", "コーチングの力を、ご家族にも"),
    ("田んぼ・畑は「俺は無理だよ」", "売るなら売る、貸すなら貸す"),
    ("草むしりは弟さんたちにも", "「その代わり、俺はこれをやる」"),
]
y = 331
for i, (h, sub) in enumerate(items, 1):
    c = box(883, y+2, 34, 34, GREEN, MSO_SHAPE.OVAL)
    text(883, y+2, 34, 34, [(str(i), 16, True, WHITE)], PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(927, y, 285, 54, [(h, 13, True, NAVY), (sub, 11, False, GRAY)])
    y += 56

# フッター
box(48, 629, 1183, 73, WHITE)
text(73, 634, 934, 65, [
    ("今日はひとつ答えが出ました。ご家族と話すまでは、もう考えなくて大丈夫です", 16, True, NAVY),
    ("次回は 1月3日（日）13:00。良いお年をお迎えください。", 12.5, False, GRAY),
])
text(1018, 629, 196, 73, [("髙橋 由香", 22, True, BLUE)], PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)

prs.save(OUT)
print("saved", OUT)
