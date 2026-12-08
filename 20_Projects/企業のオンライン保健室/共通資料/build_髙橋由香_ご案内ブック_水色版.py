# 髙橋由香 ご案内ブック（保健室の水色版・図入り・BNIとは別）
import sys
from pptx import Presentation
from pptx.util import Inches as In, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\共通資料\髙橋由香_ご案内ブック_v0.4.pptx"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
IL = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\共通資料\社長向け1枚_イラスト\img{}.png"
CARD_IMG = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\髙橋由香_組織力UP個性伸ばし方カード_おもて.png"

def C(h): return RGBColor.from_string(h)
BLUE, NAVY, DEEP, TXT, BG = C("74B2E0"), C("1A3A5C"), C("2E6BA6"), C("4A4A4A"), C("F2F8FC")
PALE, TEAL, AMBER, GL, GT, WHITE = C("DCEBF7"), C("5BBFB5"), C("F0AD00"), C("E9ECEF"), C("7A8794"), C("FFFFFF")
FONT = "Meiryo"
L, CEN = PP_ALIGN.LEFT, PP_ALIGN.CENTER
TOP, MID = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE

prs = Presentation()
prs.slide_width, prs.slide_height = In(13.333), In(7.5)


def fill_text(tf, lines, size, color, bold, align, anchor, spacing):
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = In(0.08)
    tf.margin_top = tf.margin_bottom = In(0.04)
    if isinstance(lines, str):
        lines = lines.split("\n")
    for i, ln in enumerate(lines):
        t, sz, co, bo = (ln, size, color, bold) if isinstance(ln, str) else (list(ln) + [None] * 4)[:4]
        sz, co, bo = sz or size, co or color, bold if bo is None else bo
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = t
        r.font.name, r.font.size, r.font.bold = FONT, Pt(sz), bo
        r.font.color.rgb = co


def tx(s, x, y, w, h, lines, size=14, color=TXT, bold=False, align=L, anchor=TOP, spacing=1.15):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    fill_text(tb.text_frame, lines, size, color, bold, align, anchor, spacing)
    return tb


def sh(s, x, y, w, h, fill=None, line=None, lw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12,
       lines=None, size=14, color=NAVY, bold=False, align=CEN, anchor=MID, spacing=1.1):
    o = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        o.adjustments[0] = adj
    if fill is None:
        o.fill.background()
    else:
        o.fill.solid(); o.fill.fore_color.rgb = fill
    if line is None:
        o.line.fill.background()
    else:
        o.line.color.rgb = line; o.line.width = Pt(lw)
    o.shadow.inherit = False
    if lines is not None:
        fill_text(o.text_frame, lines, size, color, bold, align, anchor, spacing)
    return o


def alpha(o, a):
    clr = o.fill._xPr.find(qn("a:solidFill"))[0]
    clr.append(clr.makeelement(qn("a:alpha"), {"val": str(int(a * 100000))}))


def circle(s, x, y, d, fill, t="", size=16, color=WHITE):
    o = sh(s, x, y, d, d, fill, shape=MSO_SHAPE.OVAL, lines=t, size=size, color=color, bold=True)
    tf = o.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = False
    return o


def arrow(s, x, y, w, h, kind="r", fill=BLUE):
    shp = {"r": MSO_SHAPE.RIGHT_ARROW, "l": MSO_SHAPE.LEFT_ARROW, "d": MSO_SHAPE.DOWN_ARROW}[kind]
    return sh(s, x, y, w, h, fill, shape=shp)


def line(s, x1, y1, x2, y2, color=BLUE, w=2.5):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, In(x1), In(y1), In(x2), In(y2))
    c.line.color.rgb = color; c.line.width = Pt(w)
    return c


def pic(s, path, x, y, w):
    return s.shapes.add_picture(path, In(x), In(y), width=In(w))


def bullets(items, mark="・"):
    return [mark + i for i in items]


# ---------- ページの土台 ----------
PAGES, LINKS = {}, []   # key -> slide / (shape, key)
FOOTS = {
    "top": "企業のオンライン保健室　髙橋 由香（看護師／ストレスチェック実施者）",
    "corp": "LLC株式会社　企業のオンライン保健室　髙橋 由香（看護師／ストレスチェック実施者）",
    "ind": "海音〜心体の調律〜　髙橋 由香",
    "sch": "ラボラトーリオ・リナシータ 心体調律講座　髙橋 由香",
}


def link(o, key):
    LINKS.append((o, key))
    return o


def frame(s, title, lead, sec, nav=True):
    sh(s, 0.45, 0.42, 0.1, 0.55, BLUE, shape=MSO_SHAPE.RECTANGLE)
    tx(s, 0.65, 0.33, 9.5, 0.7, title, size=26 if len(title) <= 22 else 22, color=NAVY, bold=True, anchor=MID)
    if lead:
        tx(s, 0.65, 1.0, 12.0, 0.5, lead, size=15, color=DEEP, bold=True)
    if nav:
        if sec != "top":
            link(sh(s, 10.35, 0.42, 1.2, 0.5, WHITE, BLUE, 1.5, adj=0.5, lines="≡ 目次", size=12, color=DEEP, bold=True),
                 "menu_" + sec)
        link(sh(s, 11.65, 0.42, 1.2, 0.5, WHITE, BLUE, 1.5, adj=0.5, lines="⌂ はじめ", size=12, color=DEEP, bold=True),
             "menu_top")
    sh(s, 0, 7.32, 13.333, 0.18, BLUE, shape=MSO_SHAPE.RECTANGLE)
    tx(s, 0.65, 6.95, 12.0, 0.35, FOOTS[sec], size=10, color=GT, align=CEN)


def page(key, title, lead, sec):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    frame(s, title, lead, sec)
    PAGES[key] = s
    return s


MENU_SLIDES = {}
for k in ("top", "corp", "ind", "sch"):
    MENU_SLIDES[k] = prs.slides.add_slide(prs.slide_layouts[6])
    PAGES["menu_" + k] = MENU_SLIDES[k]

# ======================= 会社の方へ =======================
SEC = "corp"

# --- 保健室とは ---
s = page("about_hk", "企業のオンライン保健室とは",
         "社員の「病院に行くほどではないけど、調子がよくない」を、会社の外で受けとめます。", SEC)
sh(s, 0.7, 2.0, 3.0, 2.9, BG, BLUE, 1.5, lines=[("社員", 26, NAVY, True), ("", 8), ("病院に行くほど", 13, TXT), ("ではないけれど", 13, TXT), ("調子がよくない", 13, TXT)])
sh(s, 9.6, 2.0, 3.0, 2.9, BG, BLUE, 1.5, lines=[("会社・社長", 26, NAVY, True), ("", 8), ("社員の本音や体調が", 13, TXT), ("届いてこない", 13, TXT)])
pic(s, IL.format(3), 5.05, 1.55, 3.2)
sh(s, 4.55, 4.75, 4.2, 0.95, DEEP, lines=[("企業のオンライン保健室", 17, WHITE, True), ("看護師がオンラインで話を聴きます", 12, WHITE)])
for (x, y, k, t) in [(3.8, 2.35, "r", "相談・チェック"), (3.8, 3.75, "l", "整える・支える"),
                     (8.35, 2.35, "r", "傾向とヒントを報告"), (8.35, 3.75, "l", "気になる社員の相談")]:
    arrow(s, x, y + 0.32, 1.15, 0.45, k)
    tx(s, x - 0.2, y - 0.05, 1.55, 0.38, t, size=10, color=DEEP, bold=True, align=CEN)
