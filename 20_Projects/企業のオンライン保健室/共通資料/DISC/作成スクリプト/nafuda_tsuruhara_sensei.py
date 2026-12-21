r"""鶴原明佳音先生ひとり分の個性伸ばし方カード（2026-12-21・由香さんの依頼）。
旧版 鶴原明佳音_トリセツ名札_v0.1（11/18）にはアクティビティレベルの数字と心のテンポが無かったため、今の標準形（3本メーター＋数字）で作り直し。
データは nafuda_tsuruhara_family.py の鶴原先生分をそのまま使う（利き脳＝誠・11/18由香さん判定）。
"""
from nafuda_core import build
from nafuda_tsuruhara_family import PEOPLE as FAMILY, KIKINOU

OUT = r"C:\Users\y-takahashi\MyBrain\20_Projects\ストレスチェック\提案\河野桃子_美容専門学校\鶴原明佳音_個性伸ばし方カード_v0.2.pptx"
PEOPLE = [p for p in FAMILY if p[0] == "鶴原 明佳音"]

if __name__ == "__main__":
    print(build(OUT, PEOPLE, KIKINOU, header="企業のオンライン保健室　組織力UP 個性伸ばし方カード", back_title="個性伸ばし方カードの見方"))
