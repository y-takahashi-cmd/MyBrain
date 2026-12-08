# ストレスチェック ご案内ブック（目次から各ページへ飛べる）
#   py build.py bni   → BNI背景版（BNI_REALIZE）
#   py build.py plain → 通常版（ストレスチェック/営業資料）
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

MODE = sys.argv[1] if len(sys.argv) > 1 else "bni"
if MODE == "bni":
    BG = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\BNI背景_基本.png"
    OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\BNI自己紹介2_ストレスチェック_ご案内ブック_髙橋由香_v0.4.pptx"
else:
    BG = None
    OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\ストレスチェック\営業資料\ストレスチェック_ご案内ブック_目次つき_v0.1.pptx"
CARD_IMG = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\髙橋由香_組織力UP個性伸ばし方カード_おもて.png"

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


PAGES = []  # (title, slide)


def background(s):
    if BG:
        s.shapes.add_picture(BG, 0, 0, prs.slide_width, prs.slide_height)
    else:
        box(s, 0, 7.38, 13.333, 0.12, RED)


def base(title, sub):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    background(s)
    text(s, 0.6, 0.3, 10.9, 0.6, title, size=26 if len(title) < 30 else 22, color=RED, bold=True)
    b = box(s, 11.75, 0.38, 0.98, 0.42, WHITE, line=RED)
    tf = b.text_frame
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "≡ 目次"; r.font.name = FONT; r.font.size = Pt(12); r.font.bold = True; r.font.color.rgb = RED
    b.click_action.target_slide = MENU
    PAGES.append((title, s))
    ln = s.shapes.add_connector(1, Inches(0.6), Inches(0.98), Inches(12.73), Inches(0.98))
    ln.line.color.rgb = RED
    ln.line.width = Pt(1.5)
    text(s, 0.6, 1.05, 12.1, 0.4, sub, size=13, color=GRAY, bold=True)
    text(s, 2.2, 7.0, 8.8, 0.3, FOOT, size=10, color=GRAY, align=PP_ALIGN.CENTER)
    return s


# ---------- 目次（中身は最後に入れる） ----------
MENU = prs.slides.add_slide(prs.slide_layouts[6])

# ---------- 1枚目：できること全部 ----------
s = base("ストレスチェックアプリでできること（全部）",
         "法律で決まった57問はそのまま。変わるのは「受けたあと」と「担当者の手間」です。")

