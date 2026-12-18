"""株式会社orb 事例振り返り用の個性伸ばし方カード（名前なし）v0.2（2026-12-18・アクティビティレベルの数字を追加）。
退職届が出たあと、マネージャーさんの振り返り用に黒野さんへ渡す。本人の許可をとっていないので名前は出さない（「Aさん」表記）。
元データ：01_メンバーカルテ/奥田尊子プロファイリング.pdf（パワーカラー紫＝2ページ目の大枠を画像で確認／心のテンポ＝4ページ）。
利き脳は未判定 → 「面談で判断して付け加える予定だった」と書き添える。
"""
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from nafuda_core import build, NAVY, FONT

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\顧客\株式会社orb\02_報告会記録\orb_事例振り返り_個性伸ばし方カード_名前なし_v0.2.pptx"

PEOPLE = [
    ("Aさん", "紫", "好奇心旺盛・新しい場所や動きが好き", "陽", 978859636, 97,
     "理由や筋道で話してもらえると、すっと入ります。\n新しいことに挑戦できる場があると燃えます！", 6,
     (5.5, "現在型", "少しせかせか")),
]

NOTE = "利き脳は未判定です。\n面談で、指の組み方と腕の組み方から判断して、付け加える予定でした。"

if __name__ == "__main__":
    build(OUT, PEOPLE, {}, header="企業のオンライン保健室　組織力UP 個性伸ばし方カード", back_title="個性伸ばし方カードの見方")
    prs = Presentation(OUT)
    s = prs.slides[0]
    # 利き脳4マスの上に、未判定の理由を重ねる
    box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(0.35), Cm(1.95), Cm(3.18), Cm(2.03))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    box.fill.transparency = 0
    box.line.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    box.line.width = Pt(0.75)
    box.shadow.inherit = False
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Cm(0.15)
    for i, ln in enumerate(NOTE.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = ln
        r.font.size = Pt(6)
        r.font.bold = i == 0
        r.font.name = FONT
        r.font.color.rgb = NAVY
    # 動き出し方の見出しにアクティビティレベルの数字を小さく足す
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text == "動き出し方（アクティビティレベル）":
            r = sh.text_frame.paragraphs[0].runs[0]
            r.text = "動き出し方（アクティビティレベル）"
            r2 = sh.text_frame.paragraphs[0].add_run()
            r2.text = f"  {PEOPLE[0][4]:,}"
            r2.font.size = Pt(4.8)
            r2.font.name = FONT
            r2.font.color.rgb = r.font.color.rgb
    prs.save(OUT)
    print(OUT)
