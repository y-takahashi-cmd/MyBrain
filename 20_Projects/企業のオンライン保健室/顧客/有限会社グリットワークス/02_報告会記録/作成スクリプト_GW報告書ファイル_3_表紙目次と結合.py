# -*- coding: utf-8 -*-
"""
有限会社グリットワークス 報告書ファイル（2026年5月〜12月）
3. 表紙・目次・予定表・利き脳を作成し、一冊に結合する
   先に 1_材料準備.py と 2_関係図.py を実行しておくこと。

  00_INDEX.pdf                 表紙（目次）※サステナ版の形
  03_個人のプロファイリング.pdf  目次ページ＋5名×6枚
  04_セッション予定表.pdf
  06_利き脳.pdf                 結果のみ（勇・誠・義・礼の説明文は載せない）
  有限会社グリットワークス様_報告書ファイル_2026年5-12月.pdf
     ＝ 00〜07を結合。目次・プロファイリング目次から各ページへジャンプ。しおり付き。
"""
import os
import fitz  # PyMuPDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

GW = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\顧客\有限会社グリットワークス"
KARTE = os.path.join(GW, "01_メンバーカルテ")
OUT = os.path.join(GW, "02_報告会記録")
FINAL = os.path.join(OUT, "有限会社グリットワークス様_報告書ファイル_2026年5-12月.pdf")

COMPANY = "有限会社グリットワークス"
PERIOD = "2026年5月〜12月"
REPORTER = "髙橋 由香"

pdfmetrics.registerFont(TTFont("JP", r"C:\Windows\Fonts\BIZ-UDGothicR.ttc", subfontIndex=0))
pdfmetrics.registerFont(TTFont("JPB", r"C:\Windows\Fonts\BIZ-UDGothicB.ttc", subfontIndex=0))

# CLOUDPOWER Palette（水色 #74B2E0 基調）
NAVY = HexColor("#1A3A5C")
BLUE800 = HexColor("#245180")
BLUE700 = HexColor("#2E6BA6")
BLUE400 = HexColor("#74B2E0")
BLUE100 = HexColor("#D6E9F5")
BLUE50 = HexColor("#F2F8FC")
GRAY = HexColor("#666666")
TEXT = HexColor("#333333")
GRAD = ["#1A3A5C", "#245180", "#2E6BA6", "#3D7DB8", "#4A8CC4", "#5A9BC7", "#74B2E0"]

# メンバー（渥美さんは退職のため載せない）
MEMBERS = [
    # 氏名, 役職, プロファイリングPDF, 利き脳, 次回予定, 備考
    ("大関 謙吾", "社長", "大関謙吾プロファイリング.pdf", "義", "随時（対面）", ""),
    ("文屋 伴張", "メンバー", "文屋伴張プロファイリング.pdf", "未判定", "2027年1月6日 18:30", "Zoom"),
    ("林 範世", "メンバー", "林範世プロファイリング.pdf", "義", "2026年12月後半〜2027年1月初め", "来年の目標設定"),
    ("藤井 和子", "メンバー", "藤井和子プロファイリング.pdf", "未判定", "2027年1月ごろ", ""),
    ("小藪 麗奈", "メンバー", "小藪麗奈プロファイリング.pdf", "未判定", "未定", ""),
]

# セクション定義（番号, 見出し, サブ, ファイル）
SECTIONS = [
    ("01", "総括報告書", "2026年5月〜12月の総括", "01_総括報告書.pdf"),
    ("02", "関係図", "パワーカラー関係図・思考パターン・役割マッピング", "02_関係図.pdf"),
    ("03", "個人のプロファイリング", "5名のプロファイリング（クリックで個人へ）", "03_個人のプロファイリング.pdf"),
    ("04", "セッション予定表", "メンバー別の次回セッション予定", "04_セッション予定表.pdf"),
    ("05", "健康診断について", "法令上の義務・管理担当者の役割・管理方法", "05_健康診断について.pdf"),
    ("06", "利き脳診断", "全員の利き脳診断結果", "06_利き脳.pdf"),
    ("07", "集団分析（2026年10月）", "ストレスチェック集団分析報告書", "07_集団分析.pdf"),
]

