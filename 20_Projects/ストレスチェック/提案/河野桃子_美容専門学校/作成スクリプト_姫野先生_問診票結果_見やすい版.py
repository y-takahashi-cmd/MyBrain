# 姫野先生 問診票の結果3枚（Canva版PDFの中身を、水色の見やすい形に作り直す・12/20）
# 元：Downloads/姫野太一様_保健室セッション資料_初回_v0.1.pptx.pdf（茶色の文字だけの3枚）
# 数値：20261209_姫野先生_心身バランスチェック評価.md
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

DIR = r"C:\Users\y-takahashi\MyBrain\20_Projects\ストレスチェック\提案\河野桃子_美容専門学校"
OUT = os.path.join(DIR, "姫野太一_問診票の結果_20261209.pptx")

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
BLUE = RGBColor(0x74, 0xB2, 0xE0)
PALE = RGBColor(0xEA, 0xF4, 0xFB)
GOLD = RGBColor(0xE0, 0xB0, 0x40)
AMBER = RGBColor(0xC9, 0x8A, 0x1A)
TEXT = RGBColor(0x33, 0x33, 0x33)
GRAY = RGBColor(0x80, 0x80, 0x80)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Meiryo UI"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)


def tb(s, x, y, w, h, lines, size=14, color=TEXT, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space=4):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    if isinstance(lines, str):
        lines = [lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(space)
        parts = ln if isinstance(ln, list) else [(ln, color, bold)]
        for txt, c, b in parts:
            r = p.add_run(); r.text = txt
            r.font.size = Pt(size); r.font.color.rgb = c; r.font.bold = b; r.font.name = FONT
    return t


def box(s, x, y, w, h, fill=WHITE, line=BLUE, rounded=True):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
                            Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        sh.adjustments[0] = 0.08
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(1.5)
    return sh


def base(title, sub):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = PALE
    tb(s, 0.55, 0.22, 10, 0.4, sub, 15, GRAY)
    tb(s, 0.55, 0.55, 12, 0.8, title, 32, NAVY, bold=True)
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.3), Inches(12.33), Inches(0.05))
    ln.fill.solid(); ln.fill.fore_color.rgb = GOLD; ln.line.fill.background()
    tb(s, 9.3, 7.0, 3.5, 0.35, "@海音〜心体の調律〜", 12, GRAY, align=PP_ALIGN.RIGHT)
    return s


# ---- 1枚目：結果 ----
s = base("問診票の結果", "姫野先生へ｜2026年12月9日の問診票から")
metrics = [("ホルモン（副腎）", "84.4%", "15%以上で要注意", AMBER),
           ("甲状腺", "72.7%", "15%以上で要注意", AMBER),
           ("男性ホルモン", "48.1%", "15%以上で要注意", AMBER),
           ("心理状態", "37.5%", "高いほど良い結果", NAVY)]
for i, (name, val, note, col) in enumerate(metrics):
    x = 0.5 + i * 3.1
    box(s, x, 1.6, 2.9, 1.75)
    tb(s, x, 1.72, 2.9, 0.4, name, 16, NAVY, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x, 2.1, 2.9, 0.8, val, 40, col, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x, 2.9, 2.9, 0.35, note, 12, GRAY, align=PP_ALIGN.CENTER)

cols = [
    ("体のこと", ["副腎の疲れのサインがとても強く、働いていること自体がすごい状態です。",
                 "疲れの積み重ねから、若いうちの更年期のサインも考えた方がよいかもしれません。"]),
    ("栄養のこと", ["マグネシウム・ビタミンB群・ビタミンD・亜鉛・たんぱく質が足りていない可能性があります。",
                   "木綿豆腐や一時的なサプリも、助けになります。",
                   "※プロテインは、今は副腎の負担になることがあるのでおすすめしません。"]),
    ("心のこと", ["黄色信号です。疲れが重なり、幸せホルモンが出にくくなっているのかもしれません。",
                 "周りには気を配れていても、ご自身に目を向けるのが難しい状態のようです。",
                 "リラックスして、自分をいたわる時間を。"]),
]
for i, (h, lines) in enumerate(cols):
    x = 0.5 + i * 4.15
    box(s, x, 3.6, 3.95, 3.25)
    tag = box(s, x + 0.2, 3.75, 1.6, 0.42, fill=NAVY, line=None)
    tb(s, x + 0.2, 3.75, 1.6, 0.42, h, 15, WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.2, 4.3, 3.6, 2.5, ["・" + l for l in lines], 15, TEXT, space=8)

