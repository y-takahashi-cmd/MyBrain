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
    OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\BNI自己紹介2_髙橋由香_ご案内ブック_v0.5.pptx"
else:
    BG = None
    OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\共通資料\髙橋由香_ご案内ブック_v0.2.pptx"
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


FOOTS = {
    "top": "髙橋 由香（看護師／ストレスチェック実施者）",
    "corp": FOOT,
    "ind": "海音〜心体の調律〜　髙橋 由香",
    "sch": "ラボラトーリオ・リナシータ 心体調律講座　髙橋 由香",
}
SEC = "corp"


def navbtn(s, x, w, label_text, target):
    b = box(s, x, 0.38, w, 0.42, WHITE, line=RED)
    tf = b.text_frame
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label_text; r.font.name = FONT; r.font.size = Pt(12); r.font.bold = True; r.font.color.rgb = RED
    b.click_action.target_slide = target


def base(title, sub):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    background(s)
    text(s, 0.6, 0.3, 9.9, 0.6, title, size=26 if len(title) < 27 else 21, color=RED, bold=True)
    if SEC != "top":
        navbtn(s, 10.65, 0.98, "≡ 目次", MENUS[SEC])
    navbtn(s, 11.75, 0.98, "⌂ はじめ", MENUS["top"])
    PAGES.append((title, s))
    ln = s.shapes.add_connector(1, Inches(0.6), Inches(0.98), Inches(12.73), Inches(0.98))
    ln.line.color.rgb = RED
    ln.line.width = Pt(1.5)
    text(s, 0.6, 1.05, 12.1, 0.4, sub, size=13, color=GRAY, bold=True)
    text(s, 2.2, 7.0, 8.8, 0.3, FOOTS[SEC], size=10, color=GRAY, align=PP_ALIGN.CENTER)
    return s


# ---------- 目次（中身は最後に入れる）：はじめ＋3つの入口 ----------
MENUS = {k: prs.slides.add_slide(prs.slide_layouts[6]) for k in ("top", "corp", "ind", "sch")}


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


# ================= 会社の方へ =================
# ---------- 企業のオンライン保健室とは ----------
s = base("企業のオンライン保健室とは",
         "経営者のための保健室です。「病院に行くほどではないけれど、なんだか調子がよくない」社員の相談窓口を、会社の外につくります。")
card(s, 0.6, 1.55, 5.99, 2.5, "こんなこと、ありませんか？", [
    "若い社員が、ある日突然辞めてしまう",
    "元気がない社員がいるが、どう声をかけたらいいか分からない",
    "社員の本音や体調が、社長まで届いてこない",
    "社員の健康のことまで、手が回らない",
], size=14)
card(s, 6.74, 1.55, 5.99, 2.5, "保健室がすること", [
    "① 問診票（心身バランスチェック）：体と心の状態を数字で見える化",
    "② プロファイリング：一人ひとりの持ち味・伝わり方を知る",
    "③ 個別面談：看護師がオンラインでじっくり話を聴く",
    "④ 社長への報告会：組織の傾向と関わり方のヒントを報告",
], size=14)
card(s, 0.6, 4.17, 12.13, 2.35, "会社にとって、ここが良いところです", [
    "辞める前・休む前に気づける：小さな不調のうちに相談につながり、気になる変化は早めに会社へお知らせ",
    "社長が判断しやすくなる：社員の体調や本音の傾向を、配置や声かけを考える材料としてお渡し",
    "一人ひとりの伸ばし方が分かる：その人に合った伝え方・任せ方が分かり、マネジメントの負担が軽くなる",
    "個人の相談内容は守秘。会社には、本人の了解の範囲・個人が分からない形でお伝えします",
], size=14)

# ---------- 大切にしていること ----------
s = base("保健室が大切にしていること",
         "守りたいのは「会社」ではなく、「人」と「組織」の未来です。")
