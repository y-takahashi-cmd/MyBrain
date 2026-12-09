r"""鶴原家 親子の関係図（2026-12-09・由香さんの依頼）。
元データ：鶴原明佳音_プロファイリング.pdf（11/18）／KANATO・RINKAさんプロファイリング.pdf（12/9）。
お父さまはプロファイリング未着のため枠だけ。関わり方は仮説。
"""
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from nafuda_core import _box, _text, act_pos, COLORS, NAVY, GRAY, WHITE, LIGHT

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\ストレスチェック\提案\河野桃子_美容専門学校\鶴原家_親子の関係図_v0.1.pptx"
SKY = RGBColor(0x74, 0xB2, 0xE0)
PALE = RGBColor(0xEA, 0xF4, 0xFB)

prs = Presentation()
prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
s = prs.slides.add_slide(prs.slide_layouts[6])

_box(s, 0, 0, 33.867, 1.9, fill=SKY)
_text(s, 0.8, 0.25, 26, 0.9, "鶴原家　親子の個性マップ", size=24, bold=True, color=WHITE)
_text(s, 0.8, 1.15, 30, 0.6, "これは評価ではありません。「どう関わると伸びるかな？」のヒント（仮説）です。小さいうちは〈心のエンジン＝深層心理〉が一番よく表に出ます",
      size=11, color=WHITE)


def line(x1, y1, x2, y2, color=SKY):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(x1), Cm(y1), Cm(x2), Cm(y2))
    c.line.color.rgb = color
    c.line.width = Pt(3)

def person(x, y, w, name, sub, pc, engine, nine, lines):
    band, ink, dark = COLORS[pc]
    _box(s, x, y, w, 5.6, fill=WHITE, line=band, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=2.25)
    _box(s, x, y, w, 1.5, fill=band, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(s, x + 0.4, y + 0.1, w - 3.4, 0.8, name, size=15, bold=True, color=ink)
    _text(s, x + 0.4, y + 0.9, w - 3.4, 0.5, sub, size=10, color=ink)
    _box(s, x + w - 2.9, y + 0.2, 2.5, 1.1, fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(s, x + w - 2.9, y + 0.2, 2.5, 0.35, "心のエンジン", size=8, color=GRAY, align=PP_ALIGN.CENTER)
    _text(s, x + w - 2.9, y + 0.5, 2.5, 0.75, engine, size=20, bold=True, color=dark, align=PP_ALIGN.CENTER)
    _text(s, x + 0.4, y + 1.7, w - 0.8, 3.8, "\n".join(lines), size=11, color=NAVY)


line(14.0, 7.9, 6.0, 10.0)
line(19.8, 7.9, 27.8, 10.0)
line(11.2, 13.0, 22.6, 13.0, color=COLORS["藍"][0])

# お母さま（上・中央）
person(11.9, 2.3, 10.0, "お母さま（明佳音先生）", "パワーカラー 黒・ナインパーソナル 創", "黒", "樹", "創", [
    "● 心のエンジン 樹：やさしい・静かに癒やす",
    "● 動き出し：思考＋直感型（動きながら考える）",
    "● 伝わり方 62：気持ちも理屈も使える",
    "● テンポ 6.3：未来型・少しゆっくり",
    "★ 速さが2人の真ん中＝通訳役になれる",
])

# お父さま（未着）
_box(s, 24.6, 2.6, 8.5, 2.6, fill=None, line=GRAY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.5).line.dash_style = MSO_LINE_DASH_STYLE.DASH
_text(s, 24.6, 2.8, 8.5, 2.2, "お父さま\n（プロファイリングが届いたら追加）", size=11, color=GRAY, align=PP_ALIGN.CENTER)

# お子さん
person(0.8, 10.0, 10.4, "KANATO くん（長男・3歳）", "パワーカラー 藍・ナインパーソナル 空", "藍", "陽", "空", [
    "● 心のエンジン 陽：まじめ・ふざけるのが苦手",
    "● 動き出し：思考型（わかってから動く）",
    "● 伝わり方 42：気持ちで受け取る寄り",
    "● テンポ 5.0：現在型・早くも遅くもできる",
])
person(22.6, 10.0, 10.4, "RINKA ちゃん（長女・1歳）", "パワーカラー 藍・ナインパーソナル 智", "藍", "宙", "智", [
    "● 心のエンジン 宙：決めたらぶれない",
    "● 動き出し：体験＋衝動型（まず体が動く）",
    "● 伝わり方 78：理屈で受け取る寄り",
    "● テンポ 7.6：直感型・ワンテンポ早い",
])



def hint(x, y, w, h, title, body):
    _box(s, x, y, w, h, fill=PALE, line=SKY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.25)
    _text(s, x + 0.3, y + 0.1, w - 0.6, 0.5, title, size=11, bold=True, color=NAVY)
    _text(s, x + 0.3, y + 0.6, w - 0.6, h - 0.7, body, size=10.5, color=NAVY)



hint(1.0, 6.7, 9.6, 2.9, "お母さま → KANATOくん",
     "先にやって見せて、わかるまで待つ。\n「楽しいね」「できたね」と気持ちを先に、\n理由はあとから短く")
hint(23.2, 6.7, 9.8, 2.9, "お母さま → RINKAちゃん",
     "止めるより、安全に試せる場所を用意する。\n「だめ」より「こっちならいいよ」。\n2つから選ばせると、決めたら早い")
hint(11.8, 13.2, 10.3, 2.5, "きょうだい：同じ藍（センス・おしゃれ）",
     "動く速さは妹のほうがずっと速い。\nお兄ちゃんのペースと「自分の場所」を守ると、\n2人とも持ち味が出やすい")

# 動き出しの速さのものさし
y0 = 16.6
_text(s, 0.8, y0 - 0.1, 6.0, 0.5, "動き出しの速さ", size=11, bold=True, color=GRAY)
bx, bw = 7.2, 25.0
_box(s, bx, y0 + 0.05, bw, 0.3, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
_text(s, bx, y0 + 0.5, 5, 0.5, "じっくり考えて", size=9, color=GRAY)
_text(s, bx + bw - 5, y0 + 0.5, 5, 0.5, "まず体が動く", size=9, color=GRAY, align=PP_ALIGN.RIGHT)
for nm, v, pc in [("KANATO", 56034720, "藍"), ("お母さま", 227734691, "黒"), ("RINKA", 2830302720, "藍")]:
    px = bx + bw * act_pos(v)
    _box(s, px - 0.3, y0 - 0.075, 0.6, 0.6, fill=COLORS[pc][0], line=WHITE, shape=MSO_SHAPE.OVAL, lw=1.5)
    _text(s, px - 2, y0 - 0.75, 4, 0.5, nm, size=10, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

prs.save(OUT)
print(OUT)
