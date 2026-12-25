import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(os.path.dirname(H),'杉山耕一税理士事務所様_冬の体調管理_202612_v0.2.pptx')
if os.path.exists(OUT): sys.exit('同じ名前があるので中止')
C=RGBColor.from_string; NAVY,DEEP,BLUE,GRAY,PALE='1A3A5C','2E6BA6','74B2E0','4A4A4A','F2F8FC'
p=Presentation(); p.slide_width,p.slide_height=Inches(13.333),Inches(7.5)
s=p.slides.add_slide(p.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=C(PALE)
def box(x,y,w,h,fill,shape=MSO_SHAPE.ROUNDED_RECTANGLE,adj=0.04):
    b=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h)); b.fill.solid(); b.fill.fore_color.rgb=C(fill); b.line.fill.background(); b.shadow.inherit=False
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0]=adj
def text(x,y,w,h,lines,al=PP_ALIGN.LEFT,an=MSO_ANCHOR.TOP):
    tf=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame; tf.word_wrap=True; tf.vertical_anchor=an
    for i,(t,z,c,b) in enumerate(lines):
        q=tf.paragraphs[0] if i==0 else tf.add_paragraph(); q.alignment=al; q.line_spacing=1.15
        r=q.add_run(); r.text=t; r.font.size=Pt(z); r.font.bold=b; r.font.color.rgb=C(c); r.font.name='Meiryo'
        pr=r._r.get_or_add_rPr(); pr.append(pr.makeelement(qn('a:ea'),{'typeface':'Meiryo'}))
def pic(n,x,y,w,h):
    f=os.path.join(H,n+'.png'); W,Hh=Image.open(f).size; k=s.shapes.add_picture(f,Inches(x),Inches(y),Inches(w),Inches(h)); r,t=W/Hh,w/h
    if r>t: k.crop_left=k.crop_right=(1-t/r)/2
    else: k.crop_top=k.crop_bottom=(1-r/t)/2
box(0,0,13.333,1.55,BLUE,MSO_SHAPE.RECTANGLE)
text(0.5,0.12,12.3,0.4,[('企業のオンライン保健室より｜2026年12月',13,'FFFFFF',True)])
text(0.5,0.42,12.3,0.65,[('この冬を、元気に走りきるために',30,'FFFFFF',True)])
text(0.5,1.03,12.3,0.45,[('体調を整えることが、仕事も勉強も守る、一番の近道です',16,NAVY,True)])
cards=[('sleep','1','眠る時間を、先に決める',['「終わったら寝る」ではなく、','「○時に寝る」から予定を組みます。'],'わたしの寝る時間：　　　時'),
 ('food','2','お味噌汁で、お腹から整える',['にんにくや生姜を足すと、体も温まります。','食べる前には、手洗い・うがいを。'],'わたしが足したい具：'),
 ('taiou','3','「おかしいな」で、すぐ対応する',['風邪の引き始めは、人それぞれ。自分の','サインを知っておくと、すぐ動けます。'],'わたしは：寒気・のど・発熱・食欲不振')]
for i,(n,k,t,b,q) in enumerate(cards):
    x=0.45+i*4.18; box(x,1.7,4.05,3.72,'FFFFFF'); pic(n,x+0.15,1.82,3.75,1.55)
    box(x+0.15,3.46,0.45,0.45,DEEP,MSO_SHAPE.OVAL); text(x+0.15,3.44,0.45,0.45,[(k,15,'FFFFFF',True)],PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
    text(x+0.62,3.44,3.4,0.48,[(t,14.5,NAVY,True)],an=MSO_ANCHOR.MIDDLE)
    text(x+0.12,3.93,3.85,0.8,[(l,12.5,GRAY,False) for l in b])
    box(x+0.15,4.8,3.75,0.48,PALE); text(x+0.22,4.8,3.6,0.48,[(q,12.5,DEEP,True)],an=MSO_ANCHOR.MIDDLE)
box(0.45,5.5,12.41,1.12,'FFF6D6',adj=0.08)
text(0.65,5.5,1.9,1.12,[('髙橋の工夫',16,'9A7400',True)],an=MSO_ANCHOR.MIDDLE)
for i,(a,b) in enumerate([('のどがイガイガ','のどぬ〜るスプレーをシュッ'),('ゾクッと寒気','背中にカイロを貼って冷やさない'),('いつもの常備薬','早めに。飲みすぎは逆効果')]):
    text(2.45+i*3.5,5.53,3.45,0.68,[(a,12,'9A7400',True),(b,13,NAVY,True)])
text(2.45,6.2,10.35,0.4,[('※ヨウ素入りスプレーは、甲状腺の病気・妊娠中・授乳中・ヨウ素アレルギーの方は医師・薬剤師へ相談を。カイロは服の上から、寝る時は外す。つらい時は受診を。',9,GRAY,False)],an=MSO_ANCHOR.MIDDLE)
box(0.45,6.7,12.41,0.66,NAVY,adj=0.12)
text(0.7,6.7,10.2,0.66,[('一番の予防は、自分の工夫。あなたがやりやすい方法を、見つけてくださいね。',16,'FFFFFF',True)],an=MSO_ANCHOR.MIDDLE)
text(10.6,6.7,2.05,0.66,[('髙橋由香',14,'FFFFFF',True)],PP_ALIGN.RIGHT,MSO_ANCHOR.MIDDLE)
p.save(OUT); print(OUT)
