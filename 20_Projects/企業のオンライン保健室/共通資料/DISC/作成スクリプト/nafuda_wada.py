"""和田優子さん（Uワード 自己性質分析・12/30アンケート回答）の個性伸ばし方カード v0.1（2026-12-30）。
元データ：個人クライアント/和田優子/和田優子様_プロファイリング.pdf（作成日2026-12-30）。
パワーカラー＝橙（2ページ目の大枠を画像で確認）。利き脳なし版。
由香さん依頼「王の性質は特徴的なので、どこかに書けないかな？」→表に「性格 王」の枠、裏に王の説明を追加。
ひとことは由香さんの言葉（2026-12-30）。
"""
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from nafuda_core import build, _box, _text, COLORS, GRAY, WHITE, NAVY

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\海音_心体の調律\個人クライアント\和田優子\和田優子様_個性伸ばし方カード_v0.1.pptx"

PEOPLE = [
    ("和田 優子", "橙", "真面目。おとなしく見える。セカンドが得意", "旅", 225457344, 92,
     "あなたの想いに、自然と人がついてきます。\n誰と何をしたいのかを決めながら、\n新しいものを取り入れて作っていくのが強みです。", 5, (5.3, "現在型", "少しゆっくり")),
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
        elif sh.has_text_frame and sh.text_frame.text.startswith("あなたの想いに"):
            sh.top, sh.height = Cm(4.62), Cm(0.78)
            for p in sh.text_frame.paragraphs:
                p.runs[0].font.size = Pt(6)
        elif sh.top == Cm(4.62) and sh.width == Cm(8.4):
            sh.top, sh.height = Cm(4.6), Cm(0.82)
    x = 5.5
    _box(f, x, 0.22, 1.55, 1.1, fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(f, x, 0.25, 1.55, 0.3, "性格", size=5, color=GRAY, align=PP_ALIGN.CENTER)
    _text(f, x, 0.5, 1.55, 0.55, "王", size=15, bold=True, color=dark, align=PP_ALIGN.CENTER)
    _text(f, x, 1.02, 1.55, 0.25, "生粋のリーダー", size=4.5, color=GRAY, align=PP_ALIGN.CENTER)
    tops = {"上の帯の色": 0.75, "メーター＝": 1.73, "真ん中が": 2.22, "動き出し方の横": 2.71}
    for sh in b.shapes:
        for k, v in tops.items():
            if sh.has_text_frame and sh.text_frame.text.startswith(k):
                sh.top = Cm(v)
    _text(b, 0.35, 1.24, 8.4, 0.4, "パワーカラーを持つことで、運気が上がります", size=6.5, bold=True, color=NAVY)
    _box(b, 0.35, 3.2, 8.4, 0.85, fill=band, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    _text(b, 0.55, 3.23, 1.0, 0.79, "王", size=17, bold=True, color=ink, align=PP_ALIGN.CENTER)
    _text(b, 1.75, 3.23, 6.9, 0.79, "とても珍しい性質。思い描いた「自分の国」を形にできる人。\n先頭に立つことも、支えることもできます。", size=6.5, bold=True, color=ink)
    prs.save(OUT)
    print(OUT)