# ---- 2枚目：健康地図 ----
# 主役はレーダー（円グラフのような図）：オレンジ＝理想の線。この内側に入るのが理想。どれだけはみ出しているかを見せる
# 棒グラフ：レーダーにない「心理状態」が入っている（脇役として小さく）
s = base("健康地図", "姫野先生へ｜2026年12月9日の問診票から")
IDEAL = 0.15  # 理想の線（15%以上で要注意）
rcats = ["栄養不足", "代謝", "胃腸", "副腎", "甲状腺", "男性ホルモン", "毒素", "感染症と生体毒素"]
rvals = [0.350, 0.396, 0.188, 0.844, 0.727, 0.481, 0.397, 0.292]
rd = CategoryChartData()
rd.categories = rcats
rd.add_series("姫野先生", rvals)
rd.add_series("理想（オレンジの線の内側）", [IDEAL] * len(rcats))
box(s, 0.5, 1.55, 6.9, 5.35)
tb(s, 0.75, 1.65, 6.4, 0.4, "体のサインの形（オレンジの線の内側が理想）", 15, NAVY, bold=True)
gf = s.shapes.add_chart(XL_CHART_TYPE.RADAR_MARKERS, Inches(0.6), Inches(2.0), Inches(6.7), Inches(4.85), rd)
ch = gf.chart
ch.has_title = False
ch.has_legend = True
from pptx.enum.chart import XL_LEGEND_POSITION
ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
ch.legend.font.size = Pt(12)
ch.font.size = Pt(12); ch.font.name = FONT; ch.font.color.rgb = TEXT
va = ch.value_axis
va.maximum_scale = 1.0; va.minimum_scale = 0; va.major_unit = 0.2
va.tick_labels.number_format = "0%"; va.tick_labels.number_format_is_linked = False
va.tick_labels.font.size = Pt(9); va.tick_labels.font.color.rgb = GRAY
va.major_gridlines.format.line.color.rgb = RGBColor(0xD0, 0xD0, 0xD0)
ORANGE = RGBColor(0xF0, 0x8A, 0x24)
for ser, col, w in [(ch.plots[0].series[0], BLUE, 3.0), (ch.plots[0].series[1], ORANGE, 2.5)]:
    ser.format.line.color.rgb = col; ser.format.line.width = Pt(w)
    ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = col
    ser.marker.format.line.color.rgb = col; ser.marker.size = 6
# レーダーには数字を出さない（形を見る図。数字は右の棒グラフで見る）
ch.plots[0].has_data_labels = False

# 右上：棒グラフ（心理状態入り）
cats = ["栄養", "代謝", "胃腸", "副腎", "甲状腺", "男性", "毒素", "生体毒", "心理"]
vals = rvals + [0.375]
cd = CategoryChartData(); cd.categories = cats; cd.add_series("姫野先生", vals)
box(s, 7.6, 1.55, 5.23, 3.75)
tb(s, 7.8, 1.65, 4.9, 0.4, "数字で見ると（心理状態も入っています）", 14, NAVY, bold=True)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(7.7), Inches(2.0), Inches(5.05), Inches(3.25), cd)
ch = gf.chart
ch.has_legend = False; ch.has_title = False
ch.font.size = Pt(9); ch.font.name = FONT; ch.font.color.rgb = TEXT
va = ch.value_axis
va.maximum_scale = 1.0; va.minimum_scale = 0; va.major_unit = 0.2
va.tick_labels.number_format = "0%"; va.tick_labels.number_format_is_linked = False
va.major_gridlines.format.line.color.rgb = RGBColor(0xDD, 0xDD, 0xDD)
plot = ch.plots[0]; plot.gap_width = 50
plot.has_data_labels = True
dl = plot.data_labels; dl.number_format = "0%"; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.bold = True; dl.font.color.rgb = NAVY
ser = plot.series[0]
for i, v in enumerate(vals):
    pt = ser.points[i]; pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = NAVY if i == len(vals) - 1 else (AMBER if v >= 0.7 else BLUE)

