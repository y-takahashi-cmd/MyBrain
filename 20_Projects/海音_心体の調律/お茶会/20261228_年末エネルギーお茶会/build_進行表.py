"""講師用90分進行表（Word）"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "講師用90分進行表_v0.1.docx")
FONT = "BIZ UDPゴシック"
GOLD = RGBColor(0xA8, 0x7C, 0x1E)

d = Document()
sec = d.sections[0]
sec.left_margin = sec.right_margin = Cm(1.6)
sec.top_margin = sec.bottom_margin = Cm(1.5)
st = d.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)


def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol)
    tcPr.append(s)


def para(t, size=10.5, bold=False, color=None, align=None, after=4):
    p = d.add_paragraph()
    r = p.add_run(t)
    r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    return p


para("年末エネルギーお茶会「2027年、あなたは何を振り切る？」", 15, True, align=WD_ALIGN_PARAGRAPH.CENTER)
para("講師用　90分進行表", 12, True, GOLD, WD_ALIGN_PARAGRAPH.CENTER, 10)
para("日程：①12/28（月）9:00〜10:30　②12/29（火）9:00〜10:30　③12/30（水）20:30〜22:00　／Zoom・各回4名・無料", 10)

para("■ 始まる前の準備", 12, True, GOLD)
for t in ["□ 参加者の出生情報からプロファイリングを済ませ、一人ずつ「強み・手放したい思考・注ぐ方向・振り切りポイント」をメモしておく（資料は配らない・画面に出さない）",
          "□ アンケートのURLをコピーしておく（23枚目でZoomチャットに貼る）",
          "□ パワポをスライドショーで開き、ノート欄が見える発表者ビューにしておく",
          "□ 自分用のお茶・タイマー（1人10分を計る）",
          "□ 開始5分前にZoomを開け、入ってきた方に「お茶の準備をしてお待ちくださいね」"]:
    para(t, 10, after=2)

para("■ 進行表", 12, True, GOLD)
rows = [
    ("0:00", "9:00", "20:30", "1", "挨拶・自己紹介・今日の流れ／お名前と「今年いちばん頑張ったこと」", "3分", "1人20〜30秒。長い人は「あとで個別の時間に」"),
    ("0:03", "9:03", "20:33", "2", "2027年はどんな一年？（流される／流れをつくる）", "5分", "見立ては予測ではないと必ず言う。不安にさせない"),
    ("0:08", "9:08", "20:38", "3", "振り切るとは", "2分", "ここから15分は性質とブレーキの話"),
    ("0:10", "9:10", "20:40", "4", "アクセルとブレーキ", "3分", "「自分がよく踏むブレーキ」を番号で聞く"),
    ("0:13", "9:13", "20:43", "5", "エネルギーはどこに使われている？", "2分", "虫眼鏡のたとえ"),
    ("0:15", "9:15", "20:45", "6", "振り切る方向は人によって違う", "3分", "「これ私だ」を聞く"),
    ("0:18", "9:18", "20:48", "7", "能力を何％使えている？", "2分", "チャットに数字だけ"),
    ("0:20", "9:20", "20:50", "8", "変わりたいのに変われない理由", "2分", "責めずに「仕組み」を知る"),
    ("0:22", "9:22", "20:52", "9", "振り切る≠無謀", "1分", "ノートとペンを用意してもらう"),
    ("0:23", "9:23", "20:53", "10〜14", "書き出しワーク Q1〜Q5", "10分", "1問2分。Q4・Q5だけは必ず書いてもらう。書いている間は静かに待つ"),
    ("0:33", "9:33", "21:03", "15", "一人ひとりへのワンポイントアドバイス（1人10分×4名）", "40分", "①話せる答えを一つ ②強み ③手放したい思考 ④注ぐ方向 ⑤振り切りポイント。押したら⑤だけは必ず"),
    ("1:13", "10:13", "21:43", "16", "2027年 私の振り切り宣言＋最初の一歩", "5分", "言いたい人だけ。Zoomの拍手リアクション"),
    ("1:18", "10:18", "21:48", "17", "知ることと使いこなすことは違う", "2分", "「今日はここまで」＝階段の2段目"),
    ("1:20", "10:20", "21:50", "18", "可能性をもっと広げるために", "1分", "問いは読み上げるだけ"),
    ("1:21", "10:21", "21:51", "19", "ラボラトーリオ・リナシータ", "1分半", "決まっていない料金・日程は「個別にご説明します」"),
    ("1:22半", "10:22半", "21:52半", "20", "リナシータで目指す未来", "1分", "「必ず変われる」「収入が上がる」とは言わない"),
    ("1:23半", "10:23半", "21:53半", "21", "本気で変わりたい方へ（個別説明・タマラの案内）", "1分", "アンケートで「個別に説明」を選んでもらう。強くすすめない"),
    ("1:24半", "10:24半", "21:54半", "22", "最後のメッセージ", "30秒", "ゆっくり間をとって読む"),
    ("1:25", "10:25", "21:55", "23", "アンケートのお願い", "5分", "すぐにZoomチャットへURL。書き終わった方から退出"),
    ("1:30", "10:30", "22:00", "", "終了", "", "よいお年を！"),
]
heads = ["経過", "朝の回", "夜の回", "スライド", "内容", "時間", "由香さんのポイント"]
widths = [Cm(1.3), Cm(1.5), Cm(1.5), Cm(1.5), Cm(5.4), Cm(1.3), Cm(5.6)]
tb = d.add_table(rows=1, cols=len(heads))
tb.style = "Table Grid"
for i, h in enumerate(heads):
    c = tb.rows[0].cells[i]
    c.text = h
    c.paragraphs[0].runs[0].bold = True
    shade(c, "E9CF8A")
for r in rows:
    cells = tb.add_row().cells
    for i, v in enumerate(r):
        cells[i].text = v
    if r[3] == "15":
        for c in cells:
            shade(c, "F7EFDD")
for row in tb.rows:
    for i, w in enumerate(widths):
        row.cells[i].width = w
        for p in row.cells[i].paragraphs:
            for run in p.runs:
                run.font.size = Pt(9.5)

para("", after=2)
para("■ 時間の合計", 12, True, GOLD)
para("挨拶・2027年 8分／振り切る・性質・ブレーキ 15分／書き出しワーク 10分／個別アドバイス 40分／宣言 5分／リナシータ・まとめ 7分／アンケート 5分　＝　90分", 10)
para("■ 時間が押したときの調整", 12, True, GOLD)
for t in ["・スライド5・8・18は話を短くして、図を見せるだけにしてよい",
          "・個別アドバイスは1人10分を守る（タイマー）。話し足りない方には「続きはアンケートで個別に」",
          "・アンケートの5分は削らない（ここで個別説明の希望をもらうため）",
          "・参加が3名以下の回は、個別を1人12〜13分にするか、宣言の時間を長くとる"]:
    para(t, 10, after=2)
para("■ 守ること", 12, True, GOLD)
for t in ["・エネルギーの見立ては予測として断定しない／怖がらせない",
          "・出生情報・個人の悩みは画面に出さない。話したくないことは聞かない",
          "・リナシータは「興味のある方に個別説明」まで。その場で申込みを迫らない",
          "・料金・日程・人数は決まっているものだけ話す"]:
    para(t, 10, after=2)
d.save(OUT)
print(OUT)
