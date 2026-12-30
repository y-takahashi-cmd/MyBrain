import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as M
from pptx.oxml.ns import qn
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); P=os.path.dirname(B)
src=os.path.join(P,'海音_心体の調律','イベント出展','20261226_Uワード画像','マルシェ案内_髙橋由香_写真入り_v0.2.png')
ph=os.path.join(H,'由香さん写真.png'); Image.open(src).convert('RGB').crop((1090,60,1880,800)).save(ph)
chara=os.path.join(B,'メインプレゼン_素材','nurse_chara.png')
NAVY,DEEP,SKY,PALE,GR,AMB,W=[C.from_string(x) for x in ('1A3A5C','2E6BA6','74B2E0','F2F8FC','4A4A4A','F0AD00','FFFFFF')]
pr=Presentation(); pr.slide_width=Inches(10.24); pr.slide_height=Inches(15.36)
s=pr.slides.add_slide(pr.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=PALE
I=lambda v:Inches(v/100)
def box(x,y,w,h,fill=None,line=None,shape=S.ROUNDED_RECTANGLE,r=.08):
    b=s.shapes.add_shape(shape,I(x),I(y),I(w),I(h)); b.shadow.inherit=False
    if shape==S.ROUNDED_RECTANGLE: b.adjustments[0]=r
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb=fill
    if line is None: b.line.fill.background()
    else: b.line.color.rgb=line; b.line.width=Pt(1.5)
    return b
def text(x,y,w,h,paras,al=A.LEFT,an=M.MIDDLE,sp=1.0):
    t=s.shapes.add_textbox(I(x),I(y),I(w),I(h)).text_frame; t.word_wrap=True; t.vertical_anchor=an
    t.margin_left=t.margin_right=t.margin_top=t.margin_bottom=0
    for i,runs in enumerate(paras):
        p=t.paragraphs[0] if i==0 else t.add_paragraph(); p.alignment=al; p.line_spacing=sp
        for tx,sz,co,bo in (runs if isinstance(runs,list) else [runs]):
            r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.color.rgb=co; r.font.bold=bo; r.font.name='Meiryo'
            e=r._r.get_or_add_rPr().makeelement(qn('a:ea'),{'typeface':'Meiryo'}); r._r.rPr.append(e)
# 上段
s.shapes.add_picture(ph,I(512),I(0),I(512),I(480))
text(40,32,460,52,[[('1分',34,DEEP,True),('でわかる',20,NAVY,True)]])
text(40,96,460,34,[('社員さんの健康で、社長さんを支える',16.5,DEEP,True)])
text(40,136,470,92,[('髙橋 由香',52,NAVY,True)])
text(40,232,460,28,[('Yuka Takahashi',15,NAVY,False)])
box(40,276,440,92,DEEP)
text(40,276,440,92,[('企業のオンライン保健室',21,W,True),('BNI REALIZE チャプター',14,W,False)],A.CENTER)
text(40,384,460,84,[('看護師／ストレスチェック実施者',15,NAVY,True),('札幌在住・息子2人の母',13,GR,False),('カラオケ・漫画・パチスロ好き',13,GR,False)],sp=1.1)
# 左：あゆみ
box(30,496,484,640,W,SKY,r=.03); box(30,496,484,44,NAVY,r=.2); text(30,496,484,44,[('これまでの歩み',16,W,True)],A.CENTER)
L=[('看','看護師として20年以上','循環器外科・ICU／手術室／透析室'),
('教','大学・短大の非常勤講師を8年','北海道大学・天使大学'),
('命','がんで余命1年の宣告','そこから生還。これまで6回ほど死にかけ、「体が資本」を誰より深く知る'),
('介','母の介護で、看護師を辞める','相談できる人がいたら、辞めなくてよかったかもしれない'),
('始','オンラインの健康相談を開始','「会社に来られない社員を見てほしい」という社長さんの声から、企業のオンライン保健室が誕生'),
('資','2026年 ストレスチェック実施者に','国の定めた研修を修了')]
y=554; hs=[82,82,100,100,118,82]
for i,((k,a,b),h) in enumerate(zip(L,hs)):
    if i<5: box(74,y+58,4,h-52,SKY,shape=S.RECTANGLE)
    c=box(48,y+4,56,56,SKY,shape=S.OVAL); text(48,y+4,56,56,[(k,20,W,True)],A.CENTER)
    text(118,y,384,h-10,[(a,15,DEEP,True),(b,12,GR,False)],an=M.TOP,sp=1.05); y+=h
# 右上：使命
box(530,496,464,232,W,SKY,r=.05); box(530,496,464,44,NAVY,r=.2); text(530,496,464,44,[('私の使命',16,W,True)],A.CENTER)
text(546,548,432,172,[('社員さんが心も体も健康に働き、',14,GR,False),('会社が育ち、飛躍していく。',14,GR,False),('そうやって社長さんを支えること',17,DEEP,True),('「この会社で働いたおかげさま」',13,NAVY,True),('「みんなが働いてくれたおかげさま」',13,NAVY,True)],A.CENTER,sp=1.15)
# 右下：変化
box(530,744,464,392,W,SKY,r=.03); box(530,744,464,44,NAVY,r=.2); text(530,744,464,44,[('保健室で、こう変わりました',16,W,True)],A.CENTER)
E3=[('会社に来られなくなった社員さん','また出勤できるように'),('「辞める」と言っていた右腕社員さん','会社に残って改革へ。残業を減らしても売上を維持'),('落ち込んでいた完全リモートの社員さん','本当の原因がわかって改善')]
y=798
for a,b in E3:
    box(546,y,432,92,PALE,r=.1); text(562,y+6,402,82,[(a,12.5,GR,False),('▶ '+b,13.5,DEEP,True)],sp=1.05); y+=100
text(546,1098,432,30,[('※個別の経過です。同じ結果をお約束するものではありません',9,GR,False)],A.CENTER)
# 帯
box(30,1152,964,118,W,AMB,r=.1)
text(52,1156,920,110,[[('2028年4月、',20,NAVY,True),('50人未満の会社もストレスチェックが義務に',20,DEEP,True)],('やりっぱなしにしない。気づく → 背景を探る → 会社と一緒に良くしていく',15,GR,True)],A.CENTER,sp=1.15)
# 紹介
box(30,1286,964,220,NAVY,r=.06)
box(50,1302,230,38,AMB,r=.5); text(50,1302,230,38,[('お繋ぎ頂きたいのは',14,NAVY,True)],A.CENTER)
text(50,1350,540,146,[
[('✓ 社長さん',16,W,True),('　社員の不調・離職に悩んでいる',12,W,False)],
[('✓ 産業医・社労士・研修会社さん',16,W,True),('　一緒に支える',12,W,False)],
[('✓ 看護師・保健師さん',16,W,True),('　副業を考えている',12,W,False)]],sp=1.25)
box(606,1306,250,180,W,r=.1); text(618,1312,226,168,[('「社員が何を考えて',13.5,NAVY,True),('いるか分からない」',13.5,NAVY,True),('という社長さん、',13.5,NAVY,True),('いませんか？',13.5,NAVY,True)],A.CENTER,sp=1.15)
im=Image.open(chara); hh=180; ww=hh*im.width/im.height
if ww>126: ww=126; hh=ww*im.height/im.width
s.shapes.add_picture(chara,I(862+(126-ww)/2),I(1486-hh),I(ww),I(hh))
out=os.path.join(B,'髙橋由香_1分でわかる1枚プロフィール_v0.1.pptx'); pr.save(out)
