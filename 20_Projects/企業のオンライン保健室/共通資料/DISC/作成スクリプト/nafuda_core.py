"""トリセツ名札（名刺サイズ・表裏）を作る共通部品。

会社ごとのデータファイルから build(OUT, PEOPLE, KIKINOU) を呼ぶ。
PEOPLE の1行：(氏名, パワーカラー, 色の説明, 深層心理, アクティビティレベル, シンキングパターン, ひとこと, ラッキーナンバー)
KIKINOU：{氏名: (行, 列)}　切りひらく(0,0)・組み立てる(0,1)・支える(1,0)・つなぐ(1,1)。未判定の人は入れない
"""
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

FONT = "游ゴシック"
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GRAY = RGBColor(0x77, 0x77, 0x77)
LIGHT = RGBColor(0xEE, 0xEE, 0xEE)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

TYPES = [
    (0, 0, "切りひらく", RGBColor(0xE8, 0x6A, 0x3A)),
    (0, 1, "組み立てる", RGBColor(0x3A, 0x7C, 0xC4)),
    (1, 0, "支える", RGBColor(0x4E, 0xA8, 0x6B)),
    (1, 1, "つなぐ", RGBColor(0xC2, 0x5B, 0xA8)),
]

# パワーカラー：(帯の色, 帯の上の文字色, 濃い色)
COLORS = {
    "白": (RGBColor(0xEE, 0xF0, 0xF3), NAVY, RGBColor(0x55, 0x60, 0x70)),
    "赤": (RGBColor(0xD9, 0x45, 0x3B), WHITE, RGBColor(0x9E, 0x24, 0x1C)),
    "橙": (RGBColor(0xF2, 0x99, 0x4A), NAVY, RGBColor(0xA8, 0x5A, 0x12)),
    "黄": (RGBColor(0xF5, 0xC5, 0x18), NAVY, RGBColor(0x9A, 0x74, 0x00)),
    "緑": (RGBColor(0x5D, 0xAE, 0x6B), WHITE, RGBColor(0x2F, 0x6E, 0x3B)),
    "青": (RGBColor(0x3A, 0x86, 0xC8), WHITE, RGBColor(0x1F, 0x5A, 0x8F)),
    "藍": (RGBColor(0x2E, 0x4A, 0x8B), WHITE, RGBColor(0x1C, 0x2E, 0x5A)),
    "紫": (RGBColor(0x8E, 0x5D, 0xB5), WHITE, RGBColor(0x5E, 0x35, 0x80)),
    "黒": (RGBColor(0x33, 0x33, 0x33), WHITE, RGBColor(0x22, 0x22, 0x22)),
}

# 深層心理（心のエンジン）の短い言葉
ENGINE = {"純": "気持ちに正直", "炎": "情熱・喜怒哀楽が大きい", "陽": "まじめ・誠実", "歓": "ポジティブ",
          "樹": "やさしさ", "海": "しなやか・柔軟", "星": "華がある", "旅": "新しいこと好き",
          "宙": "決めたらぶれない"}


def _box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=0.75):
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
    return s


