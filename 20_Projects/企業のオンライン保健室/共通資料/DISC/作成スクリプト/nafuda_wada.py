"""和田優子さん（Uワード 自己性質分析・12/30アンケート回答）の個性伸ばし方カード v0.1（2026-12-30）。
元データ：個人クライアント/和田優子/和田優子様_プロファイリング.pdf（作成日2026-12-30）。
パワーカラー＝橙（2ページ目の大枠を画像で確認）。利き脳なし版。
由香さん依頼「王の性質は特徴的なので、どこかに書けないかな？」→表に「性格 王」の枠、裏に王の説明を追加。
ひとことはプロファイリングから書いた仮の文（本人の言葉ではない）。
"""
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from nafuda_core import build, _box, _text, COLORS, GRAY, WHITE, NAVY

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\個人クライアント\和田優子\和田優子様_個性伸ばし方カード_v0.1.pptx"

PEOPLE = [
    ("和田 優子", "橙", "真面目。おとなしく見える。セカンドが得意", "旅", 225457344, 92,
     "人をよく見ていて、頼られるほど力が出ます。\n周りへの細やかな気遣いも、あなたの強みです。", 5, (5.3, "現在型", "少しゆっくり")),
]

if __name__ == "__main__":
    build(OUT, PEOPLE, {}, header="髙橋由香　個性伸ばし方カード", back_title="個性伸ばし方カードの見方", no_kikinou=True)
    prs = Presentation(OUT)
    band, ink, dark = COLORS["橙"]
    f, b = prs.slides[0], prs.slides[1]
    for sh in f.shapes:  # 枠を2つ並べるので心のエンジンの枠と幅をそろえて細くする
        if sh.has_text_frame and sh.text_frame.text.startswith("パワーカラー"):
            sh.width = Cm(5.1)
            sh.text_frame.paragraphs[0].runs[0].font.size = Pt(4.7)
        elif sh.left == Cm(6.95) and sh.top < Cm(1.5):
            sh.left, sh.width = Cm(7.2), Cm(1.55)
    x = 5.5
    _box(f, x, 0.22, 1.55, 1.1, fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(f, x, 0.25, 1.55, 0.3, "性格", size=5, color=GRAY, align=PP_ALIGN.CENTER)
    _text(f, x, 0.5, 1.55, 0.55, "王", size=15, bold=True, color=dark, align=PP_ALIGN.CENTER)
    _text(f, x, 1.02, 1.55, 0.25, "生粋のリーダー", size=4.5, color=GRAY, align=PP_ALIGN.CENTER)
    _box(b, 0.35, 3.2, 8.4, 0.85, fill=band, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(b, 0.55, 3.23, 1.0, 0.79, "王", size=17, bold=True, color=ink, align=PP_ALIGN.CENTER)
    _text(b, 1.75, 3.23, 6.9, 0.79, "とても珍しい、生粋のリーダーの性質です。\n洞察力が高く、頼られるほどエネルギーが高まります。", size=6.5, bold=True, color=ink)
    prs.save(OUT)
    print(OUT)


