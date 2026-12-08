# BNI自己紹介2：ストレスチェックアプリでできること（全部）BNI背景版
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BG = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\BNI背景_基本.png"
OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\BNI自己紹介2_ストレスチェックアプリでできること_髙橋由香_v0.2.pptx"

RED = RGBColor(0xCF, 0x20, 0x30)
GRAY = RGBColor(0x66, 0x66, 0x66)
DARK = RGBColor(0x33, 0x33, 0x33)
LIGHT = RGBColor(0xF7, 0xF7, 0xF7)
PINK = RGBColor(0xFB, 0xEC, 0xEE)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Meiryo"
FOOT = "LLC株式会社　企業のオンライン保健室　髙橋 由香（看護師／ストレスチェック実施者）"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def text(slide, x, y, w, h, lines, size=12, color=DARK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    if isinstance(lines, str):
        lines = [lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = ln
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
    return tb


def box(slide, x, y, w, h, fill, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    return s


def label(slide, x, y, w, h, t, size=13):
    s = box(slide, x, y, w, h, RED)
    tf = s.text_frame
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = t
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = WHITE
    return s


def base(title, sub):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(BG, 0, 0, prs.slide_width, prs.slide_height)
    text(s, 0.6, 0.3, 12.1, 0.6, title, size=26, color=RED, bold=True)
    ln = s.shapes.add_connector(1, Inches(0.6), Inches(0.98), Inches(12.73), Inches(0.98))
    ln.line.color.rgb = RED
    ln.line.width = Pt(1.5)
    text(s, 0.6, 1.05, 12.1, 0.4, sub, size=13, color=GRAY, bold=True)
    text(s, 2.2, 7.0, 8.8, 0.3, FOOT, size=10, color=GRAY, align=PP_ALIGN.CENTER)
    return s


# ---------- 1枚目：できること全部 ----------
s = base("ストレスチェックアプリでできること（全部）",
         "法律で決まった57問はそのまま。変わるのは「受けたあと」と「担当者の手間」です。")

cols = [
    ("① 受ける前（準備）", [
        "年間の費用と導入までの流れがすぐ分かる",
        "準備の台帳：順番どおり進めれば法律に沿って迷わずできる",
        "対象になる人を正しく判定（雇用形態でなく契約期間と労働時間で）",
        "実施者・担当者を決める（人事権のある人は担当になれない）",
        "実施規程・社員への案内文のひな形",
        "名簿は人事情報から自動",
        "社員へ「会社に結果は見られない」と先に伝える",
    ]),
    ("② 社員が受ける", [
        "スマホで約10分",
        "メールのリンクから回答・ログイン不要",
        "法律で決まった57問（厚労省の基準どおり）",
        "くわしく見たい会社は＋23問も選べる",
        "「本来の力」がどれだけ出せているか（SPQ）",
        "毎月・毎週の「はたらく前向きさ」7問チェック",
        "年2回にして、2回目をホルモンバランスチェックにもできる",
    ]),
    ("③ 実施中（手間が減る）", [
        "配信・回収が自動",
        "未回答の確認が自動",
        "まだの人への声かけ用リストが出る",
        "採点・高ストレスの判定も自動（最後は実施者が確認して確定）",
        "運営ごとお任せもできる",
    ]),
    ("④ 受けたあと（保健室）", [
        "看護師・実施者が結果を確認",
        "必要な人を面談・相談へ",
        "必要なら医師（産業医）へつなぐ",
        "毎月の変化を「線」で追う",
        "気になる下がり方があれば、本人の同意をとって会社へ「気にかけてあげて」とお知らせ",
        "チャット相談・保健室だより",
    ]),
    ("⑤ 会社に届くもの", [
        "受検率・だれがまだか",
        "部署・年代ごとの集団分析（全国平均と比べる）",
        "仕事のストレス判定図",
        "「本来の力」の損失率（全国平均22.5%と比べる）",
        "労基署への報告書を自動で作成",
        "安全衛生委員会にそのまま出せる報告書",
        "健康経営の取り組みの材料になる",
    ]),
    ("⑥ 社員を守るしくみ", [
        "個人の回答・点数は会社に見せない",
        "だれが高ストレスかも会社に見せない",
        "面談・相談の中身も会社に見せない",
        "10人未満の集団は同意なしに出さない",
        "だから社員が本音で答えられる",
        "結果は法律どおり5年保存",
    ]),
]
x0, y0, cw, gap = 0.6, 1.6, 1.955, 0.08
for i, (head, items) in enumerate(cols):
    x = x0 + i * (cw + gap)
    label(s, x, y0, cw, 0.42, head, size=11)
    box(s, x, y0 + 0.42, cw, 4.75, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(s, x + 0.06, y0 + 0.55, cw - 0.12, 4.6, ["・" + t for t in items], size=11.5, spacing=1.05)

# ---------- 2枚目：会社に届くもの・届かないもの ----------
s = base("会社に届くもの・届かないもの",
         "個人の結果はお渡ししません。そのかわり、会社の課題を見つける材料をお渡しします。")
label(s, 0.6, 1.6, 5.9, 0.45, "会社が見られるもの", size=15)
box(s, 0.6, 2.05, 5.9, 3.3, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
text(s, 0.8, 2.2, 5.5, 3.1, [
    "・受検率、だれが受けてだれがまだか（声かけ用）",
    "・部署・年代ごとの集団分析の報告書",
    "　（負担・裁量・上司や同僚の支えを全国と比べる）",
    "・「本来の力」の損失率",
    "　（体調で出せていない仕事の割合）",
    "・労基署への報告に必要な数値（50人以上の事業場）",
    "・気になる変化があったときの保健室からのお知らせ",
], size=15, spacing=1.3)
gray_lbl = box(s, 6.8, 1.6, 5.93, 0.45, GRAY)
tf = gray_lbl.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "会社が見られないもの"; r.font.name = FONT; r.font.size = Pt(15); r.font.bold = True; r.font.color.rgb = WHITE
box(s, 6.8, 2.05, 5.93, 3.3, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
text(s, 7.0, 2.2, 5.5, 3.1, [
    "・個人の回答内容・点数",
    "・だれが高ストレスと判定されたか",
    "・個人の面談・相談の内容",
    "・10人未満の集団の結果（個人が推測できるため）",
], size=15, spacing=1.3)
box(s, 0.6, 5.55, 12.13, 1.0, PINK)
text(s, 0.8, 5.6, 11.8, 0.9, [
    "会社に知られないから、社員が本音で答える。本音が集まるから、辞める前の「下がり始め」に気づける。",
    "※ 本人が自分から医師の面接指導を申し出たときだけ、会社は「申し出があった」ことを知ります（法律で決まっているため）。",
], size=12, color=DARK, spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 3枚目：プランと料金 ----------
s = base("3つのプランと料金",
         "1人あたりの年額 × 人数 ＋ 初期費用 50,000円（初年度のみ）。金額はすべて税別です。")
rows = [
    ("", "ライト\n自社で運営", "スタンダード\n運営お任せ", "プレミアム★おすすめ\nお任せ＋面談・相談"),
    ("1人・年", "2,600円", "5,400円", "14,400円"),
    ("法定57問・自動採点・集団分析", "●", "●", "●"),
    ("労基署への報告書を自動で作成", "●", "●", "●"),
    ("規程・案内文のひな形", "●", "●", "●"),
    ("配信・回収・声かけを保健室が代行", "—", "●", "●"),
    ("毎月・毎週の定期チェック", "—", "●", "●"),
    ("面談・相談（10人あたり年6回まで無料）", "追加できる", "追加できる", "●"),
    ("産業医へのつなぎ（仲介手数料込み）", "追加できる", "追加できる", "●"),
    ("保健室だより", "追加できる", "追加できる", "●"),
    ("チェック年2回（2回目はホルモンも可）", "—", "—", "●"),
]
tbl = s.shapes.add_table(len(rows), 4, Inches(0.6), Inches(1.55), Inches(8.3), Inches(4.6)).table
widths = [3.2, 1.6, 1.6, 1.9]
for i, w in enumerate(widths):
    tbl.columns[i].width = Inches(w)
for ri, row in enumerate(rows):
    tbl.rows[ri].height = Inches(0.6 if ri == 0 else 0.43)
    for ci, val in enumerate(row):
        c = tbl.cell(ri, ci)
        c.margin_left = c.margin_right = Inches(0.06)
        c.margin_top = c.margin_bottom = Inches(0.03)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.fill.solid()
        if ri == 0:
            c.fill.fore_color.rgb = RED if ci else WHITE
        elif ri == 1:
            c.fill.fore_color.rgb = PINK
        else:
            c.fill.fore_color.rgb = WHITE if ri % 2 else LIGHT
        tf = c.text_frame
        tf.word_wrap = True
        for li, ln in enumerate(val.split("\n")):
            p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = ln
            r.font.name = FONT
            r.font.size = Pt(11 if not (ri == 1 and ci) else 15)
            r.font.bold = ri <= 1 or val == "●"
            r.font.color.rgb = WHITE if ri == 0 else (RED if (ri == 1 or val == "●") else DARK)

label(s, 9.2, 1.55, 3.53, 0.4, "あとから追加できるもの", size=12)
box(s, 9.2, 1.95, 3.53, 1.75, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
text(s, 9.3, 2.0, 3.35, 1.65, [
    "・面談・相談　15,000円／60分",
    "・産業医へのつなぎ　15,000円／1件",
    "・チャット相談　10,000円／月",
    "・保健室だより　1,000円／月",
], size=11, spacing=1.2)
label(s, 9.2, 3.85, 3.53, 0.4, "例：30名の会社（初年度）", size=12)
box(s, 9.2, 4.25, 3.53, 1.9, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
text(s, 9.3, 4.3, 3.35, 1.8, [
    "ライト　　　128,000円",
    "スタンダード　212,000円",
    "プレミアム　　482,000円",
    "2年目からは初期費用なし",
    "（78,000円／162,000円／432,000円）",
], size=11, spacing=1.2)
text(s, 0.6, 6.5, 12.1, 0.4,
     "※ 2028年4月から、50人未満の会社もストレスチェックが義務になります。会社と個人の負担の分け方はご相談で決められます。",
     size=11, color=GRAY)

prs.save(OUT)
print(OUT)