def _text(sl, x, y, w, h, t, size=7, bold=False, color=NAVY, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, ln in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = ln
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.name = FONT
        r.font.color.rgb = color
    return tb


def _meter(sl, x, y, w, label, left, right, pos, note, bar, dot):
    _text(sl, x, y, w, 0.35, label, size=6, bold=True, color=GRAY)
    by = y + 0.42
    _box(sl, x, by, w, 0.14, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _box(sl, x, by, max(w * pos, 0.14), 0.14, fill=bar, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    d = 0.3
    _box(sl, x + w * pos - d / 2, by - 0.08, d, d, fill=dot, line=WHITE, shape=MSO_SHAPE.OVAL, lw=1)
    _text(sl, x, by + 0.2, w / 2, 0.3, left, size=5.5, color=GRAY)
    _text(sl, x + w / 2, by + 0.2, w / 2, 0.3, right, size=5.5, color=GRAY, align=PP_ALIGN.RIGHT)
    _text(sl, x, by + 0.48, w, 0.3, note, size=6, bold=True, color=NAVY)


# 心のテンポ（2026-12-07追加）：プロファイリング4ページ「Tempo of life / world of thought / あなたの心のテンポや行動のリズム」
# PEOPLE の9番目に (Tempo of life, world of thought, 心のテンポの言葉) を入れるとメーター3本の形になる。例 (4.2, "過去型", "ワンテンポゆっくり")
TEMPO_POS = {"じっくり・ゆっくり・静か": 0.1, "ワンテンポゆっくり": 0.2, "少しゆっくり": 0.3, "普通（標準・基準）": 0.4,
             "標準・基準": 0.4, "早くも遅くもできる": 0.45, "１にも９にもなれる": 0.45, "少しせかせか": 0.5, "ワンテンポ早い": 0.6,
             "せっかち・イライラ": 0.7, "なんでも早い": 0.8, "超せっかち・周りが遅く感じる": 0.92}
TEMPO_SHORT = {"普通（標準・基準）": "標準のテンポ", "標準・基準": "標準のテンポ", "じっくり・ゆっくり・静か": "じっくり・静か",
               "超せっかち・周りが遅く感じる": "超せっかち", "１にも９にもなれる": "早くも遅くもできる"}
WORLD = {"精神世界型": ("精神世界型", "心や意味を大事に考える"), "過去型": ("過去型", "経験を土台に考える"),
         "現在型": ("現在型", "今に集中して考える"), "未来型": ("未来型", "先を見通して考える"),
         "直感力・感性型": ("直感型", "感性で考える"), "直感型": ("直感型", "感性で考える"),
         "創造型": ("創造型", "生み出す発想で考える")}


def _meter3(sl, x, y, w, label, left, right, pos, note, bar, dot):
    """メーターを3本並べる時の詰めた版"""
    _text(sl, x, y, w, 0.28, label, size=5.8, bold=True, color=GRAY)
    by = y + 0.34
    _box(sl, x, by, w, 0.13, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _box(sl, x, by, max(w * pos, 0.13), 0.13, fill=bar, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    d = 0.27
    _box(sl, x + w * pos - d / 2, by - 0.07, d, d, fill=dot, line=WHITE, shape=MSO_SHAPE.OVAL, lw=1)
    _text(sl, x, by + 0.17, w / 2, 0.22, left, size=5, color=GRAY)
    _text(sl, x + w / 2, by + 0.17, w / 2, 0.22, right, size=5, color=GRAY, align=PP_ALIGN.RIGHT)
    _text(sl, x, by + 0.39, w, 0.26, note, size=5.8, bold=True, color=NAVY)


def act_pos(v):
    # プロファイリングの区分（0/200M/300M/500M/900M/8,700M）を目盛りにならべる
    pts = [(0, 0), (200e6, 0.2), (300e6, 0.35), (500e6, 0.55), (900e6, 0.75), (8.7e9, 1.0)]
    for (a, pa), (b, pb) in zip(pts, pts[1:]):
        if v <= b:
            return max(0.03, pa + (v - a) / (b - a) * (pb - pa))
    return 1.0


def act_note(v):
    if v < 200e6:
        return "思考型：納得するまで集めてから動く"
    if v < 300e6:
        return "思考＋直感型：動きながら集めて考える"
    if v < 500e6:
        return "直感型：人より少し早く動き出す"
    if v < 900e6:
        return "直感＋体験型：考えより体が先に動く"
    return "体験＋衝動型：まず体が動く"


def tp_note(t):
    if t < 40:
        return "フィーリング：気持ちで受け取る"
    if t < 70:
        return "両方：気持ちも理屈も使える"
    return "ロジカル：理屈・データで受け取る"


def _act_num(sl, act):
    """動き出し方の見出しにアクティビティレベルの数字を小さく足す（2026-12-20 標準化・orbで由香さんの依頼）"""
    for sh in sl.shapes:
        if sh.has_text_frame and sh.text_frame.text == "動き出し方（アクティビティレベル）":
            r = sh.text_frame.paragraphs[0].runs[0]
            r2 = sh.text_frame.paragraphs[0].add_run()
            r2.text = f"  {act:,}"
            r2.font.size = Pt(5)
            r2.font.bold = True
            r2.font.name = FONT
            r2.font.color.rgb = r.font.color.rgb


def _front(prs, person, my, header="企業のオンライン保健室　はたらくトリセツ", no_kikinou=False):
    name, pc, pc_desc, engine, act, tp, hitokoto, lucky = person[:8]
    tempo = person[8] if len(person) > 8 else None
    band, ink, dark = COLORS[pc]
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, 9.1, 5.5, fill=WHITE)
    _box(s, 0, 0, 9.1, 1.55, fill=band)
    _text(s, 0.35, 0.12, 5.5, 0.3, header, size=5.5, color=ink)
    _text(s, 0.35, 0.42, 6.3, 0.75, name, size=17, bold=True, color=ink)
    _text(s, 0.35, 1.13, 6.3, 0.3, f"パワーカラー {pc}：{pc_desc}", size=5.5, color=ink)
    _box(s, 6.95, 0.22, 1.8, 1.1, fill=WHITE, line=LIGHT if pc == "白" else None,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(s, 6.95, 0.25, 1.8, 0.3, "心のエンジン", size=5, color=GRAY, align=PP_ALIGN.CENTER)
    _text(s, 6.95, 0.5, 1.8, 0.55, engine, size=15, bold=True, color=dark, align=PP_ALIGN.CENTER)
    _text(s, 6.95, 1.02, 1.8, 0.25, ENGINE[engine], size=4.5, color=GRAY, align=PP_ALIGN.CENTER)

    gx, gy, cw, ch = 0.35, 1.95, 1.55, 0.95
    if no_kikinou:
        TYPES_ = []
    else:
        TYPES_ = TYPES
        _text(s, gx, 1.65, 3.3, 0.3, "利き脳タイプ" if my else "利き脳タイプ（未判定）", size=6, bold=True, color=GRAY)
    for r_, c_, tname, col in TYPES_:
        mine = (r_, c_) == my
        x = gx + c_ * (cw + 0.08)
        y = gy + r_ * (ch + 0.08)
        _box(s, x, y, cw, ch, fill=col if mine else LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        _text(s, x, y + 0.08, cw, 0.5, tname, size=7 if mine else 6.5, bold=mine,
              color=WHITE if mine else GRAY, align=PP_ALIGN.CENTER)
        _text(s, x, y + 0.55, cw, 0.3, "の人 ★あなた" if mine else "の人", size=5.5, bold=mine,
              color=WHITE if mine else GRAY, align=PP_ALIGN.CENTER)

    bar = dark if pc == "白" else band
    mx, mw = (0.35, 8.4) if no_kikinou else (3.85, 4.9)
    if tempo:
        tl, world, tlabel = tempo
        wname, wphrase = WORLD.get(world, (world, ""))
        _meter3(s, mx, 1.6, mw, "動き出し方（アクティビティレベル）", "じっくり考えて", "まず体が動く",
                act_pos(act), act_note(act), bar, dark)
        _act_num(s, act)
        _meter3(s, mx, 2.6, mw, f"伝わり方（シンキングパターン {tp}）", "気持ち・感動", "理屈・データ",
                (tp - 11) / 88, tp_note(tp), bar, dark)
        _meter3(s, mx, 3.62, mw, f"心のテンポ（{tl}・{wname}）", "ゆっくり・じっくり", "せかせか・早い",
                TEMPO_POS.get(tlabel, 0.45), f"{wname}：{wphrase}・{TEMPO_SHORT.get(tlabel, tlabel)}", bar, dark)
        hy, hh, hs = 4.62, 0.75, 6.5
    else:
        _meter(s, mx, 1.65, mw, "動き出し方（アクティビティレベル）", "じっくり考えて", "まず体が動く",
               act_pos(act), act_note(act), bar, dark)
        _act_num(s, act)
        _meter(s, mx, 2.9, mw, f"伝わり方（シンキングパターン {tp}）", "気持ち・感動", "理屈・データ",
               (tp - 11) / 88, tp_note(tp), bar, dark)
        hy, hh, hs = 4.2, 0.95, 7

    _box(s, 0.35, hy, 8.4, hh, fill=RGBColor(0xF4, 0xF4, 0xF4), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(s, 0.55, hy + 0.03, 1.6, hh - 0.08, "わたしへの\nひとこと", size=5.5, bold=True, color=dark)
    _text(s, 2.0, hy + 0.03, 5.6, hh - 0.08, hitokoto, size=hs, bold=True, color=NAVY)
    _text(s, 7.5, hy + 0.06, 1.15, hh - 0.14, f"Lucky\n{lucky}", size=6.5, bold=True, color=dark, align=PP_ALIGN.CENTER)


def _back(prs, back_title="トリセツ名札の見方", with_tempo=False, no_kikinou=False):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, 9.1, 5.5, fill=WHITE)
    _box(s, 0, 0, 9.1, 0.6, fill=NAVY)
    _text(s, 0.35, 0.05, 8.4, 0.5, back_title, size=9, bold=True, color=WHITE)
    if no_kikinou:  # 利き脳なし版（2026-12-22 荻野さん・由香さん指示）
        _text(s, 0.35, 0.9, 8.4, 0.4, "上の帯の色＝パワーカラー（外から見える印象）／心のエンジン＝潜在意識", size=6.5, color=NAVY)
        _text(s, 0.35, 1.5, 8.4, 0.4, "メーター＝動き出し方・伝わり方・心のテンポ", size=6.5, color=NAVY)
        _text(s, 0.35, 2.1, 8.4, 0.4, "真ん中が正解ではなく、どの位置もその人の持ち味です", size=6.5, color=NAVY)
        _text(s, 0.35, 2.7, 8.4, 0.4, "動き出し方の横の数字＝アクティビティレベル（平均は 240,000,000）", size=6, color=GRAY)
        _box(s, 0.35, 4.2, 8.4, 0.95, fill=RGBColor(0xEA, 0xF2, 0xFA), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        _text(s, 0.55, 4.25, 8.0, 0.85, "これは評価ではありません。自分を活かすヒントです。\n迷った時、人との関わり方に悩んだ時に見てください。", size=6.5, bold=True, color=NAVY)
        return
    _text(s, 0.35, 0.7, 8.4, 0.35, "利き脳タイプ：指を組んで下になる親指＝受け取り方／腕を組んで下になる腕＝出し方", size=5.5, color=GRAY)
    desc = {
        "切りひらく": "親指 左・腕 右｜新しいことの最初の一歩",
        "組み立てる": "親指 左・腕 左｜見通しと段取りで形にする",
        "支える": "親指 右・腕 右｜役割が決まると力を尽くす",
        "つなぐ": "親指 右・腕 左｜みんなで動くと場が明るい",
    }
    for i, (r_, c_, name, col) in enumerate(TYPES):
        y = 1.1 + i * 0.55
        _box(s, 0.35, y, 1.7, 0.45, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        _text(s, 0.35, y, 1.7, 0.45, name + "人", size=6.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        _text(s, 2.2, y, 6.6, 0.45, desc[name], size=6, color=NAVY)
    _text(s, 0.35, 3.35, 8.4, 0.35, "上の帯の色＝パワーカラー（外から見える印象）／心のエンジン＝潜在意識", size=5.5, color=GRAY)
    _text(s, 0.35, 3.7, 8.4, 0.35, ("メーター＝動き出し方・伝わり方・心のテンポ。" if with_tempo else "メーター＝動き出し方・伝わり方。") + "真ん中が正解ではなく、どの位置もその人の持ち味です", size=5.5, color=GRAY)
    _box(s, 0.35, 4.2, 8.4, 0.95, fill=RGBColor(0xEA, 0xF2, 0xFA), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(s, 0.55, 4.25, 8.0, 0.85, "これは評価ではありません。関わり方のヒントです。\n「この人にはどう伝えるといいかな？」と思った時に見てください。", size=6.5, bold=True, color=NAVY)


def build(out, people, kikinou, header="企業のオンライン保健室　はたらくトリセツ", back_title="トリセツ名札の見方", no_kikinou=False):
    prs = Presentation()
    prs.slide_width = Cm(9.1)
    prs.slide_height = Cm(5.5)
    for person in people:
        _front(prs, person, kikinou.get(person[0]), header, no_kikinou)
    _back(prs, back_title, with_tempo=any(len(p) > 8 for p in people), no_kikinou=no_kikinou)
    prs.save(out)
    return out

