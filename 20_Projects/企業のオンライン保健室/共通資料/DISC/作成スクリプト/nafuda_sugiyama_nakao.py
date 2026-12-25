"""中尾玲沙さん（9月退職）の個性伸ばし方カード1枚。元：中尾さんプロファイリングPDF（2026-06-18・生年月日訂正後）と、カルテの利き脳＝礼。ひとことはトリセツ名札v0.1のもの（仮）。"""
import os, sys
import nafuda_core as c
from pptx import Presentation
from pptx.util import Cm, Pt
OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\顧客\杉山耕一税理士事務所\01_メンバーカルテ\中尾玲沙_個性伸ばし方カード_v0.1.pptx"
if os.path.exists(OUT): sys.exit("既にある")
P = ("中尾 玲沙", "青", "動じない雰囲気・クールに見える", "陽", 313235084, 86,
     "結論と理由をはっきり伝えてください。\nみんなで進めると力が出ます！", 4, (4.4, "過去型", "普通（標準・基準）"))
prs = Presentation(); prs.slide_width = Cm(9.1); prs.slide_height = Cm(5.5)
c._front(prs, P, (1, 1), "企業のオンライン保健室　組織力UP 個性伸ばし方カード")
for sh in prs.slides[0].shapes:
    if sh.has_text_frame:
        for r in sh.text_frame.paragraphs[0].runs:
            if r.text.strip() == "313,235,084": r.text = " 313,235,084"; r.font.size = Pt(5.8); r.font.color.rgb = c.NAVY; print("数字OK")
prs.save(OUT); print(OUT)