card(s, 0.6, 1.55, 5.99, 4.95, "考え方", [
    "社員を評価しません。理解します",
    "できていない所ではなく、力を発揮できる条件を探します",
    "今だけでなく、過去から今までの変化と、これからの可能性を見ます",
    "会社にも社員にも偏りません",
    "診断や治療はしません。必要な方は医療機関へおつなぎします",
    "保健室を頼り先にしすぎない。社員が自分で動けるように支えます",
], size=15)
card(s, 6.74, 1.55, 5.99, 4.95, "期待される変化", [
    "社員：メンタルの安定とストレスの軽減",
    "社員：仕事への主体性が上がる",
    "社員：習慣や行動が変わり始める",
    "職場：相互理解と、共通の言葉があるコミュニケーション",
    "職場：チームワークの向上",
    "会社：マネジメントの負担が減る",
    "会社：離職のサインに早く気づける",
    "会社：安定して成果が出る組織へ",
], size=15)

# ---------- 事例 ----------
s = base("こんな変化がありました（事例）",
         "会社名・お名前は伏せています。始まりは、ある社長さんからの一本の相談でした。")
cases = [
    ("社長の相談", "「会社に来られなくなった社員を見てほしい」", "話を重ねるうちに、また出勤できるように"),
    ("社長の相談", "「右腕が辞めると言っている」", "本人が本当の気持ちに気づき、会社に残って改革へ。残業を減らしながら売上を保てた"),
    ("税理士事務所", "学業と仕事を両立する社員", "その人に合った仕事の仕方を、本人と事務所で見つけた"),
    ("動画制作会社", "完全リモートの社員の落ち込み", "本当の原因が分かり、改善へ"),
    ("システム会社", "「私、社長に嫌われてますから」", "思い込みから抜け出し、前を向けるように"),
    ("自動車整備会社", "No.2と経営方針が合わない", "実は「利益の計算の仕方」の違いだったと分かった"),
]
for i, (who, before, after) in enumerate(cases):
    col, row = i % 2, i // 2
    x = 0.6 + col * 6.14
    y = 1.55 + row * 1.65
    box(s, x, y, 5.99, 1.53, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    lb = box(s, x, y, 1.55, 1.53, RED)
    tf = lb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = who; r.font.name = FONT; r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = WHITE
    text(s, x + 1.65, y + 0.1, 4.25, 1.35, [before, "→ " + after], size=14, spacing=1.15,
         anchor=MSO_ANCHOR.MIDDLE)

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

# ================= ご自身のために（個人の方へ） =================
SEC = "ind"
s = base("ご自身のために：メニュー一覧",
         "海音〜心体の調律〜　心と体とエネルギーを整え、望む人生へのあと押しをします。")
menu_rows = [
    ("頭の整理 壁打ちセッション", "60分", "10,000円", "考えがまとまらないとき。話しながら頭の中を整理します"),
    ("希望を叶える あと押しセッション", "最大120分", "60,000円", "希望を聴いて、それが叶うようにエネルギーを整えます"),
    ("ライフプロファイリング", "60〜120分", "18,000〜75,000円", "生まれ持った性質を読み解きます。個別解説・AI画像つき"),
    ("個別伴走セッション", "120分／月", "30,000円／月", "毎月の伴走で、人生を動かしていきます"),
    ("テーマ別 単発セッション", "90〜120分", "30,000円目安", "お金のブロック・胸の奥の痛みをほどく など"),
    ("タマラ ファーストアクティベーション準備", "", "300,000円", "合う方にご案内しています"),
]
hdr = ["メニュー", "時間", "料金", "こんな方に"]
tbl = s.shapes.add_table(len(menu_rows) + 1, 4, Inches(0.6), Inches(1.55), Inches(12.13), Inches(4.6)).table
for i, w in enumerate([3.7, 1.3, 2.0, 5.13]):
    tbl.columns[i].width = Inches(w)
for ri, row in enumerate([hdr] + menu_rows):
    tbl.rows[ri].height = Inches(0.5 if ri == 0 else 0.68)
    for ci, val in enumerate(row):
        c = tbl.cell(ri, ci)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = c.margin_right = Inches(0.08)
        c.fill.solid()
        c.fill.fore_color.rgb = RED if ri == 0 else (WHITE if ri % 2 else LIGHT)
        tf = c.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT if ci in (0, 3) else PP_ALIGN.CENTER
        r = p.add_run(); r.text = val; r.font.name = FONT
        r.font.size = Pt(14 if ri == 0 else (14 if ci == 0 else 13))
        r.font.bold = ri == 0 or ci in (0, 2)
        r.font.color.rgb = WHITE if ri == 0 else (RED if ci == 2 else DARK)
text(s, 0.6, 6.3, 12.1, 0.45, "どれが合うか分からない方は、まず壁打ちセッションか個別のご相談から。金額はすべて税別です。",
     size=13, color=GRAY, bold=True)

s = base("はじめての方の流れ",
         "いきなり大きなセッションではなく、ご自身を知るところから、一歩ずつ。")
steps = [
    ("1", "知る", "ライフプロファイリング", "生まれ持った性質・強みを知る。強みを表したAI画像つき"),
    ("2", "整える", "壁打ち・あと押しセッション", "頭を整理し、希望が叶うようにエネルギーを整える"),
    ("3", "続ける", "個別伴走セッション", "毎月の伴走で、動いた結果をふり返り、次の一歩を決める"),
]
for i, (n, k, name, desc) in enumerate(steps):
    x = 0.6 + i * 4.11
    box(s, x, 1.6, 3.9, 4.3, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 1.45), Inches(1.85), Inches(1.0), Inches(1.0))
    circ.fill.solid(); circ.fill.fore_color.rgb = RED; circ.line.fill.background()
    tf = circ.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = n; r.font.name = FONT; r.font.size = Pt(28); r.font.bold = True; r.font.color.rgb = WHITE
    text(s, x + 0.15, 3.0, 3.6, 0.5, k, size=22, bold=True, color=RED, align=PP_ALIGN.CENTER)
    text(s, x + 0.15, 3.6, 3.6, 0.5, name, size=16, bold=True, align=PP_ALIGN.CENTER)
    text(s, x + 0.25, 4.25, 3.4, 1.5, desc, size=14, align=PP_ALIGN.CENTER, spacing=1.2)