sh(s, 0.7, 5.95, 11.9, 0.8, PALE, lines=[("守秘", 13, DEEP, True), ("個人の相談内容は会社に伝えません。会社には、本人の了解の範囲・個人が分からない形でお伝えします。", 13, NAVY)], spacing=1.0)

# --- こんなお悩みに ---
s = page("worry", "こんなお悩みはありませんか？", "小さな不調のうちに気づける場所があると、会社が変わります。", SEC)
sh(s, 0.7, 1.7, 5.0, 0.5, GT, adj=0.5, lines="こんなこと、ありませんか？", size=15, color=WHITE, bold=True)
sh(s, 7.6, 1.7, 5.0, 0.5, DEEP, adj=0.5, lines="保健室があると", size=15, color=WHITE, bold=True)
worries = ["若い社員が、ある日突然辞めてしまう", "元気がない社員に、どう声をかけたらいいか分からない",
           "社員の本音や体調が、社長まで届いてこない", "社員の健康のことまで、手が回らない"]
goods = [("辞める前・休む前に気づける", "小さな不調のうちに相談につながる"),
         ("社長が判断しやすくなる", "配置や声かけを考える材料が手に入る"),
         ("一人ひとりの伸ばし方が分かる", "その人に合った伝え方・任せ方が分かる"),
         ("社員が本音で話せる", "相談の中身は会社に伝わらない")]
for i, w in enumerate(worries):
    y = 2.4 + i * 1.1
    sh(s, 0.7, y, 5.0, 0.95, GL, lines=w, size=14, color=TXT, align=L)
    g1, g2 = goods[i]
    sh(s, 7.6, y, 5.0, 0.95, BG, BLUE, 1.25, lines=[(g1, 15, NAVY, True), (g2, 12, TXT)], align=L, spacing=1.0)
arrow(s, 5.95, 3.55, 1.4, 1.3)

# --- 保健室がすること ---
s = page("do", "保健室がすること（4つ）", "数字で見て、人を知って、話を聴いて、社長にお返しします。", SEC)
steps = [(1, "問診票", "体と心の状態を\n数字で見える化"), (2, "プロファイリング", "一人ひとりの\n持ち味・伝わり方を知る"),
         (4, "個別面談", "看護師がオンラインで\nじっくり話を聴く"), (3, "社長への報告", "組織の傾向と\n関わり方のヒントをお渡し")]
imgs = [1, 2, 3, 4]
for i, (n, t, d) in enumerate(steps):
    x = 0.75 + i * 3.17
    pic(s, IL.format(imgs[i]), x, 1.65, 2.6)
    circle(s, x - 0.05, 1.6, 0.65, DEEP, str(i + 1), 20)
    sh(s, x, 4.4, 2.6, 0.6, DEEP, lines=t, size=16, color=WHITE, bold=True)
    tx(s, x - 0.1, 5.1, 2.8, 1.2, d, size=14, color=TXT, align=CEN)
    if i < 3:
        arrow(s, x + 2.63, 2.75, 0.5, 0.5)
sh(s, 0.7, 6.25, 11.9, 0.55, PALE, lines="診断や治療はしません。必要な方は医療機関へおつなぎします。", size=13, color=NAVY)

# --- 大切にしていること ---
s = page("policy", "保健室が大切にしていること", "守りたいのは「会社」ではなく、「人」と「組織」の未来です。", SEC)
sh(s, 0.7, 1.75, 5.5, 1.25, DEEP, lines=[("評価しません。", 26, WHITE, True), ("理解します。", 26, WHITE, True)], spacing=1.0)
principles = ["できていない所ではなく、力を発揮できる条件を探す", "過去から今、これからの可能性まで見る",
              "会社にも社員にも偏らない", "診断・治療はしない。必要なら医療へつなぐ", "頼り先にしすぎず、自分で動けるように支える"]
for i, p in enumerate(principles):
    y = 3.25 + i * 0.68
    circle(s, 0.75, y + 0.06, 0.42, BLUE, "✓", 13, WHITE)
    tx(s, 1.3, y, 5.0, 0.55, p, size=14, color=TXT, anchor=MID)
tx(s, 6.7, 1.7, 5.9, 0.45, "期待される変化", size=16, color=NAVY, bold=True)
stairs = [("社員", ["ストレスが軽くなる", "自分から動ける"], BG, 4.55),
          ("職場", ["お互いを分かり合える", "チームワークが上がる"], PALE, 3.55),
          ("会社", ["マネジメントが楽に", "離職のサインに早く気づく", "安定して成果が出る"], BLUE, 2.4)]
for i, (n, items, f, y) in enumerate(stairs):
    x = 6.7 + i * 2.0
    sh(s, x, y, 1.9, 6.6 - y, f, BLUE, 1, shape=MSO_SHAPE.RECTANGLE,
       lines=[(n, 18, NAVY, True)] + [(t, 11.5, NAVY) for t in items], anchor=TOP, spacing=1.15)
arrow(s, 6.75, 2.3, 3.5, 0.45, fill=PALE)
tx(s, 6.75, 1.95, 3.5, 0.35, "社員 → 職場 → 会社へ広がる", size=11, color=DEEP, bold=True)

# --- 事例 ---
s = page("cases", "こんな変化がありました", "会社名・お名前は伏せています。", SEC)
cases = [("ある社長の相談", "会社に来られなくなった社員を見てほしい", "話を重ねるうちに、また出勤できるように"),
         ("ある社長の相談", "右腕が辞めると言っている", "本当の気持ちに気づき、会社に残って改革へ。残業を減らしても売上を保てた"),
         ("税理士事務所", "学業と仕事を両立する社員", "その人に合った働き方を、本人と事務所で見つけた"),
         ("動画制作会社", "完全リモートの社員の落ち込み", "本当の原因が分かり、改善へ"),
         ("システム会社", "「私、社長に嫌われてますから」", "思い込みから抜け出し、前を向けるように"),
         ("自動車整備会社", "No.2と経営方針が合わない", "実は「利益の計算の仕方」の違いだったと分かった")]
