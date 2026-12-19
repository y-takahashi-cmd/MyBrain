"""Uワード グローバルオンラインマルシェ 2026-12-26 出展スライド v0.9（通常価格→マルシェ価格を追加・12/19／v0.8：画像を高級路線に差し替え・表記「グローバルマルシェ」＝由香さんのデスクトップv0.6の修正を反映・12/19）
12/18 由香さん：Uワードは女性が多いのに男性ばかり → 事例を女性2人＋齋藤さんに。3枚目の絵も女性に
12/18 由香さん：事例の中身を確定（A＝不死鳥のように諦めない・B＝理屈でなく「なぜ売りたいか・誰とやりたいか」を語る・C＝100億→60億に縮んでいたと気づき動き方が変わった）。事例Cを追加して18枚
12/18 由香さん：ラグジュアリーは「どこのお貴族様？」で現実味がない → Uワードで「まだまだ広げたい」人向けに作り直し。
バックエンド＝タマラ・リナシータにつながる流れ（その先の扉）／事例＝その後の結果がわかる2人／絵＝実在しそうな経営者の写真風
--- 以下 v0.3 の方針 ---
12/18 由香さん：「絵が字で見えない」「庶民の絵柄ではなく、自分の次の扉を開けるワクワク・ラグジュアリー」
- テーマ：あなたの次の扉を開ける
- 絵の上に字を重ねない（絵の場所と字の場所を分ける。ID札も字の側に置く）
- 色：深い紺・アイボリー・シャンパンゴールド（光やキラキラは使わない）
- 全ページに ID：81833／スマホ向けに字は大きく／カードは利き脳なし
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
IMG = os.path.join(BASE, "20261226_Uワード画像", "premium")
OUT = os.path.join(BASE, "Uワード_グローバルマルシェ_20261226_スライド_v0.9.pptx")
MD = os.path.join(BASE, "Uワード_グローバルマルシェ_20261226_発表原稿_v0.7.md")
CARD_F = os.path.join(BASE, "見本カード_髙橋由香_マルシェ版_表.png")

NAVY = RGBColor(0x16, 0x23, 0x3A)
IVORY = RGBColor(0xF7, 0xF2, 0xE8)
GOLD = RGBColor(0xC8, 0x5A, 0x2E)      # 朱（アイボリーの上・元気な差し色）
GOLD_L = RGBColor(0xF4, 0xB3, 0x7A)    # あんず色（紺の上）
INK = RGBColor(0x1E, 0x2A, 0x3A)
SUB = RGBColor(0x6E, 0x66, 0x5C)
EMER = RGBColor(0x1F, 0x5C, 0x4F)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUB_D = RGBColor(0xC9, 0xC3, 0xB6)     # 紺の上の小さい字

HEAD = "UD デジタル 教科書体 N-B"
BODY = "BIZ UDPゴシック"

W, H = 33.867, 19.05
prs = Presentation()
prs.slide_width, prs.slide_height = Cm(W), Cm(H)


def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=1.0, adj=0.12):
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
    return s


def text(sl, x, y, w, h, lines, size=32, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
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
        for tag in ("ea", "latin"):
            el = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag)
            if el is None:
                el = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag, {})
                rPr.append(el)
            el.set("typeface", f)
    return tb


def rich(sl, x, y, w, h, paras, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0):
    """1行に複数の文字（取り消し線あり）を並べる。paras=[[(文字,大きさ,色,太字,取消),...],...]"""
    tb = sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        for t, sz, col, b, st in runs:
            r = p.add_run()
            r.text = t
            r.font.size = Pt(sz)
            r.font.color.rgb = col
            r.font.bold = b
            r.font.name = BODY
            rPr = r._r.get_or_add_rPr()
            if st:
                rPr.set("strike", "sngStrike")
            for tag in ("ea", "latin"):
                el = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag, {"typeface": BODY})
                rPr.append(el)
    return tb


def pic_fill(sl, name, x, y, w, h, fx=0.5, fy=0.5):
    """枠いっぱいに絵を敷く（はみ出しは切る）。fx/fy=残す位置（0=左/上・1=右/下）"""
    path = os.path.join(IMG, name + ".png")
    if not os.path.exists(path):
        box(sl, x, y, w, h, fill=RGBColor(0x2A, 0x38, 0x52))
        text(sl, x, y, w, h, f"（絵：{name}）", size=20, color=SUB_D, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        return None
    iw, ih = Image.open(path).size
    p = sl.shapes.add_picture(path, Cm(x), Cm(y), Cm(w), Cm(h))
    box_r, img_r = w / h, iw / ih
    if img_r > box_r:
        keep = box_r / img_r
        p.crop_left = (1 - keep) * fx
        p.crop_right = (1 - keep) * (1 - fx)
    else:
        keep = img_r / box_r
        p.crop_top = (1 - keep) * fy
        p.crop_bottom = (1 - keep) * (1 - fy)
    return p


def id_badge(sl, x, y, dark):
    """ID札（字の側に置く＝絵にかぶらない）"""
    box(sl, x, y, 8.4, 2.2, fill=GOLD_L if dark else NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.5)
    text(sl, x, y, 8.4, 2.2, "ID：81833", size=38, bold=True, color=NAVY if dark else IVORY,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def footer(sl, x, dark):
    text(sl, x, H - 1.25, 16, 0.8, "海音（かのん）〜心体の調律〜　髙橋由香", size=13, color=SUB_D if dark else SUB)


def page(bg):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    box(sl, 0, 0, W, H, fill=bg)
    return sl


IW = 19.6        # 絵の幅（半分より少し広く）
TW = W - IW      # 字の側の幅


def split(img, side, dark, title, body=None, fx=0.5, tsize=40, ty=3.4, by=None):
    """side='L'なら絵が左。字の側にID札・店名を置き、絵には何も重ねない"""
    bg = NAVY if dark else IVORY
    sl = page(bg)
    ix = 0 if side == "L" else TW
    pic_fill(sl, img, ix, 0, IW, H, fx)
    # 絵と字の境目に細い金の線
    box(sl, (IW if side == "L" else TW) - 0.06, 0, 0.12, H, fill=GOLD_L)
    tx = (IW if side == "L" else 0) + 1.1
    tw = TW - 2.2
    id_badge(sl, tx, 0.8, dark)
    if isinstance(title, str):
        title = [(t, tsize, IVORY if dark else INK, False, HEAD) for t in title.split("\n")]
    text(sl, tx, ty, tw, 8.5, title, spacing=1.15)
    if body:
        if isinstance(body, str):
            body = [(t, 28, SUB_D if dark else SUB, False, BODY) for t in body.split("\n")]
        text(sl, tx, by if by else 11.2, tw, 6.5, body, spacing=1.25)
    footer(sl, tx, dark)
    return sl, tx, tw


def hero(img, fy=0.5, band=6.6):
    """上に絵（全幅）、下に紺の帯。字は帯の中だけ"""
    sl = page(NAVY)
    pic_fill(sl, img, 0, 0, W, H - band, 0.5, fy)
    box(sl, 0, H - band - 0.06, W, 0.12, fill=GOLD_L)
    return sl, H - band


# 1 表紙 -------------------------------------------------------------
sl, top = hero("01_cover", fy=0.35)
text(sl, 1.4, top + 0.6, 22, 1.0, "Uワード グローバルマルシェ　12/26", size=18, color=GOLD_L)
text(sl, 1.4, top + 1.5, 22, 2.6, "自己性質分析", size=60, font=HEAD, color=IVORY, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.4, top + 4.2, 22, 1.4, "あなたのビジネスの、次の扉を開ける。", size=28, font=HEAD, color=GOLD_L)
id_badge(sl, W - 9.6, top + 0.9, True)
text(sl, W - 12.0, top + 3.6, 10.8, 2.2, [("タマラヒーラー・看護師", 18, SUB_D, False, BODY),
                                           ("髙橋由香（ゆっち）", 28, IVORY, True, BODY)],
     align=PP_ALIGN.RIGHT, spacing=1.1)

# 2 問いかけ -----------------------------------------------------------
split("02_question", "L", False, fx=0.5, title=
      [("いきなりですが", 26, GOLD, True, BODY), ("自分の「使い方」", 40, INK, False, HEAD),
       ("説明できますか？", 40, INK, False, HEAD)],
      body="自分の強みを\nひと言で言えますか？", ty=4.0, by=10.8)

# 3 あるある -------------------------------------------------------------
split("13_struggle_w", "R", True, fx=0.55, title="こんなこと\nありませんか？",
      body=[("・人に会っても", 30, IVORY, True, BODY), ("　仕事につながらない", 30, IVORY, True, BODY),
            ("・頑張っても空回り", 30, IVORY, True, BODY), ("・何を伝えればいい？", 30, IVORY, True, BODY)], ty=4.0, by=9.4)

# 4 ズレ ---------------------------------------------------------------
split("04_gap", "L", False, fx=0.45, title=
      [("努力不足では", 40, INK, False, HEAD), ("ありません。", 40, INK, False, HEAD)],
      body=[("鍵を、少しだけ", 32, INK, True, BODY), ("斜めに差している", 32, INK, True, BODY),
            ("だけ。", 40, GOLD, True, BODY)], ty=4.0, by=9.6)

# 5 わたしの話 ---------------------------------------------------------
split("05_story", "R", True, fx=0.5, title="わたしも\n空回りして\nいました",
      body=[("看護師20年。", 28, SUB_D, False, BODY), ("がんで「余命1年」。", 28, SUB_D, False, BODY),
            ("性質を知って", 30, IVORY, True, BODY), ("頑張り方を変えた。", 30, GOLD_L, True, BODY)],
      ty=3.6, by=10.0)

# 6 わかる4つ（絵なし・紺に金の枠） ------------------------------------
sl = page(NAVY)
id_badge(sl, W - 9.6, 0.8, True)
text(sl, 1.4, 0.8, 22, 3.4, "生年月日と生まれた場所で\nわかる、4つのこと", size=38, font=HEAD, color=IVORY,
     anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)
tiles = [("パワーカラー", "人から\nどう見える？"), ("心のエンジン", "本当は\n何で動く？"),
         ("動き出し方", "考えて？\n体が先？"), ("伝わり方", "気持ちで？\n理屈で？")]
for i, (h_, d) in enumerate(tiles):
    x = 1.4 + i * 7.85
    box(sl, x, 5.2, 7.35, 11.4, line=GOLD_L, lw=1.5)
    text(sl, x, 6.2, 7.35, 1.2, f"0{i + 1}", size=24, color=GOLD_L, align=PP_ALIGN.CENTER, font=HEAD)
    text(sl, x, 7.6, 7.35, 1.8, h_, size=30, bold=True, color=IVORY, align=PP_ALIGN.CENTER)
    box(sl, x + 2.4, 9.8, 2.55, 0.06, fill=GOLD_L)
    text(sl, x, 10.6, 7.35, 5.0, d, size=30, color=IVORY, align=PP_ALIGN.CENTER, spacing=1.25)
footer(sl, 1.4, True)

# 7 わたしのカード -------------------------------------------------------
sl = page(IVORY)
id_badge(sl, W - 9.6, 0.8, False)
text(sl, 1.4, 0.8, 22, 2.4, "たとえば、わたしはこう。", size=42, font=HEAD, color=INK, anchor=MSO_ANCHOR.MIDDLE)
p = sl.shapes.add_picture(CARD_F, Cm(1.4), Cm(4.4), width=Cm(20.5))
p.line.color.rgb = GOLD
p.line.width = Pt(1.5)
for i, (k, v, col) in enumerate([("黄色", "目立つ・楽しい", GOLD), ("炎", "情熱", RGBColor(0xB5, 0x3A, 0x2A)),
                                  ("思考型", "決めたら走る", EMER)]):
    y = 4.6 + i * 4.2
    text(sl, 23.4, y, 9.4, 1.9, k, size=38, bold=True, color=col)
    text(sl, 23.4, y + 1.9, 9.4, 1.5, v, size=26, color=SUB)
footer(sl, 1.4, False)


# 8・9 事例 --------------------------------------------------------------
def case(img, side, dark, label, who, before, after, fx=0.5):
    sl, tx, tw = split(img, side, dark, [(label, 40, IVORY if dark else INK, False, HEAD)], fx=fx, ty=3.4)
    text(sl, tx, 5.6, tw, 1.2, who, size=24, color=GOLD_L if dark else GOLD, bold=True)
    c1, c2 = (SUB_D, IVORY) if dark else (SUB, INK)
    text(sl, tx, 7.4, tw, 1.0, "セッション前", size=22, color=c1)
    text(sl, tx, 8.4, tw, 3.0, before, size=30, color=c2, spacing=1.15)
    box(sl, tx, 11.6, 3.0, 0.06, fill=GOLD_L if dark else GOLD)
    text(sl, tx, 12.2, tw, 1.0, "その後", size=22, color=GOLD_L if dark else GOLD, bold=True)
    text(sl, tx, 13.2, tw, 3.6, after, size=30, bold=True, color=c2, spacing=1.15)


case("11_caseW1", "R", True, "Aさんの場合", "女性起業家", "自分の苦手が\nわかっていなかった", "苦手を人に任せて\n年商アップ", fx=0.5)
case("12_caseW2", "L", False, "Bさんの場合", "女性起業家", "理屈で\n説明していた", "想いを伝えはじめ\nコミュニティが拡大", fx=0.5)
case("07_caseB", "R", True, "Cさんの場合", "代理店づくりの仕事", "理屈で説明して\n半年間 代理店ゼロ", "想いを語りはじめ\nその月に契約", fx=0.55)

# 10 60分 ----------------------------------------------------------------
sl, tx, tw = split("08_zoom", "R", False, "Zoomで60分", ty=3.6, fx=0.45)
for i, (n, t) in enumerate([("1", "あなたを分析"), ("2", "画面で解説"), ("3", "この先の広げ方を\n一緒に考える")]):
    y = 6.8 + i * 3.6
    box(sl, tx, y, 2.4, 2.4, fill=NAVY, shape=MSO_SHAPE.OVAL)
    text(sl, tx, y, 2.4, 2.4, n, size=32, color=GOLD_L, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font=HEAD)
    text(sl, tx + 3.0, y - 0.3, tw - 3.0, 3.0, t, size=30, bold=True, color=INK, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)

# 11 商品① ------------------------------------------------------------
sl = page(NAVY)
id_badge(sl, W - 9.6, 0.8, True)
text(sl, 1.4, 1.0, 22, 1.4, "グローバルマルシェ限定", size=26, color=GOLD_L, bold=True)
text(sl, 1.4, 2.8, 30, 2.6, "自己性質分析（Zoom 60分）", size=46, font=HEAD, color=IVORY)
box(sl, 1.4, 6.6, 21.0, 10.2, line=GOLD_L, lw=2)
box(sl, 1.75, 6.95, 20.3, 9.5, line=GOLD_L, lw=0.75)
rich(sl, 1.4, 7.4, 21.0, 1.6, [[("通常 ", 28, IVORY, False, False), ("18,000円", 34, IVORY, True, True),
                                  ("　の内容が", 28, IVORY, False, False)]])
text(sl, 1.4, 9.0, 21.0, 7.4, [("ALL", 40, GOLD_L, False, HEAD), ("5,500P", 110, IVORY, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
box(sl, 23.6, 8.0, 8.8, 7.4, fill=GOLD_L, shape=MSO_SHAPE.OVAL)
text(sl, 23.6, 8.0, 8.8, 7.4, [("限定", 32, NAVY, True, BODY), ("12名", 64, NAVY, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
footer(sl, 1.4, True)

# 12 商品② ------------------------------------------------------------
sl = page(IVORY)
id_badge(sl, W - 9.6, 0.8, False)
text(sl, 1.4, 1.0, 22, 1.4, "グローバルマルシェ限定", size=26, color=GOLD, bold=True)
text(sl, 1.4, 2.8, 31, 2.6, "個性伸ばし方カード（解説なし）", size=42, font=HEAD, color=INK)
p = sl.shapes.add_picture(CARD_F, Cm(1.4), Cm(6.4), width=Cm(18.0))
p.line.color.rgb = GOLD
p.line.width = Pt(1.5)
box(sl, 20.6, 6.4, 11.9, 6.8, fill=NAVY)
rich(sl, 20.6, 6.9, 11.9, 1.3, [[("通常 ", 22, IVORY, False, False), ("5,000円", 26, IVORY, True, True),
                                  ("　の内容が", 22, IVORY, False, False)]])
text(sl, 20.6, 8.2, 11.9, 4.8, [("ALL", 30, GOLD_L, False, HEAD), ("2,000P", 70, IVORY, True, BODY)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
text(sl, 20.6, 13.8, 11.9, 3.2, "あなたの分を\n1枚お作りします", size=30, bold=True, color=INK,
     align=PP_ALIGN.CENTER, spacing=1.15)
footer(sl, 1.4, False)

# 13 名刺の裏 -----------------------------------------------------------
sl = page(IVORY)
id_badge(sl, W - 9.6, 0.8, False)
text(sl, 1.4, 0.8, 22, 2.4, "名刺の裏に使うと、面白い。", size=42, font=HEAD, color=INK, anchor=MSO_ANCHOR.MIDDLE)
box(sl, 1.6, 5.6, 12.0, 7.3, fill=WHITE, line=GOLD, lw=1.25)
text(sl, 1.6, 5.6, 12.0, 7.3, [("名刺", 22, SUB, False, BODY), ("髙橋由香", 44, INK, False, HEAD)],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 13.8, 6.0, 4.6, 1.4, "うらがえすと", size=20, color=GOLD, bold=True, align=PP_ALIGN.CENTER)
text(sl, 13.8, 7.4, 4.6, 3.0, "→", size=72, color=GOLD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
p = sl.shapes.add_picture(CARD_F, Cm(18.6), Cm(5.4), width=Cm(14.0))
p.line.color.rgb = GOLD
p.line.width = Pt(1.5)
box(sl, 1.6, 14.4, 30.8, 2.6, fill=NAVY)
text(sl, 1.6, 14.4, 30.8, 2.6, "「えっ、これ何？」から、話がはずむ", size=34, bold=True, color=IVORY,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
footer(sl, 1.4, False)

# 14 こんな方に -------------------------------------------------------
sl = page(NAVY)
id_badge(sl, W - 9.6, 0.8, True)
text(sl, 1.4, 0.8, 22, 2.4, "こんな方に、おすすめです", size=42, font=HEAD, color=IVORY, anchor=MSO_ANCHOR.MIDDLE)
for i, t in enumerate(["ビジネスを、もっと広げたい", "人に会っても、仕事につながらない", "自分の強みを、ひと言で言えない"]):
    y = 5.0 + i * 4.0
    box(sl, 1.4, y, 31.0, 3.3, line=GOLD_L, lw=1.25)
    text(sl, 2.2, y, 2.4, 3.3, "✓", size=36, color=GOLD_L, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 4.6, y, 27.5, 3.3, t, size=36, bold=True, color=IVORY, anchor=MSO_ANCHOR.MIDDLE)
footer(sl, 1.4, True)

# 15 その先の扉（タマラ・講座の名前は出さず、道すじだけ） ----------------
sl = page(NAVY)
id_badge(sl, W - 9.6, 0.8, True)
text(sl, 1.4, 0.8, 22, 2.4, "その先にも、扉があります", size=42, font=HEAD, color=IVORY, anchor=MSO_ANCHOR.MIDDLE)
steps = [("1", "知る", "自己性質分析", GOLD_L), ("2", "整える", "エネルギーを整える", IVORY), ("3", "仕事にする", "自分の力を仕事に", IVORY)]
for i, (n, t, d, col) in enumerate(steps):
    x = 1.4 + i * 10.6
    box(sl, x, 5.0, 9.6, 10.0, fill=RGBColor(0x22, 0x33, 0x50) if i else RGBColor(0x2E, 0x42, 0x63), line=GOLD_L, lw=1.5 if i == 0 else 0.75)
    text(sl, x, 5.6, 9.6, 1.4, f"とびら {n}", size=22, color=GOLD_L, align=PP_ALIGN.CENTER)
    text(sl, x, 7.4, 9.6, 3.0, t, size=50, font=HEAD, color=col, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, x + 0.4, 11.2, 8.8, 2.6, d, size=26, color=SUB_D, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if i < 2:
        text(sl, x + 9.55, 8.4, 1.1, 2.0, "›", size=48, color=GOLD_L, align=PP_ALIGN.CENTER)
text(sl, 1.4, 15.6, 31, 1.6, "今日の自己性質分析は、とびら1。その先は60分の中で、あなたに合わせてお話しします。", size=22,
     color=IVORY)
footer(sl, 1.4, True)

# 16 2ステップ -------------------------------------------------------
sl = page(IVORY)
id_badge(sl, W - 9.6, 0.8, False)
text(sl, 1.4, 0.8, 22, 2.4, "お申込みは、2ステップ", size=42, font=HEAD, color=INK, anchor=MSO_ANCHOR.MIDDLE)
for i, (n, t1, t2) in enumerate([("1", "店舗ページを開く", "海音（かのん）\n〜心体の調律〜"),
                                 ("2", "「メニュー」から", "【グローバル限定】を選んで\nカートへ")]):
    x = 1.4 + i * 15.9
    box(sl, x, 4.8, 15.0, 11.8, fill=WHITE, line=GOLD, lw=1.25)
    text(sl, x, 5.4, 15.0, 2.8, n, size=64, color=GOLD, align=PP_ALIGN.CENTER, font=HEAD)
    text(sl, x + 0.6, 9.0, 13.8, 7.0, [(t1, 34, INK, True, BODY), (t2, 26, SUB, False, BODY)],
         align=PP_ALIGN.CENTER, spacing=1.3)
footer(sl, 1.4, False)

# 17 さいご -------------------------------------------------------------
sl, top = hero("09_finale", fy=0.3, band=7.4)
text(sl, 1.4, top + 0.5, 20, 1.6, "今日ここで会えたのも、ご縁です。", size=28, font=HEAD, color=GOLD_L)
text(sl, 1.4, top + 2.0, 20, 3.4, "ID：81833", size=80, bold=True, color=IVORY, anchor=MSO_ANCHOR.MIDDLE)
text(sl, 1.4, top + 5.5, 20, 1.4, "自己性質分析は 先着12名さま", size=26, bold=True, color=GOLD_L)
id_badge(sl, W - 9.6, top + 0.8, True)
text(sl, W - 12.0, top + 3.8, 10.8, 2.6, "次の扉、\n一緒に開けましょう。", size=24, font=HEAD, color=IVORY,
     align=PP_ALIGN.RIGHT, spacing=1.2)

# 発表原稿をノート欄へ ------------------------------------------------------
src = open(MD, encoding="utf-8").read().split("## 由香さんに確かめたいこと")[0]
parts = re.split(r"【(\d+)】\n", src)
notes = {int(parts[i]): parts[i + 1].strip().rstrip("-").strip() for i in range(1, len(parts), 2)}
for i, s in enumerate(prs.slides, 1):
    if i in notes:
        s.notes_slide.notes_text_frame.text = notes[i]
prs.save(OUT)
print(OUT, len(prs.slides), "notes", len(notes))