text(s, 0.6, 6.1, 12.1, 0.5, "テーマが決まっている方は、テーマ別の単発セッション（お金のブロックなど）からでも始められます。",
     size=13, color=GRAY, bold=True)

s = base("お客様の声（個人セッション）",
         "ご本人の感想です。感じ方には個人差があり、同じ変化をお約束するものではありません。")
voices = [
    ("A.N.様（お金のブロック 単発セッション）", "お悩みの強さ 7 → 1週間後 2", [
        "自分軸がしっかりできた感じで、ぶれにくくなりました。",
        "マイナスのできごとに引きずられなくなり、人と自分の境界線をしっかり引けるようになりました。金額を伝えることにも迷いがなくなりました。",
        "自己否定に悩んでいる方におすすめしたいです。",
    ]),
    ("八神光希さん", "お悩みの強さ 8 → 2", [
        "いくつもセッションやワークを受けてきて、思い描く未来も結論もいつも同じでした。",
        "今回は「本当にそうなる」と疑いなく思えて、心の奥でずっと消えなかった重いエネルギーが無くなった感じがします。",
        "いつもは翌日には元に戻ってしまうのに、1週間たっても気持ちが続いています。",
    ]),
]
for i, (who, score, lines) in enumerate(voices):
    x = 0.6 + i * 6.14
    label(s, x, 1.55, 5.99, 0.42, who, size=13)
    box(s, x, 1.97, 5.99, 4.55, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(s, x + 0.15, 2.07, 5.7, 0.45, score, size=15, bold=True, color=RED)
    text(s, x + 0.15, 2.6, 5.7, 3.8, lines, size=14, spacing=1.3)

# ================= 自分でもやりたい方へ（養成講座） =================
SEC = "sch"
s = base("保健室を、あなたの仕事に",
         "ラボラトーリオ・リナシータ 心体調律講座（企業のオンライン保健室 養成講座）")
card(s, 0.6, 1.55, 5.99, 2.5, "こんな方へ", [
    "看護師・保健師・カウンセラーなど、人を支える仕事をしている方",
    "資格や経験を、会社や働く人のために生かしたい方",
    "企業のオンライン保健室を、自分の地域で担いたい方",
], size=14)
card(s, 6.74, 1.55, 5.99, 2.5, "なぜ今か", [
    "2028年4月から、50人未満の会社もストレスチェックが義務に",
    "受けたあとを支える人が足りない",
    "小さな会社ほど、社内に相談できる人がいない",
], size=14)
card(s, 0.6, 4.17, 12.13, 2.35, "5つのアプローチを、ひとつの技術に", [
    "体（予防医学・問診票の読み方・食事・睡眠・運動）　／　心（言葉治療カウンセリング・NLP・思い込みの書き換え）",
    "脳科学（人が行動するしくみ）　／　エネルギー（タマラ）　／　コーチング（アートシフトコーチング）",
    "＋ 自分を知る（ライフプロファイリング）、アプリ・AIの使い方、集客・契約・料金の伝え方まで",
], size=14)

s = base("講座の内容（カリキュラム）",
         "1か月2回の講座で、知っているから「できている」へ。初級・中級・上級の積み上げ式です。")
curri = [
    ("1か月目", "土台と安全", "講座の目的・聴く姿勢／日本の現状と法改正／自己分析（ライフプロファイリング）／予防医学入門・問診票の読み方（全分野）／食事・睡眠・ストレス・運動"),
    ("2か月目", "心と脳", "スピリチュアルの全体像と自分の立ち位置／脳科学と人の行動／思い込みの書き換え／ChatGPT・保健室アプリの使い方"),
    ("3か月目", "セッションをつくる", "言葉治療カウンセリング・NLP／AI活用／セッションの組み立て方／自己ブランディング・集客・契約・料金の伝え方"),
    ("4〜6か月目", "コーチング", "アートシフトコーチング（7〜12回目）"),
]
for i, (m, theme, body) in enumerate(curri):
    y = 1.55 + i * 1.22
    lb = box(s, 0.6, y, 2.4, 1.1, RED)
    tf = lb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = m; r.font.name = FONT; r.font.size = Pt(16); r.font.bold = True; r.font.color.rgb = WHITE
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run(); r2.text = theme; r2.font.name = FONT; r2.font.size = Pt(12); r2.font.bold = True; r2.font.color.rgb = WHITE
    box(s, 3.05, y, 9.68, 1.1, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(s, 3.2, y + 0.05, 9.4, 1.0, body, size=14, anchor=MSO_ANCHOR.MIDDLE, spacing=1.15)
text(s, 0.6, 6.45, 12.1, 0.4, "料金・日程はお問い合わせください。", size=13, color=GRAY, bold=True)

s = base("受講している人・受講したあと",
         "学んだ人が、それぞれの地域・分野で保健室を担っていきます。")
card(s, 0.6, 1.55, 5.99, 4.95, "いま受講している方（上級コース）", [
    "看護師・保健師",
    "産業カウンセラー・NPO法人の理事長",
], size=15)
card(s, 6.74, 1.55, 5.99, 4.95, "受講したあとにできること", [
    "企業のオンライン保健室の担い手として、会社の面談・相談を受け持つ",
    "問診票・プロファイリングを使った個人セッション",
    "自分の強みを生かしたセッションをつくる",
], size=15)

# ================= 共通 =================
SEC = "top"
s = base("髙橋由香について",
         "看護師として命と向き合ってきた経験から、「出勤できなくなる前に」支える保健室をつくりました。")
card(s, 0.6, 1.55, 5.99, 4.95, "経歴・資格", [
    "看護師として20年以上、患者さんやご家族と関わってきた",
    "ストレスチェック実施者（厚生労働大臣が定める研修 修了）",
    "予防医学・NLP心理学・プロファイリング・コーチング・言葉治療カウンセリングを統合した「海音式メソッド」",
    "非常勤講師の経験",
    "北海道札幌市在住",
], size=15)
card(s, 6.74, 1.55, 5.99, 4.95, "この仕事をしている理由", [
    "私自身、がんで余命1年の宣告を受けた経験がある",
    "これまでに何度も死にかけてきた。だからこそ「体が資本」を誰より知っている",
    "社員が元気になれば、会社が元気になる。会社が元気になれば、家族も元気になる",
    "日本中の働く人が、心も体もイキイキと働き続けられる社会をつくりたい",
], size=15)

# ---------- ご案内リンク集 ----------
s = base("ご案内リンク集",
         "その場でお見せできるページです。文字を押すと開きます（スライドショーのとき）。")
links = [
    ("企業のオンライン保健室 ホームページ", "https://kokorocare.business/"),
    ("ストレスチェックの紹介ページ", "https://st.kokorocare.business/"),
    ("料金プランナー（人数とプランで年間費用がその場で出る）", "https://sc.kokorocare.business/planner"),
    ("仮申込み・お問い合わせ", "https://apply.kokorocare.business/apply"),
    ("お試し体験版（ご紹介いただいた方に直接ご案内）", None),
    ("海音〜心体の調律〜（個人セッション）", "https://healing-kanon.com/"),
]
for i, (name, url) in enumerate(links):
    y = 1.55 + i * 0.76
    b = box(s, 0.6, y, 12.13, 0.66, LIGHT, line=RGBColor(0xDD, 0xDD, 0xDD))
    text(s, 0.8, y + 0.01, 6.4, 0.64, name, size=15, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    tb = text(s, 7.2, y + 0.01, 5.4, 0.64, url or "（URL確認中）", size=14,
              color=RED if url else GRAY, anchor=MSO_ANCHOR.MIDDLE)
    if url:
        tb.text_frame.paragraphs[0].runs[0].hyperlink.address = url
text(s, 0.6, 6.25, 12.1, 0.5, "お問い合わせ：企業のオンライン保健室　髙橋 由香　TEL 042-306-6630　／　info@kokorocare.business",
     size=13, color=DARK, bold=True)

# ---------- 目次の中身 ----------
def find(prefix):
    for t, sl in PAGES:
        if t.startswith(prefix):
            return sl
    raise KeyError(prefix)


def menu_frame(m, title, sub, foot, back=True):
    background(m)
    text(m, 0.6, 0.3, 9.9, 0.6, title, size=24, color=RED, bold=True)
    if back:
        navbtn(m, 11.75, 0.98, "⌂ はじめ", MENUS["top"])
    ln = m.shapes.add_connector(1, Inches(0.6), Inches(0.98), Inches(12.73), Inches(0.98))
    ln.line.color.rgb = RED
    ln.line.width = Pt(1.5)
    text(m, 0.6, 1.05, 12.1, 0.4, sub, size=13, color=GRAY, bold=True)
    text(m, 2.2, 7.0, 8.8, 0.3, foot, size=10, color=GRAY, align=PP_ALIGN.CENTER)


def button(m, x, y, w, h, lab, target, fill=RED, size=13):
    btn = box(m, x, y, w, h, fill)
    tf = btn.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.05)
    lines = lab.split("\n")
    for li, ln_ in enumerate(lines):
        p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = ln_; r.font.name = FONT; r.font.bold = True; r.font.color.rgb = WHITE
        r.font.size = Pt(size if li == 0 else max(size - 6, 11))
    btn.click_action.target_slide = target
    return btn


def group_menu(m, groups):
    bw, bg_, rh, rg = 1.98, 0.07, 0.8, 0.12
    for gi, (gname, items) in enumerate(groups):
        y = 1.55 + gi * (rh + rg)
        g = box(m, 0.6, y, 1.7, rh, GRAY)
        tf = g.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = gname; r.font.name = FONT; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = WHITE
        for bi, (lab, prefix) in enumerate(items):
            button(m, 2.4 + bi * (bw + bg_), y, bw, rh, lab, find(prefix))


# はじめ（3つの入口）
m = MENUS["top"]
menu_frame(m, "髙橋由香 ご案内ブック", "お話の内容に合わせて、入口を選んでください。どのページからも右上の「⌂ はじめ」でここに戻れます。",
           FOOTS["top"], back=False)
doors = [
    ("会社の方へ", "企業のオンライン保健室\nストレスチェック", "corp"),
    ("ご自身のために", "海音〜心体の調律〜\n個人セッション", "ind"),
    ("自分でもやりたい方へ", "保健室の担い手になる\n養成講座", "sch"),
]
for i, (t, d, k) in enumerate(doors):
    x = 0.6 + i * 4.11
    button(m, x, 1.65, 3.9, 3.3, t + "\n" + d, MENUS[k], size=26)
button(m, 0.6, 5.25, 5.99, 0.9, "髙橋由香について", find("髙橋由香について"), fill=GRAY, size=18)
button(m, 6.74, 5.25, 5.99, 0.9, "ご案内リンク集・お問い合わせ", find("ご案内リンク集"), fill=GRAY, size=18)

# 会社の方へ
menu_frame(MENUS["corp"], "会社の方へ｜目次", "見たいページを押すと飛びます。どのページも右上の「≡ 目次」でここに戻れます。", FOOTS["corp"])
group_menu(MENUS["corp"], [
    ("保健室", [("保健室とは", "企業のオンライン保健室とは"), ("大切にしていること", "保健室が大切に"),
              ("事例", "こんな変化"), ("髙橋由香について", "髙橋由香について")]),
    ("ストレスチェック", [("できること全部", "ストレスチェックアプリでできること"), ("① 受ける前", "① 受ける前"),
                    ("準備の台帳 20章", "実施準備"), ("② 実施中", "② 実施中"), ("③ 受けたあと", "③ 受けたあと")]),
    ("一緒に使える", [("毎週・毎月のチェック", "年1回だけじゃない"), ("心身バランスチェック", "心身バランスチェック"),
                  ("プロファイリング", "プロファイリング"), ("社員教育", "社員教育")]),
    ("安心・お金", [("会社に届く・届かない", "会社に届くもの"), ("プランと料金", "3つのプラン")]),
    ("次の一歩", [("お試し体験", "まずは体験"), ("リンク集", "ご案内リンク集")]),
])

# ご自身のために
menu_frame(MENUS["ind"], "ご自身のために｜目次", "見たいページを押すと飛びます。どのページも右上の「≡ 目次」でここに戻れます。", FOOTS["ind"])
group_menu(MENUS["ind"], [
    ("メニュー", [("メニュー一覧・料金", "ご自身のために"), ("はじめての方の流れ", "はじめての方の流れ")]),
    ("知る", [("プロファイリング", "プロファイリング")]),
    ("声", [("お客様の声", "お客様の声")]),
    ("ほか", [("髙橋由香について", "髙橋由香について"), ("リンク集", "ご案内リンク集")]),
])

# 自分でもやりたい方へ
menu_frame(MENUS["sch"], "自分でもやりたい方へ｜目次", "見たいページを押すと飛びます。どのページも右上の「≡ 目次」でここに戻れます。", FOOTS["sch"])
group_menu(MENUS["sch"], [
    ("講座", [("保健室をあなたの仕事に", "保健室を、あなたの仕事に"), ("講座の内容", "講座の内容"),
            ("受講している人", "受講している人")]),
    ("保健室を知る", [("保健室とは", "企業のオンライン保健室とは"), ("事例", "こんな変化"),
                 ("ストレスチェックでできること", "ストレスチェックアプリでできること")]),
    ("使う道具", [("心身バランスチェック", "心身バランスチェック"), ("プロファイリング", "プロファイリング")]),
    ("ほか", [("髙橋由香について", "髙橋由香について"), ("リンク集", "ご案内リンク集")]),
])

prs.save(OUT)
print(OUT)

