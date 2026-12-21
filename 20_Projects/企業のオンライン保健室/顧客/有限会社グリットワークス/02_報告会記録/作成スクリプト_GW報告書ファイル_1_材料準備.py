# -*- coding: utf-8 -*-
"""
有限会社グリットワークス 報告書ファイル（2026年5月〜12月）
1. 材料準備
  - Downloads のプロファイリングPDF（5名）を 01_メンバーカルテ へコピー（元は消さない）
  - 総括報告書 v0.4 / 健康診断について をWord COMでPDF化
    ※開いているWordを邪魔しないよう、一時フォルダへコピーしたものを ReadOnly で開き、
      その文書だけ Close(False)。Application.Quit はしない。
  - ストレスチェック集団分析PDFを 07_集団分析.pdf としてコピー
"""
import os, shutil, tempfile, unicodedata
import win32com.client

BASE = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室"
GW = os.path.join(BASE, r"顧客\有限会社グリットワークス")
KARTE = os.path.join(GW, "01_メンバーカルテ")
OUT = os.path.join(GW, "02_報告会記録")
DL = r"C:\Users\y-takahashi\Downloads"

# Downloadsのファイル名（全角空白含む） → カルテ側の名前
PROFILES = {
    "大関謙吾プロファイリング.pdf": "大関謙吾プロファイリング.pdf",
    "文屋伴張プロファイリング.pdf": "文屋伴張プロファイリング.pdf",
    "林　範世プロファイリング.pdf": "林範世プロファイリング.pdf",
    "藤井　和子プロファイリング.pdf": "藤井和子プロファイリング.pdf",
    "小藪プロファイリング.pdf": "小藪麗奈プロファイリング.pdf",
}

def find_dl(name):
    target = unicodedata.normalize("NFC", name)
    for f in os.listdir(DL):
        if unicodedata.normalize("NFC", f) == target:
            return os.path.join(DL, f)
    raise FileNotFoundError(name)

for src, dst in PROFILES.items():
    shutil.copy2(find_dl(src), os.path.join(KARTE, dst))
    print("copy:", dst)

shutil.copy2(find_dl("集団分析報告書(グリットワークス）.pdf"), os.path.join(OUT, "07_集団分析.pdf"))
print("copy: 07_集団分析.pdf")

DOCS = [
    (os.path.join(OUT, "有限会社グリットワークス_2026年5-12月_総括報告書_v0.4.docx"), os.path.join(OUT, "01_総括報告書.pdf")),
    (os.path.join(BASE, r"共通資料\健康診断について.docx"), os.path.join(OUT, "05_健康診断について.pdf")),
]
tmp = tempfile.mkdtemp(prefix="gw_report_")
word = win32com.client.Dispatch("Word.Application")
for i, (src, pdf) in enumerate(DOCS):
    work = os.path.join(tmp, f"src{i}.docx")
    shutil.copy2(src, work)
    doc = word.Documents.Open(work, False, True)  # ConfirmConversions=False, ReadOnly=True
    doc.SaveAs2(pdf, 17)
    doc.Close(False)
    print("pdf:", pdf)
# Application.Quit はしない