A4W, A4H = A4


def header_band(c, title, sub_lines, height=170):
    c.setFillColor(NAVY)
    c.rect(0, A4H - height, A4W, height, stroke=0, fill=1)
    c.setFillColor(BLUE400)
    c.rect(0, A4H - height - 4, A4W, 4, stroke=0, fill=1)
    y = A4H - 48
    for i, (txt, font, size, col) in enumerate(sub_lines):
        c.setFillColor(col)
        c.setFont(font, size)
        c.drawCentredString(A4W / 2, y, txt)
        y -= size + 12


def footer(c, text="企業のオンライン保健室　｜　" + REPORTER):
    c.setFillColor(NAVY)
    c.setFont("JP", 8.5)
    c.drawCentredString(A4W / 2, 32, text)


def page_bg(c, w=A4W, h=A4H):
    c.setFillColor(BLUE50)
    c.rect(0, 0, w, h, stroke=0, fill=1)


# ---------------------------------------------------------------- 00 表紙
def make_index(path, page_of):
    """page_of: {番号: 結合後のページ番号(1始まり)} / 戻り値: ボタンの矩形(番号→fitz座標)"""
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f"{COMPANY}様 報告書ファイル")
    page_bg(c)
    header_band(c, "", [
        ("企業のオンライン保健室", "JP", 13, white),
        ("報告書ファイル", "JPB", 24, white),
        (f"{COMPANY} 様　｜　{PERIOD}", "JP", 12, white),
        (f"報告者　{REPORTER}", "JP", 10.5, BLUE100),
        ("項目をクリックすると各資料に移動します", "JP", 9, BLUE100),
    ], height=215)
    rects = {}
    x0, bw, bh, gap = 60, A4W - 120, 56, 14
    y = A4H - 215 - 40 - bh
    for i, (no, title, sub, _) in enumerate(SECTIONS):
        c.setFillColor(HexColor(GRAD[i]))
        c.roundRect(x0, y, bw, bh, 6, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("JP", 10)
        c.drawCentredString(x0 + 24, y + bh / 2 - 4, no)
        c.setStrokeColor(white)
        c.setLineWidth(1.2)
        c.line(x0 + 46, y + 8, x0 + 46, y + bh - 8)
        c.setFont("JPB", 15)
        c.drawString(x0 + 60, y + bh - 24, title)
        c.setFont("JP", 8.5)
        c.drawString(x0 + 60, y + 12, sub)
        c.setFont("JP", 9.5)
        c.drawRightString(x0 + bw - 40, y + bh / 2 - 4, f"p. {page_of[no]}")
        c.setFont("JPB", 12)
        c.drawRightString(x0 + bw - 18, y + bh / 2 - 5, "▶")
        rects[no] = fitz.Rect(x0, A4H - (y + bh), x0 + bw, A4H - y)
        y -= bh + gap
    footer(c)
    c.showPage()
    c.save()
    return rects


# ---------------------------------------------------------------- 03 プロファイリング目次
def make_profiling_index(path, start_pages):
    c = canvas.Canvas(path, pagesize=A4)
    page_bg(c)
    header_band(c, "", [
        ("個人プロファイリング", "JPB", 20, white),
        (f"{COMPANY} 様　｜　{PERIOD}", "JP", 11, white),
        ("名前をクリックすると各プロファイリングに移動します", "JP", 9, BLUE100),
    ], height=150)
    rects = []
    x0, bw, bh, gap = 60, A4W - 120, 48, 12
    y = A4H - 150 - 40
    # 見出し行
    c.setFillColor(GRAY)
    c.setFont("JP", 9)
    c.drawString(x0 + 18, y, "No.")
    c.drawString(x0 + 70, y, "役職")
    c.drawString(x0 + 170, y, "氏名（敬称略）")
    c.drawRightString(x0 + bw - 40, y, "ページ")
    y -= 14 + bh
    grad = ["#1A3A5C", "#245180", "#2E6BA6", "#4A8CC4", "#74B2E0"]
    for i, m in enumerate(MEMBERS):
        c.setFillColor(HexColor(grad[i]))
        c.roundRect(x0, y, bw, bh, 6, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("JP", 10)
        c.drawString(x0 + 22, y + bh / 2 - 4, str(i + 1))
        c.drawString(x0 + 70, y + bh / 2 - 4, m[1])
        c.setFont("JPB", 15)
        c.drawString(x0 + 170, y + bh / 2 - 6, f"{m[0]}さん")
        c.setFont("JP", 9.5)
        c.drawRightString(x0 + bw - 40, y + bh / 2 - 4, f"p. {start_pages[i]}")
        c.setFont("JPB", 12)
        c.drawRightString(x0 + bw - 18, y + bh / 2 - 5, "▶")
        rects.append(fitz.Rect(x0, A4H - (y + bh), x0 + bw, A4H - y))
        y -= bh + gap
    footer(c)
    c.showPage()
    c.save()
    return rects


# ---------------------------------------------------------------- 04 セッション予定表
def make_schedule(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setFillColor(BLUE700)
    c.setFont("JP", 8.5)
    c.drawRightString(A4W - 50, A4H - 36, "海音〜心体の調律〜　髙橋由香")
    c.setFillColor(TEXT)
    c.setFont("JPB", 16)
    c.drawString(50, A4H - 80, "企業のオンライン保健室　セッション予定表")
    c.setStrokeColor(BLUE400)
    c.setLineWidth(2)
    c.line(50, A4H - 90, A4W - 50, A4H - 90)

    # 基本情報
    x0, w = 50, A4W - 100
    y = A4H - 130
    rows = [("会社名", f"{COMPANY} 様"), ("対象期間", PERIOD), ("報告者", REPORTER)]
    c.setLineWidth(0.6)
    c.setStrokeColor(HexColor("#999999"))
    for k, v in rows:
        c.setFillColor(BLUE100)
        c.rect(x0, y, 90, 24, stroke=1, fill=1)
        c.setFillColor(white)
        c.rect(x0 + 90, y, w - 90, 24, stroke=1, fill=1)
        c.setFillColor(TEXT)
        c.setFont("JP", 10)
        c.drawString(x0 + 10, y + 8, k)
        c.drawString(x0 + 100, y + 8, v)
        y -= 24

    y -= 36
    c.setFont("JPB", 11)
    c.drawString(x0, y, "【メンバー別　次回セッション予定】")
    y -= 14
    cols = [("氏名（敬称略）", 130), ("次回セッション", 230), ("備考", w - 360)]
    rh = 26
    y -= rh
    cx = x0
    for name, cw in cols:
        c.setFillColor(BLUE800)
        c.rect(cx, y, cw, rh, stroke=1, fill=1)
        c.setFillColor(white)
        c.setFont("JPB", 10)
        c.drawCentredString(cx + cw / 2, y + 9, name)
        cx += cw
    for i, m in enumerate(MEMBERS):
        y -= rh
        vals = [m[0], m[4], m[5] or "—"]
        cx = x0
        for j, (name, cw) in enumerate(cols):
            c.setFillColor(BLUE50 if i % 2 == 0 else white)
            c.rect(cx, y, cw, rh, stroke=1, fill=1)
            c.setFillColor(TEXT)
            c.setFont("JPB" if j == 0 else "JP", 10)
            if j == 0:
                c.drawCentredString(cx + cw / 2, y + 9, vals[j])
            else:
                c.drawString(cx + 10, y + 9, vals[j])
            cx += cw
    y -= 22
    c.setFillColor(GRAY)
    c.setFont("JP", 8.5)
    c.drawString(x0, y, "※ 未定の方は、日程が決まり次第お知らせいたします。")
    c.setFillColor(BLUE700)
    c.setFont("JP", 8.5)
    c.drawRightString(A4W - 50, 36, "海音〜心体の調律〜　髙橋由香")
    c.showPage()
    c.save()


# ---------------------------------------------------------------- 06 利き脳
def make_kikinou(path):
    W, H = landscape(A4)
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setFillColor(BLUE50)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.rect(0, H - 70, W, 70, stroke=0, fill=1)
    c.setFillColor(BLUE400)
    c.rect(0, H - 74, W, 4, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("JPB", 20)
    c.drawCentredString(W / 2, H - 38, "利き脳診断　結果")
    c.setFont("JP", 9.5)
    c.setFillColor(BLUE100)
    c.drawCentredString(W / 2, H - 58, f"{COMPANY} 様　｜　{PERIOD}")

    # 左：4マス（勇・誠・義・礼）に名前を配置
    quad = {"勇": ("#C62828", "#FFEBEE"), "誠": ("#1565C0", "#E3F2FD"),
            "義": ("#2E7D32", "#E8F5E9"), "礼": ("#F9A825", "#FFFDE7")}
    pos = {"勇": (0, 1), "誠": (1, 1), "義": (0, 0), "礼": (1, 0)}
    qx, qy, qs, g = 50, 80, 175, 10
    for k, (col, bg) in quad.items():
        cx_, cy_ = pos[k]
        x = qx + cx_ * (qs + g)
        y = qy + cy_ * (qs + g)
        c.setFillColor(HexColor(bg))
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(2)
        c.roundRect(x, y, qs, qs, 8, stroke=1, fill=1)
        c.setFillColor(HexColor(col))
        c.roundRect(x, y + qs - 40, qs, 40, 8, stroke=0, fill=1)
        c.rect(x, y + qs - 40, qs, 12, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("JPB", 20)
        c.drawCentredString(x + qs / 2, y + qs - 30, k)
        names = [m[0] for m in MEMBERS if m[3] == k]
        c.setFillColor(TEXT)
        c.setFont("JPB", 13)
        ny = y + qs - 72
        for n in names:
            c.drawCentredString(x + qs / 2, ny, f"{n}さん")
            ny -= 26
        if not names:
            c.setFont("JP", 10)
            c.setFillColor(GRAY)
            c.drawCentredString(x + qs / 2, ny, "—")

    # 右：一覧表
    tx, tw = 470, W - 470 - 50
    y = H - 120
    c.setFillColor(TEXT)
    c.setFont("JPB", 12)
    c.drawString(tx, y, "【全員の利き脳診断結果】")
    y -= 14
    cols = [("No.", 40), ("氏名（敬称略）", 150), ("利き脳", tw - 190)]
    rh = 30
    y -= rh
    cx = tx
    c.setStrokeColor(HexColor("#999999"))
    c.setLineWidth(0.6)
    for name, cw in cols:
        c.setFillColor(BLUE800)
        c.rect(cx, y, cw, rh, stroke=1, fill=1)
        c.setFillColor(white)
        c.setFont("JPB", 10.5)
        c.drawCentredString(cx + cw / 2, y + 11, name)
        cx += cw
    for i, m in enumerate(MEMBERS):
        y -= rh
        vals = [str(i + 1), m[0], m[3]]
        cx = tx
        for j, (name, cw) in enumerate(cols):
            c.setFillColor(BLUE50 if i % 2 == 0 else white)
            c.rect(cx, y, cw, rh, stroke=1, fill=1)
            v = vals[j]
            if j == 2 and v in quad:
                c.setFillColor(HexColor(quad[v][0]))
                c.setFont("JPB", 13)
            elif j == 2:
                c.setFillColor(GRAY)
                c.setFont("JP", 10.5)
            else:
                c.setFillColor(TEXT)
                c.setFont("JPB" if j == 1 else "JP", 11)
            c.drawCentredString(cx + cw / 2, y + 10, v)
            cx += cw
    y -= 24
    c.setFillColor(GRAY)
    c.setFont("JP", 9)
    c.drawString(tx, y, "※ 未判定＝まだ診断を行っていない方です。")
    c.drawString(tx, y - 16, "※ 判定方法：指組み（インプット）・腕組み（アウトプット）の組み合わせ")
    c.setFillColor(NAVY)
    c.setFont("JP", 8.5)
    c.drawCentredString(W / 2, 24, "企業のオンライン保健室　｜　" + REPORTER)
    c.showPage()
    c.save()


# ================================================================ 組み立て
def p(name):
    return os.path.join(OUT, name)


make_schedule(p("04_セッション予定表.pdf"))
make_kikinou(p("06_利き脳.pdf"))

# 各部品のページ数
prof_docs = [fitz.open(os.path.join(KARTE, m[2])) for m in MEMBERS]
counts = {
    "01": fitz.open(p("01_総括報告書.pdf")).page_count,
    "02": fitz.open(p("02_関係図.pdf")).page_count,
    "03": 1 + sum(d.page_count for d in prof_docs),
    "04": 1,
    "05": fitz.open(p("05_健康診断について.pdf")).page_count,
    "06": 1,
    "07": fitz.open(p("07_集団分析.pdf")).page_count,
}
page_of = {}
cur = 2  # 1ページ目は表紙
for no, *_ in SECTIONS:
    page_of[no] = cur
    cur += counts[no]
TOTAL = cur - 1
prof_start = []
cur = page_of["03"] + 1
for d in prof_docs:
    prof_start.append(cur)
    cur += d.page_count

index_rects = make_index(p("00_INDEX.pdf"), page_of)

# 03（目次＋5名）
tmp_idx = p("_03_目次_tmp.pdf")
prof_rects = make_profiling_index(tmp_idx, prof_start)
d03 = fitz.open(tmp_idx)
for d in prof_docs:
    d03.insert_pdf(d)
# 03単体でも目次から飛べるようにリンク
for i, r in enumerate(prof_rects):
    d03[0].insert_link({"kind": fitz.LINK_GOTO, "from": r, "page": prof_start[i] - page_of["03"], "to": fitz.Point(0, 0)})
d03.save(p("03_個人のプロファイリング.pdf"), garbage=3, deflate=True)
d03.close()
os.remove(tmp_idx)

# 結合
book = fitz.open()
for name in ["00_INDEX.pdf"] + [s[3] for s in SECTIONS]:
    book.insert_pdf(fitz.open(p(name)))
assert book.page_count == TOTAL, (book.page_count, TOTAL)

# 03の目次ページに付いたリンクは insert_pdf で消えることがあるので付け直す
pi = page_of["03"] - 1
for l in book[pi].get_links():
    book[pi].delete_link(l)
for i, r in enumerate(prof_rects):
    book[pi].insert_link({"kind": fitz.LINK_GOTO, "from": r, "page": prof_start[i] - 1, "to": fitz.Point(0, 0)})
# 表紙の目次リンク
for no, r in index_rects.items():
    book[0].insert_link({"kind": fitz.LINK_GOTO, "from": r, "page": page_of[no] - 1, "to": fitz.Point(0, 0)})

# しおり
toc = [[1, "表紙・目次", 1]]
for no, title, _, _ in SECTIONS:
    toc.append([1, f"{no} {title}", page_of[no]])
    if no == "03":
        for i, m in enumerate(MEMBERS):
            toc.append([2, f"{m[0]}さん", prof_start[i]])
book.set_toc(toc)
book.set_metadata({"title": f"{COMPANY}様 報告書ファイル {PERIOD}", "author": REPORTER})
book.save(FINAL, garbage=3, deflate=True)
print("保存完了:", FINAL, book.page_count, "ページ")
print("ページ:", page_of, "プロファイリング開始:", prof_start)
