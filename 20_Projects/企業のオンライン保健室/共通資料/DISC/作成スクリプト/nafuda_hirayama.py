"""BNI REALIZE 平山顕嗣先生（12/22 121・協業候補）の組織力UP 個性伸ばし方カード v0.2（2026-12-26・v0.1は12-24）。
元データ：Downloads/shinshiki01_rInthQ8vmwZMa6h7oDpijFZxDLD21798074193.pdf（作成日2026-12-24）。
パワーカラー＝青（2ページ目の大枠を画像で確認）。利き脳＝勇（切りひらく）2026-12-26 由香さん判定。
ひとことはプロファイリングから書いた仮の文（本人の言葉ではない）。
"""
from nafuda_core import build

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\BNI_REALIZE\121記録\平山顕嗣\平山顕嗣様_組織力UP個性伸ばし方カード_v0.2.pptx"

PEOPLE = [
    ("平山 顕嗣", "青", "クールに見える・カッコいい・感情が表に出にくい", "純", 1175120993, 77,
     "筋道が見えると、一気に形にします。\n素直な気持ちが、動く力になります。", 6, (6.2, "未来型", "ワンテンポゆっくり")),
]

KIKINOU = {"平山 顕嗣": (0, 0)}  # 勇＝切りひらく（2026-12-26 由香さん判定）

if __name__ == "__main__":
    print(build(OUT, PEOPLE, KIKINOU, header="企業のオンライン保健室　組織力UP 個性伸ばし方カード", back_title="個性伸ばし方カードの見方"))
