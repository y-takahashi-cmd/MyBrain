"""杉山事務所 個性伸ばし方カード v0.6（2026-12-25）。v0.5に、動き出し方の横のアクティビティレベルの数字を足しただけ。"""
import os, sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from nafuda_sugiyama import PEOPLE
D = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\顧客\杉山耕一税理士事務所\01_メンバーカルテ" + "\\"
OUT = D + "杉山事務所_組織力UP個性伸ばし方カード_v0.6.pptx"
if os.path.exists(OUT): sys.exit("v0.6が既にある")
act = {p[0]: p[4] for p in PEOPLE}
prs = Presentation(D + "杉山事務所_組織力UP個性伸ばし方カード_v0.5.pptx")
n = 0
for s in prs.slides:
    tx = [x for x in s.shapes if x.has_text_frame]
    name = next((x.text_frame.text for x in tx if x.text_frame.text in act), None)
    for x in tx:
        t = x.text_frame.text
        if name and t == "動き出し方（アクティビティレベル）":
            p = x.text_frame.paragraphs[0]; r = p.runs[0]; r2 = p.add_run()
            r2.text = f" {act[name]:,}"; r2.font.size = Pt(5.8); r2.font.bold = True; r2.font.name = r.font.name
            r2.font.color.rgb = RGBColor(0x1A, 0x3A, 0x5C); n += 1; print(name, r2.text)
        if not name and t.startswith("メーター＝"):
            p = x.text_frame.paragraphs[-1]; r = p.runs[-1]; r.text += " 動き出し方の数字は、平均が240,000,000。"; print("見方:", x.text_frame.text)
assert n == 11, n
prs.save(OUT)
