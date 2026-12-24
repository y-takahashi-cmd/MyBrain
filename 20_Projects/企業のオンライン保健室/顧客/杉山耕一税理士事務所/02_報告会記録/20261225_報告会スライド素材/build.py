import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), '杉山耕一税理士事務所様_報告会スライド_20261225_v0.1.pptx')
if os.path.exists(OUT):
    sys.exit('同じ名前のファイルがあるので中止')
C = lambda h: RGBColor.from_string(h)
NAVY, DEEP, BLUE, GRAY, PALE, WHITE, GOLD = '1A3A5C', '2E6BA6', '74B2E0', '4A4A4A', 'F2F8FC', 'FFFFFF', 'F0AD00'

p = Presentation()
p.slide_width, p.slide_height = Inches(13.333), Inches(7.5)

def slide(note):
    s = p.slides.add_slide(p.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = C(PALE)
    s.notes_slide.notes_text_frame.text = note
    return s

def box(s, x, y, w, h, fill=WHITE, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    b = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    b.fill.solid(); b.fill.fore_color.rgb = C(fill); b.shadow.inherit = False
    if line: b.line.color.rgb = C(line); b.line.width = Pt(2)
    else: b.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0] = 0.06
    return b

def text(s, x, y, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    for i, (t, sz, col, bold) in enumerate(lines):
        q = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        q.alignment = align; q.line_spacing = 1.2
        r = q.add_run(); r.text = t; f = r.font
        f.size = Pt(sz); f.bold = bold; f.color.rgb = C(col); f.name = 'Meiryo'
        ea = r._r.get_or_add_rPr().makeelement(qn('a:ea'), {'typeface': 'Meiryo'})
        r._r.get_or_add_rPr().append(ea)

def pic(s, name, x, y, w, h, top=0.5):
    path = os.path.join(HERE, name)
    iw, ih = Image.open(path).size
    tr, ir = w / h, iw / ih
    a = s.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    if ir > tr: a.crop_left = a.crop_right = (1 - tr / ir) / 2
    else:
        cut = 1 - ir / tr; a.crop_top = cut * top; a.crop_bottom = cut * (1 - top)

def head(s, t):
    box(s, 0, 0, 13.333, 0.18, BLUE, shape=MSO_SHAPE.RECTANGLE)
    text(s, 0.7, 0.45, 12, 0.9, [(t, 32, NAVY, True)])

def question(img, q, note, top=0.5):
    s = slide(note)
    pic(s, img, 0, 0, 13.333, 3.4, top)
    text(s, 0.7, 3.5, 11.9, 1.2, [(q, 36, NAVY, True)], PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    box(s, 1.2, 4.85, 10.93, 2.2, WHITE, BLUE)
    text(s, 1.4, 4.9, 6, 0.5, [('先生の言葉', 14, DEEP, True)])
    text(s, 1.5, 5.4, 10.3, 1.5, [('　', 24, NAVY, False)])

C_ = PP_ALIGN.CENTER; M = MSO_ANCHOR.MIDDLE

# 1 表紙
s = slide('''先生、今日はお時間をいただきありがとうございます。
この3か月のご報告は短くお伝えして、今日は「これからの事務所のこと」を先生とお話ししたいと思っています。

※先生が移動中で画面を見られない時は、このノートを見ながら声だけで進めます。''')
pic(s, 'cover.png', 0, 0, 13.333, 7.5)
box(s, 0.6, 2.1, 7.4, 3.2, WHITE)
text(s, 0.95, 2.35, 6.8, 2.8, [('10〜12月のご報告と', 34, NAVY, True), ('これからの事務所のこと', 34, NAVY, True),
     ('杉山耕一税理士事務所様', 18, DEEP, True), ('2026年12月25日　髙橋 由香', 16, GRAY, False)])

# 2 今日の流れ
s = slide('''今日はこの順番でお話しします。
ご報告は最初に短くお伝えします。そのあとは、先生のお考えをたくさん聴かせてください。

※「気になる人だけ先に」と言われたら、3枚目をすぐ話して4枚目へ。''')
head(s, '今日の流れ')
items = [('1', 'ご報告', '3か月で\n見えたこと'), ('2', '理念', '何のための\n事務所か'), ('3', '役割と評価', '誰に何を任せ\n何を認めるか'), ('4', '最初の一歩', '年明けに\n始めること')]
for i, (n, a, b) in enumerate(items):
    x = 0.7 + i * 3.1
    box(s, x, 2.2, 2.6, 3.4, NAVY if n == '2' else WHITE, BLUE)
    c1, c2 = (WHITE, WHITE) if n == '2' else (NAVY, GRAY)
    text(s, x, 2.4, 2.6, 3.0, [(n, 30, BLUE, True), (a, 24, c1, True)] + [(l, 18, c2, False) for l in b.split('\n')], C_, M)
    if i < 3:
        box(s, x + 2.66, 3.7, 0.38, 0.4, BLUE, shape=MSO_SHAPE.RIGHT_ARROW)

# 3 ご報告
s = slide('''10〜12月は8名の方とお話ししました。体調を大きく崩している方はいません。
「仕事にやりがいがある」「事務所の雰囲気がよい」という声が多かったです。
一方で、長く勤めている方ほど、まとめ役・確認・新しい方への指導が重なって、時間が足りなくなっています。

【守秘】ここでは個人名を出さない。「誰のこと？」と聞かれたら「何人かのお話から見えてきたことです」。
名前の入った話は、報告書に書いてある範囲まで。''')
head(s, '8名とお話しして、見えたこと')
box(s, 0.7, 1.7, 5.8, 3.4, WHITE, BLUE)
text(s, 1.0, 1.9, 5.2, 3.0, [('よいところ', 20, DEEP, True), ('仕事にやりがいがある', 26, NAVY, True), ('事務所の雰囲気がよい', 26, NAVY, True), ('体調を大きく崩している方はいません', 16, GRAY, False)], C_, M)
box(s, 6.83, 1.7, 5.8, 3.4, WHITE, GOLD)
text(s, 7.13, 1.9, 5.2, 3.0, [('気になるところ', 20, DEEP, True), ('長く勤めている方に', 26, NAVY, True), ('負担が集まっている', 26, NAVY, True), ('まとめ役・確認・新しい方への指導', 16, GRAY, False)], C_, M)
box(s, 0.7, 5.5, 11.93, 1.2, NAVY)
text(s, 0.7, 5.5, 11.93, 1.2, [('人が増えた今は、先生の頭の中を「見える形」にする時期', 26, WHITE, True)], C_, M)

# 4 理念
question('rinen.png', '何のための事務所ですか？', '''【ここが今日の中心。ゆっくり聴く。沈黙も待つ】
「先生の事務所は、何のためにある事務所ですか？」

答えにくそうなら、一つずつ聞く。
・どうして独立して、ご自分の事務所を作ろうと思われたんですか？
・この事務所がなくなったら、お客さまは何に一番困りますか？
・お客さまに、どんな事務所だと言われたいですか？

「5年後は残業なし」「少人数で給料を上げる」が出たら、それは働き方の目標。
→「それは、何のためですか？」ともう一つ奥を聞く。

先生の言葉は、まとめずにそのまま枠に打ち込む。''')

# 5 理念→役割→評価
s = slide('''今、先生が話してくださった「何のために」が土台になります。
土台が決まると、誰に何を任せるかが決まって、何を評価するかも決まります。
「5年後は残業なし」も、この土台とつながって初めて、皆さんに意味が伝わります。
「今のお話、皆さんに話されたことはありますか？」

※面談でも「先生から直接言ってほしい」という声が出ています（名前は出さない）。''')
head(s, '「何のために」が決まると、次が決まる')
for i, (a, b, f, c1, c2) in enumerate([('理念', '何のための事務所か', NAVY, WHITE, WHITE), ('役割', '誰に何を任せるか', BLUE, NAVY, NAVY), ('評価', '何を認めるか', WHITE, NAVY, GRAY)]):
    x, h = 0.9 + i * 3.95, 2.4 + i * 0.85
    box(s, x, 6.6 - h, 3.65, h, f, BLUE)
    text(s, x, 6.6 - h, 3.65, h, [(a, 34, c1, True), (b, 20, c2, False)], C_, M)

# 6 役割
s = slide('''「その事務所にするために、誰に何を任せたいですか？」
「担当表に載っていない仕事は、誰が何時間くらいしていると思われますか？」

一緒に表を埋める。全部埋まらなくて大丈夫。「分からない」も大事な答え。

伝えたいこと：
・任命して、その時間も仕事として数える。
・役割を足すなら、その分の担当を減らすところまでがセット。任命だけだと負担が増える。

【守秘】先生から名前が出ても「その方がこう言っていました」とは言わない。''')
head(s, 'その役割は、誰の仕事になっていますか？')
rows, cols = 5, 4
g = s.shapes.add_table(rows, cols, Inches(0.7), Inches(1.6), Inches(11.93), Inches(4.2))
tb = g.table
for j, w in enumerate([3.9, 2.8, 2.43, 2.8]): tb.columns[j].width = Inches(w)
data = [['担当表に載りにくい仕事', '誰に任せる？', '月に何時間？', '代わりに減らす仕事'], ['チームのまとめ役'], ['仕上がりの確認'], ['新しい方への指導'], ['ルール・仕組みづくり']]
for i in range(rows):
    for j in range(cols):
        c = tb.cell(i, j); c.vertical_anchor = M
        c.fill.solid(); c.fill.fore_color.rgb = C(NAVY if i == 0 else WHITE if i % 2 else 'E3F0FA')
        r = c.text_frame.paragraphs[0].add_run(); r.text = data[i][j] if j < len(data[i]) else ' '
        r.font.size = Pt(18 if i == 0 else 22); r.font.name = 'Meiryo'; r.font.bold = i == 0 or j == 0
        r.font.color.rgb = C(WHITE if i == 0 else NAVY)
text(s, 0.7, 6.1, 11.93, 0.8, [('任せる時は、その時間も「仕事」として数える', 26, DEEP, True)], C_, M)

# 7 評価
question('yakuwari.png', 'この事務所では、何を頑張ると認められますか？', '''「社員さんから見て、何を頑張ると認めてもらえる事務所ですか？」
「評価の決まりのようなものは、今ありますか？」
「まとめ役や新しい方への指導も、評価に入っていますか？」

今日は「あるかどうか」を聴くだけでよい。制度づくりの話には入らない。
試験の合否とは別に、仕事での成長を言葉で伝えることは、今日からでもできる。
例：「〇〇の対応、助かった」''', 0.1)

# 8 最初の一歩
question('ippo.png', '年明けに、まず一つ始めるなら？', '''「今日お話しした中で、年明けにまず一つ始めるなら、どれにしますか？」
先生の口から一つ出たら、今日は成功。こちらから決めない。
「いつ、どの場面で始めますか？」まで聞く。

出てこない時だけ、例を出す。
・年明けのミーティングで「何のための事務所か」を先生の言葉で話す
・まとめ役を一人決めて、その分の担当を減らす
・長く勤めている方全員と、月1回15分話す''')

# 9 これから
s = slide('''今は繁忙期なので、全部を一度にする必要はありません。
今は、任せる人を決めて、その分の担当を減らすだけ。
評価の形づくりは、確定申告が終わってからで十分です。
「この進め方で、先生のご負担は大丈夫そうですか？」

最後に：
「今日お話しして、一番残ったことは何ですか？」''')
head(s, '一度に全部でなくて大丈夫です')
for i, (a, b, d) in enumerate([('年明け', '理念を話す', '先生の言葉で、皆さんに'), ('確定申告まで', '役割を決める', 'その分の担当を減らす'), ('確定申告のあと', '評価を形にする', '頑張りが伝わる仕組みに')]):
    x = 0.7 + i * 4.15
    box(s, x, 1.8, 3.63, 0.8, [NAVY, DEEP, BLUE][i])
    text(s, x, 1.8, 3.63, 0.8, [(a, 22, WHITE if i < 2 else NAVY, True)], C_, M)
    box(s, x, 2.7, 3.63, 2.3, WHITE, BLUE)
    text(s, x, 2.7, 3.63, 2.3, [(b, 27, NAVY, True), (d, 17, GRAY, False)], C_, M)
    if i < 2: box(s, x + 3.7, 3.65, 0.38, 0.4, BLUE, shape=MSO_SHAPE.RIGHT_ARROW)
text(s, 0.7, 5.5, 11.93, 1.2, [('保健室は、皆さんの心と体を支えながら伴走します', 24, DEEP, True)], C_, M)

p.save(OUT)
print(OUT)