# 右下：見方
box(s, 7.6, 5.45, 5.23, 1.45)
tb(s, 7.8, 5.52, 4.95, 1.4, [
    [("・", TEXT, False), ("オレンジの線の内側", ORANGE, True), ("に入るのが理想。はみ出した分が体のサイン", TEXT, False)],
    [("・", TEXT, False), ("心理状態", NAVY, True), ("だけは、高いほど良い結果です", TEXT, False)],
    "・BMI 26.67（理想体重 54.1〜73.1kg）"], 12, TEXT, space=4)


# ---- 3枚目：栄養素と食材 ----
s = base("おすすめの栄養素と食材", "姫野先生へ｜「足りないものを足す」ことから")
rows = [
    ("◎", "マグネシウム", [("木綿豆腐", True), ("・ナッツ・玄米", False)], "眠り・筋肉のこわばり"),
    ("◎", "ビタミンB群", [("豚肉・卵・", False), ("納豆", True), ("・魚", False)], "疲れ・ストレス"),
    ("◎", "ビタミンC", [("みかん・", False), ("ピーマン", True)], "ストレスの多いとき"),
    ("◎", "たんぱく質", [("卵・鶏肉・魚・", False), ("豆腐・納豆", True)], "筋肉を守る"),
    ("○", "亜鉛", [("牡蠣・牛赤身・卵", False)], "男性のホルモン・髪"),
    ("○", "ビタミンD", [("日光浴15〜30分・鮭・干ししいたけ", False)], "気分"),
    ("○", "トリプトファン", [("大豆", True), ("・卵・バナナ", False)], "眠りのもと"),
]
box(s, 0.5, 1.55, 12.33, 4.85)
hdr_y = 1.68
for x, w, t in [(0.75, 0.5, ""), (1.25, 2.5, "栄養素"), (3.75, 5.6, "食材"), (9.35, 3.3, "こんな時に")]:
    tb(s, x, hdr_y, w, 0.4, t, 14, GRAY, bold=True)
for i, (mark, name, foods, eff) in enumerate(rows):
    y = 2.1 + i * 0.6
    if i % 2 == 0:
        band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(y - 0.04), Inches(12.13), Inches(0.56))
        band.fill.solid(); band.fill.fore_color.rgb = PALE; band.line.fill.background()
    tb(s, 0.75, y, 0.5, 0.5, mark, 18, NAVY, bold=True)
    tb(s, 1.25, y, 2.5, 0.5, name, 17, NAVY, bold=True)
    tb(s, 3.75, y, 5.6, 0.5, [[(f, BLUE if b else TEXT, b) for f, b in foods]], 17)
    tb(s, 9.35, y, 3.3, 0.5, eff, 15, TEXT)
tb(s, 0.55, 6.5, 9, 0.45, [[("◎ 特におすすめ　○ できれば　", GRAY, False), ("青字", BLUE, True), ("＝先生がふだん食べている物", GRAY, False)]], 13)
tb(s, 0.55, 6.88, 9, 0.5, "量を減らすより、「足りないものを足す」ことから始めましょう。", 17, NAVY, bold=True)

prs.save(OUT)
print("saved", OUT)