cols = [
    ("① 受ける前（準備）", [
        "申込みフォームと料金プランナー（年間費用がその場で出る）",
        "担当の先生がつく・会社専用のログインURL",
        "実施者・担当者の資格と、見える範囲を設定（人事権のある人は担当になれない）",
        "準備の台帳20章：順番どおり進めれば法律に沿って迷わずできる",
        "対象者の判定・規程・案内文",
        "名簿は人事情報から自動",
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
        "部署ごと・個人ごとに配信",
        "回収・未回答の確認が自動",
        "まだの人への声かけ用リストが出る",
        "お知らせ・メッセージで会社や社員と連絡（名前入り・添付OK）",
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


def card(slide, x, y, w, h, head, items, size=12):
    label(slide, x, y, w, 0.38, head, size=12)
    box(slide, x, y + 0.38, w, h - 0.38, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(slide, x + 0.1, y + 0.45, w - 0.2, h - 0.5, ["・" + t for t in items], size=size, spacing=1.1)


def four_cards(slide, cards, size=12):
    # 2×2（左上・右上・左下・右下）
    W, H, gx, gy = 5.99, 2.5, 0.15, 0.12
    pos = [(0.6, 1.55), (0.6 + W + gx, 1.55), (0.6, 1.55 + H + gy), (0.6 + W + gx, 1.55 + H + gy)]
    for (x, y), (head, items) in zip(pos, cards):
        card(slide, x, y, W, H, head, items, size=size)


# ---------- 2枚目：① 受ける前 ----------
s = base("① 受ける前：申込み・契約・準備",
         "はじめての担当者でも、アプリの順番どおりに進めれば、法律に沿って準備できます。")
four_cards(s, [
    ("申込み・料金（ホームページから）", [
        "仮申込フォーム：会社名・担当者・メール・電話だけ。ログイン不要、すぐ自動返信",
        "料金プランナー：人数とプランを選ぶと年間費用がその場で出る（メールの6桁コードで確認）",
        "そのまま本申込み（利用規約に同意）",
    ]),
    ("契約・担当の先生", [
        "契約企業として登録（プラン・保健室の併用・契約期間）",
        "会社ごとに担当の先生（運営担当）がつく",
        "会社専用のログインURLを発行してご案内",
        "会社の画面に「お問い合わせ先＝担当の先生」が出る",
    ]),
    ("会社側の役割と、見える範囲", [
        "実施者・実施事務の資格を、会社の担当者に付ける",
        "人事権のある人は実施者・実施事務になれない（法律どおり。両方付けるとエラーで止まる）",
        "見える範囲を「全社／自分の部署だけ」で決められる",
        "個人の回答を見てよいかどうかも決められる（見ない設定なら状況だけ）",
    ]),
    ("準備の台帳（20章・次のページ）", [
        "やることを章ごとに順番どおり進める",
        "対象者は雇用形態ではなく、契約期間と労働時間で判定",
        "実施規程・社員への案内文はひな形から作れる",
        "事前ヒアリングと台帳の中身は、会社の担当者も見られる",
    ]),
], size=14)

# ---------- 3枚目：準備の台帳 20章 ----------
s = base("実施準備・運用確認台帳（全20章）",
         "ストレスチェックの1年分を、準備から次の年の計画まで20の章で順番に進めます。")
chapters = [
    "用語・役割の確認（用語集つき）", "企業情報", "導入目的・基本方針・実施目的", "担当者・実施体制",
    "衛生委員会などでの話し合い", "実施規程", "受検対象者の確定", "アプリ準備・社員名簿の登録",
    "社員への事前案内", "ストレスチェック実施", "結果通知の確認", "高ストレス者への案内・希望確認",
    "医師面接・医療機関の受診支援", "保健室面談", "集団分析", "職場環境改善",
    "会社への報告・改善方針の決定", "行政（労基署）への報告", "情報の保存", "年度の評価・次の年の計画",
]
hokenshitsu = {11, 12, 13}
cw2, ch2, gx2, gy2 = 2.96, 0.86, 0.093, 0.1
for i, t in enumerate(chapters):
    col, row = i % 4, i // 4
    x = 0.6 + col * (cw2 + gx2)
    y = 1.55 + row * (ch2 + gy2)
    fill = PINK if i in hokenshitsu else LIGHT
    box(slide=s, x=x, y=y, w=cw2, h=ch2, fill=fill, line=RGBColor(0xDD, 0xDD, 0xDD))
    num = box(s, x, y, 0.55, ch2, RED if i not in hokenshitsu else GRAY)
    tf = num.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = f"{i:02d}"; r.font.name = FONT; r.font.size = Pt(15); r.font.bold = True; r.font.color.rgb = WHITE
    text(s, x + 0.6, y, cw2 - 0.65, ch2, t, size=12.5, bold=True, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 6.4, 12.1, 0.4,
     "ピンクの章（11〜13）は保健室が受け持つ章で、会社の画面には出ません。章ごとに開け閉めでき、入力した内容は会社の担当者も見られます。",
     size=11, color=GRAY)

# ---------- 4枚目：② 実施中 ----------
s = base("② 実施中：配信・受検・連絡",
         "配る・集める・声をかける・連絡する。担当者の手間がいちばんかかる所を、アプリが引き受けます。")
four_cards(s, [
    ("配信", [
        "会社と実施期間を選んで、受検の案内を配る",
        "部署の一覧から、部署ごと・個人ごとに選べる",
        "配信できるのは実施者・実施事務の資格がある人だけ（法律どおり）",
        "会社の担当者も、資格があれば自社分を配信できる",
    ]),
    ("社員が受ける画面", [
        "自分あての受検が一覧で並ぶ。スマホで回答できる",
        "期限を過ぎたものは受けられない",
        "法律で決まった57問（会社によって＋23問・SPQ・毎月のチェック）",
        "回答してすぐは結果が出ない。実施者が確認してから本人に届く",
    ]),
    ("お知らせ・メッセージ", [
        "お知らせ：契約している全社へ一斉に掲示（添付OK・下書き保存OK）",
        "メッセージ：会社全体・部署・個人を選んで送れる",
        "一人ひとりの会社名・部署名・名前を自動で差し込める",
        "リンクや添付（PDF・画像・Word・Excel、20MBまで）",
        "社員・担当者から返信や相談ができる（未読の表示つき）。よく使う文面はテンプレートに",
    ]),
    ("会社担当者の管理画面", [
        "今回の配信・回答の状況",
        "部署・社員の一覧と、これまでの受検の記録",
        "だれがまだかが分かる（声かけ用）",
        "お問い合わせ先（担当の先生）がいつでも見える",
    ]),
], size=14)

# ---------- 毎週・毎月届くチェック ----------
s = base("年1回だけじゃない：毎週・毎月届くチェック",
         "年1回の「点」ではなく、毎週・毎月の「線」で、辞める前・倒れる前の変化に気づきます。")
card(s, 0.6, 1.55, 5.99, 3.55, "毎週：体調チェック", [
    "毎週決まった時刻に、アプリから自動で届く",
    "見るのは：今日の体調・睡眠・いつもと違う症状・今日ふつうに働けそうか（体温は答えたい人だけ）",
    "熱や体調不良のときは、本人に「上司の方へ一報を」と画面ですすめる",
    "出勤するかどうかは本人が判断して、自分で上司へ連絡（保健室が代わりに伝えることはしない）",
    "眠れない日が続くなど、気になる答えは保健室に届く",
], size=14)
card(s, 6.74, 1.55, 5.99, 3.55, "毎月：はたらく前向きさチェック（7問）", [
    "毎月はじめに、アプリから自動で届く",
    "見るのは：仕事のやりがい・熱意・活力、会社の方向との重なり、貢献したい気持ち、これからも働きたい気持ち",
    "厚生労働省の「ワークエンゲージメント」の考え方がもと",
    "続けて下がっている人・気になる答えの人は保健室に届き、保健室から本人へ連絡",
    "会社には名前を出さない傾向をお伝えし、個人は本人の同意をとってから",
], size=14)
box(s, 0.6, 5.25, 12.13, 1.2, PINK)
text(s, 0.8, 5.3, 11.8, 1.1, [
    "・届く項目は、会社に合わせて変えられます（カスタマイズできます）",
    "・半年ごとに、ストレスチェックとホルモン・栄養のバランスチェックを交互に行うこともできます",
    "・回答は保健室だけが見ます。会社に知られないから、本音で答えられます",
], size=12.5, spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 5枚目：③ 受けたあと ----------
s = base("③ 受けたあと：結果・保健室・集団分析・1年のしめくくり",
         "ストレスチェックは、受けたあとからが本番です。")
four_cards(s, [
    ("結果の確定", [
        "自動で採点 →「候補」→ 実施者が確認 →「確定」",
        "確定するまでは本人にも会社にも見えない（高ストレスの判定も）",
        "確定したら、本人が「自分の結果」で見られる",
        "採点の動きを、保存せずにためせる画面つき（プレビュー採点）",
    ]),
    ("高ストレスの人へ（保健室）", [
        "保健室から案内し、面接の希望を確かめる",
        "医師の面接・医療機関の受診を手伝う",
        "保健室で面談・相談",
        "毎月の変化を追い、気になるときは本人の同意をとって会社へお知らせ",
    ]),
    ("集団分析", [
        "部署ごと・会社全体で集計",
        "10人未満の集団は表示しない（個人が分からないように）",
        "安全衛生委員会に出せる報告書をPDFで出力",
        "全国平均との比較・仕事のストレス判定図・本来の力の損失率",
    ]),
    ("1年のしめくくり", [
        "職場環境の改善を考える",
        "会社へ報告し、改善の方針を決める",
        "労基署への報告",
        "記録を法律どおり5年保存",
        "1年をふり返って、次の年の計画へ",
    ]),
], size=14)

# ---------- 社員教育 ----------
s = base("社員教育：結果を「動き」に変える",
         "チェックして終わりにしないために、1年を通して社員・管理職・経営者それぞれに働きかけます。")
four_cards(s, [
    ("導入のとき：社員説明会", [
        "なぜやるのか（会社が社員の健康を大事にしている、というメッセージ）",
        "結果は会社に見られないこと",
        "毎週・毎月のチェックの答え方",
        "体調が悪い日は、自分で判断して自分で上司へ連絡する",
    ]),
    ("社員向け：セルフケア", [
        "自分のストレスのサインに気づく",
        "眠り・食事・体調の整え方",
        "つらいときの相談の仕方（保健室・上司・外の窓口）",
        "毎月の保健室だよりで、季節に合わせた健康の話",
    ]),
    ("管理職向け：ラインケア", [
        "「いつもと違う」部下に気づく",
        "声のかけ方・話の聴き方",
        "保健室や医師へのつなぎ方",
        "部下が言い出しやすい職場づくり",
    ]),
    ("経営者・職場全体へ", [
        "集団分析の結果をもとに、職場の改善を一緒に考える",
        "朝礼などで社長から伝えてほしい言葉（例：「休む判断も仕事のうち」）",
        "1年をふり返って、次の年に何をするか決める",
        "健康経営の取り組みとして形にする",
    ]),
], size=14)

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

# ---------- まずはお試し ----------
s = base("まずは体験してみませんか（お試しストレスチェック）",
         "導入を決める前に、社長・ご担当者ご自身が、社員と同じ画面で受けてみられます。")
card(s, 0.6, 1.55, 5.99, 3.6, "体験できること", [
    "法律で決まった57問のストレスチェック",
    "くわしく見る追加の設問",
    "毎週の体調チェック（体調・睡眠・症状）",
    "受けたあと、結果がどう届くか",
    "スマホでも、パソコンでも",
], size=13)
card(s, 6.74, 1.55, 5.99, 3.6, "体験の流れ", [
    "髙橋から体験用のご案内（URL）をお送りします",
    "社長・ご担当者が、ご自身で受けてみる",
    "結果の見方を、髙橋がご説明",
    "「うちの会社ならどう使うか」を一緒に考える",
    "※ 体験用のページは公開していません。ご紹介いただいた方へ直接ご案内します",
], size=13)
box(s, 0.6, 5.35, 12.13, 1.1, PINK)
text(s, 0.8, 5.4, 11.8, 1.0, [
    "ご紹介のお願い：「ストレスチェック、やってるけど活かせていない」「若い人がすぐ辞める」",
    "「休みがちな社員がいる」という社長がいたら、お試し体験からつないでください。",
], size=14, bold=True, color=RED, spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 心身バランスチェック ----------
s = base("心身バランスチェック（ホルモン・栄養も見る問診票）",
         "ストレスだけでは見えない「体が出しているサイン」を、予防医学の考え方で見ます。")
four_cards(s, [
    ("見るもの（9つの分野）", [
        "心の状態",
        "ホルモン（副腎・甲状腺・女性ホルモン）",
        "胃腸・代謝・栄養",
        "体にたまる負担（毒素・感染など）",
        "分野ごとに点数で見えるので、どこが弱っているかが分かる",
    ]),
    ("受け方", [
        "スマホで回答",
        "はじめに同意の画面がある",
        "回答を見るのは保健室（実施者）だけ",
        "会社には個人の結果を出さない",
    ]),
    ("受けたあと", [
        "看護師が読みとき、面談で本人と一緒に確かめる",
        "病気の診断はしない。必要なときは医療につなぐ",
        "つらい気持ちの答えがあったときは、保健室にすぐ知らせが届き、本人には相談先を案内（会社へ自動では伝えない）",
    ]),
    ("ストレスチェックと組み合わせる", [
        "プレミアムプランでは、年2回目をこのチェックにできる",
        "半年ごとに、ストレスチェックと交互に行うこともできる",
        "心（ストレス）と体（ホルモン・栄養）の両方から見られる",
    ]),
], size=14)

# ---------- プロファイリング ----------
s = base("プロファイリング：組織力UP 個性伸ばし方カード",
         "生まれ持った性質を1枚で見える形に。社員を「評価」ではなく「生かし方」で見るためのカードです。")
card(s, 0.6, 1.55, 5.6, 5.0, "カードで分かること・使い方", [
    "ライフプロファイリングで、生まれ持った性質を読む",
    "パワーカラー・心のエンジン・利き脳（4つのタイプ）・動き出し方・伝わり方・心のテンポを1枚に",
    "社員全員分を作れる",
    "上司が「この人にはこう伝えると届く」と分かる",
    "配置・チームづくり・採用の話し合いに",
    "面談で、本人の強みを返す材料に",
    "評価や人事の判断には使いません",
], size=14)
pic_w = 6.4
s.shapes.add_picture(CARD_IMG, Inches(6.35), Inches(1.75), width=Inches(pic_w))
text(s, 6.35, 1.75 + pic_w * 1088 / 1800 + 0.08, pic_w, 0.35, "見本：髙橋由香のカード（おもて）",
     size=11, color=GRAY, align=PP_ALIGN.CENTER)

# ---------- ご案内リンク集 ----------
s = base("ご案内リンク集",
         "その場でお見せできるページです。文字を押すと開きます（スライドショーのとき）。")
links = [
    ("企業のオンライン保健室 ホームページ", "https://kokorocare.business/"),
    ("ストレスチェックの紹介ページ", "https://st.kokorocare.business/"),
    ("料金プランナー（人数とプランで年間費用がその場で出る）", "https://sc.kokorocare.business/planner"),
    ("仮申込み・お問い合わせ", "https://apply.kokorocare.business/apply"),
    ("お試し体験版（ご紹介いただいた方に直接ご案内）", None),
]
for i, (name, url) in enumerate(links):
    y = 1.6 + i * 0.85
    b = box(s, 0.6, y, 12.13, 0.72, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(s, 0.8, y + 0.04, 6.4, 0.64, name, size=15, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    tb = text(s, 7.2, y + 0.04, 5.4, 0.64, url or "（URL確認中）", size=14,
              color=RED if url else GRAY, anchor=MSO_ANCHOR.MIDDLE)
    if url:
        tb.text_frame.paragraphs[0].runs[0].hyperlink.address = url
text(s, 0.6, 5.95, 12.1, 0.5, "お問い合わせ：企業のオンライン保健室　髙橋 由香　TEL 042-306-6630　／　info@kokorocare.business",
     size=13, color=DARK, bold=True)

# ---------- 目次の中身 ----------
background(MENU)
text(MENU, 0.6, 0.3, 12.1, 0.6, "ご案内ブック 目次｜ストレスチェックと企業のオンライン保健室", size=24, color=RED, bold=True)
ln = MENU.shapes.add_connector(1, Inches(0.6), Inches(0.98), Inches(12.73), Inches(0.98))
ln.line.color.rgb = RED
ln.line.width = Pt(1.5)
text(MENU, 0.6, 1.05, 12.1, 0.4, "見たいページを押すと、そのページへ飛びます。どのページも右上の「≡ 目次」でここに戻れます。",
     size=13, color=GRAY, bold=True)
text(MENU, 2.2, 7.0, 8.8, 0.3, FOOT, size=10, color=GRAY, align=PP_ALIGN.CENTER)


def find(prefix):
    for t, sl in PAGES:
        if t.startswith(prefix):
            return sl
    raise KeyError(prefix)


groups = [
    ("まず全体", [("できること全部", "ストレスチェックアプリでできること")]),
    ("流れで見る", [("① 受ける前", "① 受ける前"), ("準備の台帳 20章", "実施準備"), ("② 実施中", "② 実施中"),
                ("毎週・毎月のチェック", "年1回だけじゃない"), ("③ 受けたあと", "③ 受けたあと")]),
    ("一緒に使える", [("心身バランスチェック", "心身バランスチェック"), ("プロファイリング", "プロファイリング"),
                  ("社員教育", "社員教育")]),
    ("安心・お金", [("会社に届く・届かない", "会社に届くもの"), ("プランと料金", "3つのプラン")]),
    ("次の一歩", [("お試し体験", "まずは体験"), ("ご案内リンク集", "ご案内リンク集")]),
]
bw, bg_, rh, rg = 1.98, 0.07, 0.85, 0.15
for gi, (gname, items) in enumerate(groups):
    y = 1.6 + gi * (rh + rg)
    g = box(MENU, 0.6, y, 1.7, rh, GRAY)
    tf = g.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = gname; r.font.name = FONT; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = WHITE
    for bi, (lab, prefix) in enumerate(items):
        x = 2.4 + bi * (bw + bg_)
        btn = box(MENU, x, y, bw, rh, RED)
        tf = btn.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.05)
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = lab; r.font.name = FONT; r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = WHITE
        btn.click_action.target_slide = find(prefix)

prs.save(OUT)
print(OUT)