for i, (who, b, a) in enumerate(cases):
    x, y = 0.7 + (i % 3) * 4.03, 1.6 + (i // 3) * 2.62
    sh(s, x, y, 3.85, 2.5, WHITE, BLUE, 1.25)
    sh(s, x + 0.15, y + 0.13, 2.0, 0.36, DEEP, adj=0.5, lines=who, size=11, color=WHITE, bold=True)
    sh(s, x + 0.15, y + 0.58, 3.55, 0.72, GL, lines=b, size=12.5, color=TXT)
    arrow(s, x + 1.72, y + 1.34, 0.4, 0.28, "d")
    sh(s, x + 0.15, y + 1.66, 3.55, 0.74, PALE, lines=a, size=12.5, color=NAVY, bold=True)

# --- ストレスチェック 1年の流れ ---
STAGES = [("受ける前", "sc1"), ("実施中", "sc2"), ("受けたあと", "sc3"), ("1年のしめくくり", "sc3")]


def stage_bar(s, cur):
    for i, (n, k) in enumerate(STAGES):
        on = i == cur
        o = sh(s, 0.7 + i * 2.25, 1.55, 2.4, 0.5, DEEP if on else PALE,
               shape=MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON,
               lines=n, size=12, color=WHITE if on else NAVY, bold=True)
        link(o, k)
    tx(s, 9.85, 1.6, 2.8, 0.4, "← 押すと移れます", size=11, color=GT)


s = page("sc0", "ストレスチェック：1年の流れ", "法律で決まった57問はそのまま。変わるのは「受けたあと」と「担当者の手間」です。", SEC)
flow = [("受ける前", ["申込み・料金がその場で分かる", "担当の先生がつく", "準備の台帳20章で、順番どおりに"]),
        ("実施中", ["スマホで約10分、ログイン不要", "配信・回収・未回答の確認は自動", "お知らせ・メッセージで連絡"]),
        ("受けたあと", ["採点・判定は自動、実施者が確定", "高ストレスの人を保健室・医師へ", "部署ごとの集団分析"]),
        ("1年のしめくくり", ["職場の改善を考える", "労基署への報告書を自動で作成", "5年保存、次の年の計画へ"])]
for i, (n, items) in enumerate(flow):
    x = 0.7 + i * 2.95
    o = sh(s, x, 1.75, 3.05, 1.05, DEEP, shape=MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON,
           lines=n, size=17, color=WHITE, bold=True)
    link(o, STAGES[i][1])
    sh(s, x + 0.05, 3.05, 2.8, 3.05, BG, BLUE, 1, lines=bullets(items), size=13, color=TXT, align=L, anchor=TOP, spacing=1.5)
tx(s, 0.7, 6.25, 11.9, 0.45, "上の矢印を押すと、くわしいページへ飛びます。", size=12, color=GT, align=CEN)


def flow_cards(s, cards, y=2.35, h=3.95):
    n = len(cards)
    gap = 0.35
    w = (11.9 - gap * (n - 1)) / n
    for i, (t, items) in enumerate(cards):
        x = 0.7 + i * (w + gap)
        sh(s, x, y, w, h, BG, BLUE, 1)
        circle(s, x + w / 2 - 0.33, y - 0.25, 0.66, DEEP, str(i + 1), 18)
        tx(s, x + 0.1, y + 0.5, w - 0.2, 0.75, t, size=16, color=NAVY, bold=True, align=CEN, anchor=MID)
        line(s, x + 0.3, y + 1.3, x + w - 0.3, y + 1.3, BLUE, 1)
        tx(s, x + 0.12, y + 1.42, w - 0.24, h - 1.5, bullets(items), size=13, color=TXT, spacing=1.3)
        if i < n - 1:
            arrow(s, x + w + 0.03, y + h / 2 - 0.2, 0.3, 0.4)


# --- ① 受ける前 ---
s = page("sc1", "① 受ける前：申込み・契約・準備", "はじめての担当者でも、アプリの順番どおりに進めれば、法律に沿って準備できます。", SEC)
stage_bar(s, 0)
flow_cards(s, [("申込み", ["ホームページから仮申込み（ログイン不要）", "料金プランナーで年間費用がその場で出る", "そのまま本申込み"]),
               ("契約・担当の先生", ["会社ごとに担当の先生がつく", "会社専用のログインURLをご案内", "困ったら画面から担当へ"]),
               ("役割と見える範囲", ["実施者・実施事務を決める", "人事権のある人はなれない（法律どおり）", "見える範囲は「全社／自分の部署」"]),
               ("準備の台帳 20章", ["順番どおりに進めれば迷わない", "対象者の判定・規程・案内文もここで", "名簿は人事情報から自動"])])
link(sh(s, 9.95, 5.7, 2.4, 0.45, DEEP, adj=0.5, lines="20章を見る →", size=12, color=WHITE, bold=True), "ledger")

# --- 準備の台帳 ---
s = page("ledger", "実施準備・運用確認台帳（全20章）", "1年分を、準備から次の年の計画まで20の章で順番に進めます。", SEC)
chapters = ["用語・役割の確認", "企業情報", "導入目的・基本方針", "担当者・実施体制", "衛生委員会などでの話し合い",
            "実施規程", "受検対象者の確定", "アプリ準備・名簿の登録", "社員への事前案内", "ストレスチェック実施",
            "結果通知の確認", "高ストレス者への案内", "医師面接・受診の支援", "保健室面談", "集団分析",
            "職場環境の改善", "会社への報告・方針決定", "労基署への報告", "情報の保存", "年度の評価・次の計画"]
rowsn = ["準備する", "実施する", "結果と支援", "改善と報告"]
for r in range(4):
    y = 1.65 + r * 1.2
    sh(s, 0.7, y, 1.35, 1.0, DEEP, lines=rowsn[r], size=14, color=WHITE, bold=True)
    for c in range(5):
        i = r * 5 + c
        x = 2.2 + c * 2.1
        hk = i in (11, 12, 13)
        sh(s, x, y, 2.0, 1.0, PALE if hk else BG, TEAL if hk else BLUE, 1.5 if hk else 1)
        circle(s, x + 0.08, y + 0.27, 0.46, TEAL if hk else BLUE, f"{i:02d}", 11, WHITE)
        tx(s, x + 0.55, y + 0.05, 1.42, 0.9, chapters[i], size=11.5, color=NAVY, bold=True, anchor=MID, spacing=1.0)
sh(s, 0.7, 6.5, 0.3, 0.3, PALE, TEAL, 1.5)
tx(s, 1.05, 6.45, 11.5, 0.4, "緑の章（11〜13）は保健室が受け持つ章で、会社の画面には出ません。入力した内容は会社の担当者も見られます。", size=12, color=TXT)

# --- ② 実施中 ---
s = page("sc2", "② 実施中：配信・受検・連絡", "配る・集める・声をかける・連絡する。いちばん手間がかかる所を、アプリが引き受けます。", SEC)
stage_bar(s, 1)
flow_cards(s, [("配信", ["部署ごと・個人ごとに選んで配る", "配れるのは資格のある人だけ（法律どおり）"]),
               ("社員が受ける", ["スマホで約10分", "メールのリンクから、ログイン不要", "法定57問（＋23問・SPQも選べる）"]),
               ("回収・声かけ", ["回答の状況が自動で分かる", "まだの人の一覧が出る（声かけ用）"]),
               ("連絡", ["お知らせを全社へ一斉に", "メッセージは会社・部署・個人へ", "名前の差し込み・添付・返信もOK"])])

# --- ③ 受けたあと ---
s = page("sc3", "③ 受けたあと：結果・保健室・集団分析", "ストレスチェックは、受けたあとからが本番です。", SEC)
stage_bar(s, 2)
after = [("自動で採点", "高ストレスの判定まで\n自動（候補）"), ("実施者が確定", "確定までは本人にも\n会社にも見えない"),
         ("本人へ結果", "本人が「自分の結果」で\n見られる"), ("保健室・医師へ", "高ストレスの人へ案内。\n医師の面接・受診も支援"),
         ("集団分析", "部署ごとに集計。\n10人未満は出さない")]
for i, (t, d) in enumerate(after):
    x = 0.7 + i * 2.42
    circle(s, x + 0.55, 2.3, 1.1, DEEP if i != 3 else TEAL, str(i + 1), 26)
    if i < 4:
        arrow(s, x + 1.8, 2.62, 0.5, 0.45)
    tx(s, x, 3.5, 2.2, 0.45, t, size=15, color=NAVY, bold=True, align=CEN)
    tx(s, x - 0.05, 3.95, 2.3, 0.9, d, size=12, color=TXT, align=CEN)
tx(s, 0.7, 5.0, 4.0, 0.4, "1年のしめくくり", size=14, color=NAVY, bold=True)
fin = ["職場の改善を考える", "会社へ報告・方針決定", "労基署へ報告", "記録を5年保存", "次の年の計画へ"]
for i, t in enumerate(fin):
    x = 0.7 + i * 2.42
    sh(s, x, 5.45, 2.15, 0.75, BG, BLUE, 1, lines=t, size=12.5, color=NAVY, bold=True)
    if i < 4:
        arrow(s, x + 2.17, 5.68, 0.23, 0.3)
tx(s, 0.7, 6.35, 11.9, 0.4, "集団分析は、全国平均との比較・仕事のストレス判定図つきの報告書（PDF）で、安全衛生委員会にそのまま出せます。", size=12, color=GT)

# --- 会社に届く・届かない ---
s = page("privacy", "会社に届くもの・届かないもの", "個人の結果はお渡ししません。そのかわり、会社の課題を見つける材料をお渡しします。", SEC)
sh(s, 0.7, 1.75, 2.3, 2.6, BG, BLUE, 1.5, lines=[("社員", 22, NAVY, True), ("", 6), ("回答・点数", 13, TXT), ("面談・相談", 13, TXT)])
arrow(s, 3.15, 2.75, 2.4, 0.6)
sh(s, 5.7, 1.65, 1.4, 5.0, DEEP, lines=[("保", 20, WHITE, True), ("健", 20, WHITE, True), ("室", 20, WHITE, True), ("", 8), ("が", 13, WHITE), ("守", 13, WHITE), ("る", 13, WHITE)], spacing=1.0)
arrow(s, 7.2, 2.75, 1.0, 0.6)
sh(s, 8.35, 1.65, 4.25, 3.4, WHITE, BLUE, 1.5)
sh(s, 8.35, 1.65, 4.25, 0.5, BLUE, shape=MSO_SHAPE.RECTANGLE, lines="会社に届くもの", size=15, color=NAVY, bold=True)
tx(s, 8.5, 2.25, 4.0, 2.8, bullets(["受検率・だれがまだか（声かけ用）", "部署・年代ごとの集団分析", "「本来の力」の損失率",
                                    "労基署への報告の数値", "気になる変化のお知らせ（本人の同意をとって）"], "✓ "), size=13, color=NAVY, spacing=1.35)
sh(s, 0.7, 4.55, 4.85, 2.1, GL)
tx(s, 0.85, 4.6, 4.6, 0.4, "届かないもの（保健室で止まる）", size=14, color=TXT, bold=True)
tx(s, 0.85, 5.05, 4.6, 1.6, bullets(["個人の回答・点数", "だれが高ストレスか", "面談・相談の中身", "10人未満の集団の結果"], "× "), size=13, color=TXT, spacing=1.2)
sh(s, 8.35, 5.2, 4.25, 1.45, PALE, lines=[("会社に知られないから、本音で答えられる。", 12.5, NAVY, True), ("本音が集まるから、辞める前に気づける。", 12.5, NAVY, True),
                                          ("※本人が医師面接を申し出たときは、申し出があったことだけ会社に伝わります（法律）", 10, TXT)], align=L, spacing=1.15)

# --- 毎週・毎月 ---
s = page("weekly", "年1回だけじゃない：毎週・毎月のチェック", "年1回の「点」ではなく、毎週・毎月の「線」で、辞める前・倒れる前の変化に気づきます。", SEC)
sh(s, 0.7, 1.65, 3.9, 2.85, BG)
tx(s, 0.85, 1.7, 3.6, 0.4, "年1回だけだと", size=14, color=GT, bold=True)
line(s, 1.0, 3.7, 4.3, 3.7, GT, 1.5)
circle(s, 2.5, 2.55, 0.3, GT)
tx(s, 0.85, 3.8, 3.6, 0.65, "「点」なので、下がり始めが見えない", size=12.5, color=TXT, align=CEN)
sh(s, 4.8, 1.65, 7.8, 2.85, BG)
tx(s, 4.95, 1.7, 5.0, 0.4, "毎週・毎月だと", size=14, color=DEEP, bold=True)
line(s, 5.1, 3.7, 12.3, 3.7, GT, 1.5)
vals = [2.45, 2.4, 2.5, 2.45, 2.55, 2.8, 3.05, 3.3, 3.1, 2.8, 2.55, 2.5]
pts = [(5.3 + i * 0.6, v) for i, v in enumerate(vals)]
for (a, b) in zip(pts, pts[1:]):
    line(s, a[0], a[1], b[0], b[1], BLUE, 2.5)
for i, (x, y) in enumerate(pts):
    circle(s, x - 0.09, y - 0.09, 0.18, DEEP if i != 5 else AMBER)
o = sh(s, 8.3 - 0.33, 2.8 - 0.33, 0.66, 0.66, None, AMBER, 2.5, shape=MSO_SHAPE.OVAL)
tx(s, 8.6, 1.95, 3.6, 0.4, "ここで気づいて、声をかける", size=12, color=C("B07D00"), bold=True)
tx(s, 4.95, 3.8, 7.5, 0.65, "「線」で見るから、下がり始めに気づける", size=12.5, color=TXT, align=CEN)
wk = [("毎週：体調チェック", ["決まった時刻に自動で届く", "体調・睡眠などを短く", "気になる答えは保健室へ", "体調が悪い日は、本人が自分で上司へ"]),
      ("毎月：はたらく前向きさ（7問）", ["毎月はじめに自動で届く", "やりがい・熱意・これからも働きたい気持ち", "続けて下がる人へ保健室から連絡"]),
      ("会社に合わせて変えられる", ["届く項目はカスタマイズできる", "半年ごとに、ストレスチェックと心身バランスチェックを交互にも", "回答を見るのは保健室だけ"])]
for i, (t, items) in enumerate(wk):
    x = 0.7 + i * 4.0
    sh(s, x, 4.7, 3.85, 0.45, DEEP if i < 2 else TEAL, adj=0.3, lines=t, size=13, color=WHITE, bold=True)
    tx(s, x + 0.05, 5.2, 3.8, 1.6, bullets(items), size=12, color=TXT, spacing=1.15)

# --- 心と体と性質（心身バランスチェック） ---
s = page("balance", "心・体・性質の3つで見る", "ストレスだけでは見えない「体が出しているサイン」を、心身バランスチェックで見ます。", SEC)
for (x, y, f) in [(0.8, 1.6, BLUE), (3.0, 1.6, TEAL), (1.9, 3.5, AMBER)]:
    o = sh(s, x, y, 3.0, 3.0, f, shape=MSO_SHAPE.OVAL)
    alpha(o, 0.38)
tx(s, 0.95, 2.15, 1.9, 1.0, [("心と職場", 15, NAVY, True), ("ストレスチェック", 11, NAVY)], align=CEN)
tx(s, 4.0, 2.15, 1.9, 1.0, [("体", 15, NAVY, True), ("心身バランス", 11, NAVY), ("チェック", 11, NAVY)], align=CEN)
tx(s, 2.35, 5.3, 2.1, 0.9, [("生まれ持った性質", 14, NAVY, True), ("プロファイリング", 11, NAVY)], align=CEN)
tx(s, 2.6, 3.4, 1.6, 0.8, [("その人", 14, NAVY, True), ("まるごと", 14, NAVY, True)], align=CEN, anchor=MID, spacing=1.0)
sh(s, 6.5, 1.65, 6.1, 0.55, DEEP, adj=0.3, lines="心身バランスチェック（ホルモン・栄養も見る問診票）", size=14, color=WHITE, bold=True)
rows_b = ["9つの分野を点数で見る（心・ホルモン・胃腸・栄養など）", "スマホで回答。見るのは保健室だけ",
          "看護師が読みとき、面談で本人と一緒に確かめる", "病気の診断はしない。必要なときは医療へつなぐ",
          "つらい気持ちの答えは、すぐ保健室に届く", "プレミアムでは、年2回目をこのチェックにできる"]
for i, t in enumerate(rows_b):
    y = 2.4 + i * 0.72
    circle(s, 6.55, y + 0.07, 0.45, BLUE, str(i + 1), 13)
    tx(s, 7.1, y, 5.5, 0.6, t, size=13.5, color=TXT, anchor=MID)

# --- プロファイリング ---
s = page("profile", "プロファイリング：組織力UP 個性伸ばし方カード", "社員を「評価」ではなく「生かし方」で見るための1枚です。", SEC)
pic(s, CARD_IMG, 0.7, 1.7, 7.0)
tx(s, 0.7, 5.98, 7.0, 0.35, "見本：髙橋由香のカード（おもて）", size=11, color=GT, align=CEN)
uses = [("伝え方", "この人にはこう伝えると届く、が分かる"), ("配置・チーム", "持ち味が生きる組み合わせを考える"),
        ("採用", "話し合いの材料に"), ("面談", "本人に強みを返す材料に")]
for i, (t, d) in enumerate(uses):
    y = 1.7 + i * 1.1
    sh(s, 8.0, y, 4.6, 0.95, BG, BLUE, 1)
    sh(s, 8.0, y, 1.45, 0.95, DEEP, lines=t, size=13, color=WHITE, bold=True)
    tx(s, 9.5, y, 3.05, 0.95, d, size=12.5, color=TXT, anchor=MID)
sh(s, 8.0, 6.1, 4.6, 0.6, PALE, lines="社員全員分つくれます。評価や人事には使いません", size=12, color=NAVY)

# --- 社員教育 ---
s = page("edu", "社員教育：結果を「動き」に変える", "チェックして終わりにしないために、1年を通して、立場ごとに働きかけます。", SEC)
levels = [("経営者・職場全体", ["集団分析をもとに、職場の改善を一緒に考える", "朝礼などで社長から伝えてほしい言葉"], DEEP, WHITE),
          ("管理職（ラインケア）", ["「いつもと違う」部下に気づく", "声のかけ方・聴き方・保健室や医師へのつなぎ方"], C("4F8FC9"), WHITE),
          ("社員（セルフケア）", ["自分のストレスのサインに気づく", "眠り・食事・体調の整え方、相談の仕方"], BLUE, NAVY),
          ("導入のとき（社員説明会）", ["なぜやるのか・結果は会社に見られないこと", "毎週・毎月のチェックの答え方"], PALE, NAVY)]
for i, (t, items, f, tc) in enumerate(levels):
    y = 1.7 + i * 1.15
    w = 2.8 + i * 1.3
    x = 0.7 + (6.7 - w) / 2
    sh(s, x, y, w, 1.0, f, shape=MSO_SHAPE.RECTANGLE, lines=t, size=15, color=tc, bold=True)
    line(s, x + w + 0.1, y + 0.5, 7.6, y + 0.5, BLUE, 1)
    tx(s, 7.7, y, 4.95, 1.0, bullets(items), size=12.5, color=TXT, anchor=MID, spacing=1.1)
sh(s, 0.7, 6.4, 11.9, 0.45, BG, lines="毎月の保健室だよりで、季節に合わせた健康の話もお届けします。", size=12, color=NAVY)

# --- プランと料金 ---
s = page("price", "3つのプランと料金", "1人あたりの年額 × 人数。2028年4月から、50人未満の会社もストレスチェックが義務になります。", SEC)
plans = [("ライト", "自社で運営", "2,600", ["法定57問・自動採点", "集団分析・労基署への報告書", "規程・案内文のひな形"]),
         ("スタンダード", "運営お任せ", "5,400", ["ライトのすべて", "配信・回収・声かけを代行", "毎月・毎週の定期チェック"]),
         ("プレミアム", "お任せ＋面談・相談", "14,400", ["スタンダードのすべて", "面談・相談（10人あたり年6回まで）", "産業医へのつなぎ・保健室だより", "チェック年2回（心身バランスも可）"])]
for i, (n, sub, p, items) in enumerate(plans):
    x = 0.7 + i * 4.03
    prem = i == 2
    sh(s, x, 1.7, 3.85, 4.05, WHITE, DEEP if prem else BLUE, 3 if prem else 1.25)
    sh(s, x, 1.7, 3.85, 0.85, DEEP if prem else BLUE, adj=0.12,
       lines=[(n, 18, WHITE if prem else NAVY, True), (sub, 11, WHITE if prem else NAVY)], spacing=1.0)
    if prem:
        sh(s, x + 2.6, 1.45, 1.4, 0.4, AMBER, adj=0.5, lines="おすすめ", size=12, color=WHITE, bold=True)
    tx(s, x, 2.65, 3.85, 0.7, [(p + "円", 28, NAVY, True)], align=CEN, anchor=MID)
    tx(s, x, 3.3, 3.85, 0.35, "1人・年（税別）", size=11, color=GT, align=CEN)
    tx(s, x + 0.2, 3.75, 3.5, 1.95, bullets(items, "✓ "), size=12.5, color=TXT, spacing=1.25)
sh(s, 0.7, 5.95, 5.9, 0.85, BG, lines=[("初期費用 50,000円（初年度のみ）", 12, NAVY, True),
                                      ("例：30名・初年度　128,000円／212,000円／482,000円", 11, TXT)], align=L, spacing=1.05)
sh(s, 6.75, 5.95, 5.85, 0.85, BG, lines=[("あとから追加もできます", 12, NAVY, True),
                                       ("面談15,000円/60分・産業医つなぎ15,000円/件・チャット10,000円/月", 10.5, TXT)], align=L, spacing=1.05)

# --- お試し ---
s = page("trial", "まずは体験してみませんか", "導入を決める前に、社長・ご担当者ご自身が、社員と同じ画面で受けてみられます。", SEC)
pic(s, IL.format(1), 0.7, 1.75, 3.6)
tx(s, 4.6, 1.7, 8.0, 0.4, "体験できること", size=15, color=NAVY, bold=True)
for i, t in enumerate(["法定57問", "くわしく見る追加の設問", "毎週の体調チェック", "結果の届き方"]):
    sh(s, 4.6 + i * 2.02, 2.15, 1.9, 0.6, PALE, adj=0.5, lines=t, size=12, color=NAVY, bold=True)
tx(s, 4.6, 3.05, 8.0, 0.4, "体験の流れ", size=15, color=NAVY, bold=True)
tsteps = ["髙橋から\nご案内が届く", "ご自身で\n受けてみる", "結果の見方を\n髙橋がご説明", "「うちならどう使うか」\nを一緒に考える"]
for i, t in enumerate(tsteps):
    x = 4.6 + i * 2.02
    circle(s, x + 0.45, 3.55, 1.0, DEEP, str(i + 1), 24)
    if i < 3:
        arrow(s, x + 1.55, 3.85, 0.4, 0.4)
    tx(s, x - 0.1, 4.65, 2.1, 0.9, t, size=12, color=TXT, align=CEN)
sh(s, 0.7, 5.9, 11.9, 0.7, PALE, lines="体験用のページは公開していません。髙橋から直接ご案内します。", size=14, color=NAVY, bold=True)

# ======================= ご自身のために =======================
SEC = "ind"
s = page("menu_list", "ご自身のために：メニュー", "心と体とエネルギーを整え、望む人生へのあと押しをします。（金額は税別）", SEC)
menus = [("頭の整理 壁打ちセッション", "60分", "10,000円", "考えがまとまらないとき、話しながら頭を整理"),
         ("希望を叶える あと押しセッション", "最大120分", "60,000円", "希望を聴いて、叶うようにエネルギーを整える"),
         ("ライフプロファイリング", "60〜120分", "18,000〜75,000円", "生まれ持った性質を読み解く。AI画像つき"),
         ("個別伴走セッション", "120分／月", "30,000円／月", "毎月の伴走で、人生を動かしていく"),
         ("テーマ別 単発セッション", "90〜120分", "30,000円目安", "お金のブロック・胸の奥の痛みをほどく など"),
         ("タマラ ファーストアクティベーション準備", "", "300,000円", "合う方にご案内しています")]
for i, (n, t, p, d) in enumerate(menus):
    x, y = 0.7 + (i % 3) * 4.03, 1.65 + (i // 3) * 2.42
    sh(s, x, y, 3.85, 2.3, BG, BLUE, 1)
    tx(s, x + 0.15, y + 0.12, 3.55, 0.7, n, size=14, color=NAVY, bold=True, anchor=MID, spacing=1.0)
    if t:
        sh(s, x + 0.15, y + 0.9, 1.3, 0.36, WHITE, BLUE, 1, adj=0.5, lines=t, size=11, color=DEEP)
    tx(s, x + 1.5, y + 0.8, 2.2, 0.55, p, size=17 if len(p) < 10 else 14, color=DEEP, bold=True, align=PP_ALIGN.RIGHT, anchor=MID)
    tx(s, x + 0.15, y + 1.45, 3.55, 0.85, d, size=12.5, color=TXT)
tx(s, 0.7, 6.47, 11.9, 0.4, "どれが合うか分からない方は、まず壁打ちセッションか、個別のご相談から。", size=13, color=DEEP, bold=True, align=CEN)

s = page("first", "はじめての方の流れ", "いきなり大きなセッションではなく、ご自身を知るところから、一歩ずつ。", SEC)
st3 = [("知る", "ライフプロファイリング", "生まれ持った性質・強みを知る\n強みを表したAI画像つき"),
       ("整える", "壁打ち・あと押しセッション", "頭を整理し、希望が叶うように\nエネルギーを整える"),
       ("続ける", "個別伴走セッション", "毎月の伴走で、動いた結果を\nふり返り、次の一歩を決める")]
for i, (k, n, d) in enumerate(st3):
    x = 0.9 + i * 4.1
    circle(s, x + 0.8, 1.75, 2.0, [BLUE, DEEP, NAVY][i], [(str(i + 1), 18, WHITE, True), (k, 28, WHITE, True)])
    if i < 2:
        arrow(s, x + 3.05, 2.5, 0.8, 0.55)
    tx(s, x, 3.95, 3.6, 0.5, n, size=16, color=NAVY, bold=True, align=CEN)
    tx(s, x, 4.5, 3.6, 1.0, d, size=13, color=TXT, align=CEN)
sh(s, 0.7, 5.9, 11.9, 0.7, PALE, lines="テーマが決まっている方は、テーマ別の単発セッション（お金のブロックなど）からでも始められます。", size=13, color=NAVY)

s = page("voice", "お客様の声", "ご本人の感想です。感じ方には個人差があり、同じ変化をお約束するものではありません。", SEC)
voices = [("A.N.様", "お金のブロック 単発セッション", "お悩みの強さ  7 → 2（1週間後）",
           ["自分軸がしっかりできた感じで、ぶれにくくなりました。", "マイナスのできごとに引きずられなくなり、人と自分の境界線を引けるようになりました。",
            "自己否定に悩んでいる方におすすめしたいです。"]),
          ("八神光希さん", "セッション", "お悩みの強さ  8 → 2",
           ["思い描く未来も結論も、いつも同じでした。", "今回は「本当にそうなる」と疑いなく思えて、心の奥の重いエネルギーが無くなった感じがします。",
            "1週間たっても気持ちが続いています。"])]
for i, (who, kind, score, lines_) in enumerate(voices):
    x = 0.7 + i * 6.05
    b = sh(s, x, 1.7, 5.85, 3.3, BG, BLUE, 1.25, shape=MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT)
    b.adjustments[0], b.adjustments[1] = -0.3, 0.62
    tx(s, x + 0.3, 1.85, 5.3, 0.5, score, size=16, color=DEEP, bold=True)
    tx(s, x + 0.3, 2.4, 5.3, 3.1, ["「" + lines_[0]] + lines_[1:-1] + [lines_[-1] + "」"], size=13.5, color=TXT, spacing=1.35)
    circle(s, x + 0.2, 5.55, 0.75, PALE, who[0], 18, DEEP)
    tx(s, x + 1.05, 5.55, 4.5, 0.75, [(who, 15, NAVY, True), (kind, 11, GT)], anchor=MID, spacing=1.0)

# ======================= 自分でもやりたい方へ =======================
SEC = "sch"
s = page("school", "保健室を、あなたの仕事に", "ラボラトーリオ・リナシータ 心体調律講座（企業のオンライン保健室 養成講座）", SEC)
import math
cx, cy, R = 3.55, 4.15, 1.85
five = [("体", "予防医学"), ("心", "NLP・言葉治療"), ("脳科学", "人が動くしくみ"), ("エネルギー", "タマラ"), ("コーチング", "アートシフト")]
for i, (n, d) in enumerate(five):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
    line(s, cx, cy, x, y, BLUE, 1.5)
circle(s, cx - 1.05, cy - 1.05, 2.1, NAVY, [("5つを", 14, WHITE, True), ("ひとつの", 14, WHITE, True), ("技術に", 14, WHITE, True)])
for i, (n, d) in enumerate(five):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
    sh(s, x - 0.8, y - 0.55, 1.6, 1.1, BG, BLUE, 1.5, shape=MSO_SHAPE.OVAL, lines=[(n, 13, NAVY, True), (d, 9.5, TXT)], spacing=1.0)
for j, (t, items, f) in enumerate([("こんな方へ", ["看護師・保健師・カウンセラーなど、人を支える仕事の方", "資格や経験を、働く人のために生かしたい方", "保健室を自分の地域で担いたい方"], DEEP),
                                   ("なぜ今か", ["2028年4月から、50人未満の会社もストレスチェックが義務に", "受けたあとを支える人が足りない", "小さな会社ほど、相談できる人が社内にいない"], TEAL)]):
    y = 1.7 + j * 2.6
    sh(s, 6.9, y, 5.7, 0.5, f, adj=0.3, lines=t, size=14, color=WHITE, bold=True)
    tx(s, 6.95, y + 0.55, 5.6, 1.9, bullets(items), size=13, color=TXT, spacing=1.25)

s = page("curri", "講座の内容（カリキュラム）", "月2回の講座で、「知っている」から「できている」へ。初級・中級・上級の積み上げ式です。", SEC)
cur = [("1か月目", "土台と安全", ["講座の目的・聴く姿勢", "日本の現状と法改正", "自己分析（プロファイリング）", "予防医学・問診票の読み方", "食事・睡眠・ストレス・運動"]),
       ("2か月目", "心と脳", ["スピリチュアルの全体像", "脳科学と人の行動", "思い込みの書き換え", "ChatGPT・保健室アプリ"]),
       ("3か月目", "セッションをつくる", ["言葉治療カウンセリング・NLP", "AI活用", "セッションの組み立て方", "ブランディング・集客・契約"]),
       ("4〜6か月目", "コーチング", ["アートシフトコーチング", "（7〜12回目）"])]
line(s, 0.9, 2.3, 12.4, 2.3, BLUE, 4)
for i, (m, th, items) in enumerate(cur):
    x = 0.7 + i * 3.0
    circle(s, x + 1.12, 1.95, 0.7, DEEP)
    tx(s, x, 2.75, 2.9, 0.4, m, size=15, color=DEEP, bold=True, align=CEN)
    sh(s, x + 0.05, 3.2, 2.8, 0.55, NAVY, adj=0.5, lines=th, size=14, color=WHITE, bold=True)
    tx(s, x + 0.1, 3.9, 2.75, 2.5, bullets(items), size=12.5, color=TXT, spacing=1.25)
tx(s, 0.7, 6.4, 11.9, 0.4, "料金・日程はお問い合わせください。", size=13, color=DEEP, bold=True, align=CEN)

s = page("students", "受講している人・受講したあと", "学んだ人が、それぞれの地域・分野で保健室を担っていきます。", SEC)
sh(s, 0.7, 1.8, 4.9, 3.4, BG, BLUE, 1.25)
sh(s, 0.7, 1.8, 4.9, 0.6, DEEP, adj=0.12, lines="いま受講している方（上級コース）", size=14, color=WHITE, bold=True)
tx(s, 0.95, 2.6, 4.5, 3.4, bullets(["看護師・保健師", "産業カウンセラー", "NPO法人の理事長"]), size=16, color=NAVY, spacing=1.5)
arrow(s, 5.8, 3.1, 1.2, 0.8)
sh(s, 7.2, 1.8, 5.4, 3.4, BG, BLUE, 1.25)
sh(s, 7.2, 1.8, 5.4, 0.6, TEAL, adj=0.12, lines="受講したあとにできること", size=14, color=WHITE, bold=True)
tx(s, 7.45, 2.6, 5.0, 3.4, bullets(["企業のオンライン保健室の担い手として、会社の面談・相談を受け持つ", "問診票・プロファイリングを使った個人セッション", "自分の強みを生かしたセッションをつくる"]), size=14.5, color=NAVY, spacing=1.4)

# ======================= 共通 =======================
SEC = "top"
s = page("me", "髙橋由香について", "看護師として命と向き合ってきた経験から、「出勤できなくなる前に」支える保健室をつくりました。", SEC)
sh(s, 0.7, 1.75, 3.6, 4.95, DEEP)
tx(s, 0.8, 2.0, 3.4, 0.8, "髙橋 由香", size=28, color=WHITE, bold=True, align=CEN)
tx(s, 0.85, 2.9, 3.3, 3.6, ["看護師（20年以上）", "ストレスチェック実施者", "（厚生労働大臣が定める研修 修了）", "海音式メソッド", "非常勤講師の経験", "北海道札幌市在住"],
   size=13, color=WHITE, align=CEN, spacing=1.45)
tx(s, 4.6, 1.75, 8.0, 0.45, "この仕事をしている理由", size=16, color=NAVY, bold=True)
why = ["私自身、がんで余命1年の宣告を受けた経験があります", "何度も死にかけてきたからこそ、「体が資本」を誰より知っています",
       "社員が元気になれば会社が元気に、会社が元気になれば家族も元気になる", "働く人が、心も体もイキイキと働き続けられる社会をつくりたい"]
for i, t in enumerate(why):
    y = 2.3 + i * 0.95
    circle(s, 4.65, y + 0.12, 0.55, BLUE, str(i + 1), 15)
    sh(s, 5.35, y, 7.25, 0.8, BG, lines=t, size=13.5, color=TXT, align=L)
sh(s, 4.6, 6.15, 8.0, 0.55, PALE, lines="予防医学・NLP心理学・プロファイリング・コーチング・言葉治療カウンセリングを統合", size=12, color=NAVY)

s = page("links", "ご案内リンク集・お問い合わせ", "スライドショーのとき、ボタンを押すとページが開きます。", SEC)
links = [("企業のオンライン保健室 ホームページ", "https://kokorocare.business/"),
         ("ストレスチェックの紹介ページ", "https://st.kokorocare.business/"),
         ("料金プランナー（年間費用がその場で出る）", "https://sc.kokorocare.business/planner"),
         ("仮申込み・お問い合わせ", "https://apply.kokorocare.business/apply"),
         ("お試し体験版（直接ご案内）", None),
         ("海音〜心体の調律〜（個人セッション）", "https://healing-kanon.com/")]
for i, (n, u) in enumerate(links):
    y = 1.7 + i * 0.75
    b = sh(s, 0.7, y, 11.9, 0.62, BG if u else GL, BLUE if u else None, 1)
    tx(s, 0.9, y, 6.0, 0.62, n, size=14, color=NAVY, bold=True, anchor=MID)
    t = tx(s, 6.9, y, 5.6, 0.62, u or "（URL確認中）", size=13, color=DEEP if u else GT, anchor=MID)
    if u:
        t.text_frame.paragraphs[0].runs[0].hyperlink.address = u
        b.click_action.hyperlink.address = u
sh(s, 0.7, 6.3, 11.9, 0.5, PALE, lines="企業のオンライン保健室　髙橋 由香　TEL 042-306-6630　／　info@kokorocare.business", size=13, color=NAVY, bold=True)

# ======================= 目次 =======================
def menu(k, title, lead, groups):
    m = MENU_SLIDES[k]
    frame(m, title, lead, k)
    for shp in list(m.shapes):
        if shp.has_text_frame and shp.text_frame.text == "≡ 目次":
            shp._element.getparent().remove(shp._element)
            LINKS[:] = [(o, kk) for (o, kk) in LINKS if o is not shp]
    rows = len(groups)
    rh = min(1.25, (5.2 - 0.15 * (rows - 1)) / rows)
    for gi, (gname, color, items) in enumerate(groups):
        y = 1.65 + gi * (rh + 0.15)
        sh(m, 0.7, y, 1.5, rh, color, lines=gname, size=14, color=WHITE, bold=True)
        n = 6
        w = (12.6 - 2.35 - 0.12 * (n - 1)) / n
        for bi, (lab, key) in enumerate(items):
            x = 2.35 + bi * (w + 0.12)
            link(sh(m, x, y, w, rh, WHITE, color, 2, lines=lab, size=13.5, color=NAVY, bold=True, spacing=1.0), key)


m = MENU_SLIDES["top"]
frame(m, "髙橋由香 ご案内ブック", None, "top", nav=False)
tx(m, 0.65, 1.15, 7.6, 1.6, ["お話の内容に合わせて、入口を選んでください。", "どのページからも、右上の「⌂ はじめ」でここに戻れます。"], size=15, color=DEEP, bold=True, spacing=1.4)
pic(m, IL.format(0), 9.05, 0.95, 3.55)
doors = [("会社の方へ", "企業のオンライン保健室\nストレスチェック", "menu_corp", DEEP),
         ("ご自身のために", "個人セッション\n海音〜心体の調律〜", "menu_ind", C("4F8FC9")),
         ("自分でもやりたい方へ", "保健室の担い手になる\n養成講座", "menu_sch", TEAL)]
for i, (t, d, k, f) in enumerate(doors):
    x = 0.7 + i * 2.8
    link(sh(m, x, 2.75, 2.65, 2.55, f, lines=[(t, 15, WHITE, True), ("", 6)] + [(l, 11, WHITE) for l in d.split("\n")], spacing=1.1), k)
link(sh(m, 0.7, 5.55, 4.1, 0.75, WHITE, BLUE, 2, lines="髙橋由香について", size=15, color=NAVY, bold=True), "me")
link(sh(m, 5.0, 5.55, 3.65, 0.75, WHITE, BLUE, 2, lines="リンク集・お問い合わせ", size=15, color=NAVY, bold=True), "links")
tx(m, 9.0, 4.6, 3.7, 1.5, ["企業のオンライン保健室", "看護師／ストレスチェック実施者", "髙橋 由香"], size=12, color=NAVY, align=CEN, spacing=1.3)

menu("corp", "会社の方へ｜目次", "見たいページを押すと飛びます。右上の「≡ 目次」でここに戻れます。", [
    ("保健室", DEEP, [("保健室とは", "about_hk"), ("こんなお悩みに", "worry"), ("保健室が\nすること", "do"),
                    ("大切に\nしていること", "policy"), ("事例", "cases"), ("髙橋由香\nについて", "me")]),
    ("ストレス\nチェック", C("4F8FC9"), [("1年の流れ", "sc0"), ("① 受ける前", "sc1"), ("準備の台帳\n20章", "ledger"),
                                   ("② 実施中", "sc2"), ("③ 受けたあと", "sc3"), ("届く・\n届かない", "privacy")]),
    ("一緒に\n使える", TEAL, [("毎週・毎月の\nチェック", "weekly"), ("心身バランス\nチェック", "balance"), ("プロファイ\nリング", "profile"),
                          ("社員教育", "edu"), ("プランと料金", "price"), ("お試し体験", "trial")]),
    ("その他", GT, [("リンク集・\nお問い合わせ", "links")]),
])
menu("ind", "ご自身のために｜目次", "見たいページを押すと飛びます。右上の「≡ 目次」でここに戻れます。", [
    ("メニュー", C("4F8FC9"), [("メニューと\n料金", "menu_list"), ("はじめての方の\n流れ", "first"), ("お客様の声", "voice")]),
    ("知る", TEAL, [("プロファイ\nリング", "profile"), ("心・体・性質\nで見る", "balance")]),
    ("その他", GT, [("髙橋由香\nについて", "me"), ("リンク集・\nお問い合わせ", "links")]),
])
menu("sch", "自分でもやりたい方へ｜目次", "見たいページを押すと飛びます。右上の「≡ 目次」でここに戻れます。", [
    ("講座", TEAL, [("保健室を\nあなたの仕事に", "school"), ("講座の内容", "curri"), ("受講している人", "students")]),
    ("保健室を\n知る", DEEP, [("保健室とは", "about_hk"), ("保健室が\nすること", "do"), ("事例", "cases"), ("ストレス\nチェック", "sc0")]),
    ("その他", GT, [("髙橋由香\nについて", "me"), ("リンク集・\nお問い合わせ", "links")]),
])

import copy
HY = "http://schemas.microsoft.com/office/drawing/2018/hyperlinkcolor"
for o, key in LINKS:
    o.click_action.target_slide = PAGES[key]
    # 文字にも同じ飛び先を付ける（編集画面でも Ctrl＋クリックで飛べる・文字色はそのまま）
    src = o._element.find(".//" + qn("p:cNvPr")).find(qn("a:hlinkClick"))
    for p_ in o.text_frame.paragraphs:
        for r in p_.runs:
            rPr = r._r.get_or_add_rPr()
            h = copy.deepcopy(src)
            ext = h.makeelement(qn("a:extLst"), {})
            e = ext.makeelement(qn("a:ext"), {"uri": "{A12FA001-AC4F-418D-AE19-62706E023703}"})
            c = e.makeelement("{%s}hlinkClr" % HY, {"val": "tx"}, nsmap={"ahyp": HY})
            e.append(c); ext.append(e); h.append(ext)
            rPr.append(h)

prs.save(OUT)
print(OUT, len(prs.slides))
