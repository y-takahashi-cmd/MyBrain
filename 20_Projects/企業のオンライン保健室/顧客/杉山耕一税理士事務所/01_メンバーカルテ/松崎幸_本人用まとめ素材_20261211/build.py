from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image
import sys
B=sys.argv[1]
NAVY=RGBColor(0x1F,0x3A,0x5F); BLUE=RGBColor(0x2E,0x6D,0xA4); GRAY=RGBColor(0x66,0x6E,0x78)
p=Presentation(); p.slide_width=12191695; p.slide_height=6858000
s=p.slides.add_slide(p.slide_layouts[6])
s.background.fill.solid(); s.background.fill.fore_color.rgb=RGBColor(0xF2,0xF6,0xFB)
def box(x,y,w,h,c,shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    b=s.shapes.add_shape(shape,x,y,w,h); b.fill.solid(); b.fill.fore_color.rgb=RGBColor.from_string(c); b.line.fill.background()
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0]=0.06
    return b
def text(x,y,w,h,lines):
    t=s.shapes.add_textbox(x,y,w,h).text_frame; t.word_wrap=True
    for i,(tx,sz,col,bold) in enumerate(lines):
        para=t.paragraphs[0] if i==0 else t.add_paragraph()
        r=para.add_run(); r.text=tx; f=r.font; f.name='Meiryo'; f.size=Pt(sz); f.color.rgb=col; f.bold=bold
    return t
def pic(path,x,y,w,h):
    im=Image.open(path); iw,ih=im.size; tr=w/h; ir=iw/ih
    pc=s.shapes.add_picture(path,x,y,w,h)
    if ir>tr: c=(1-tr/ir)/2; pc.crop_left=c; pc.crop_right=c
    else: c=(1-ir/tr)/2; pc.crop_top=c; pc.crop_bottom=c
text(457200,201168,8229600,365760,[("松崎 幸さんへ　｜　2026年12月11日 セッションから",20,BLUE,False)])
text(7680960,228600,4069080,365760,[("「気にせず自分のペースで働こう」",14,GRAY,False)])
text(457200,566928,11247120,685800,[("「みんなと同じ」から「私はこうする」へ",36,NAVY,True)])
# col1
box(457200,1325880,3630168,4498848,'FFFFFF')
text(685800,1463039,3264408,411480,[("1　4か月で変わったこと",20,NAVY,True)])
pic(B+'/img1.png',685800,1947672,3172968,1325880)
text(685800,3383280,3218688,1100000,[("・有給は「定期的にちゃんと使う」",12,NAVY,True),("・申告書の作成も「覚悟決めました」",12,NAVY,True),("・次男くん「今は可愛いだけ」",12,NAVY,True)])
box(685800,4434840,3172968,1252728,'FFF4D6')
text(777240,4480000,3035808,1188720,[("由香から",14,NAVY,True),("「自分のペースで働こう」と決めて、",11,NAVY,False),("申告書は「みんなのために」と引き受ける。",11,NAVY,False),("そこが松崎さんの強さですね。",11,BLUE,True),("お話を聞いていて、",11,NAVY,False),("とても頼もしく感じました。",11,NAVY,False)])
# col2
box(4224528,1325880,3776472,4498848,'FFFFFF')
text(4453128,1463039,3410712,411480,[("2　冬のからだのコツ",20,NAVY,True)])
pic(B+'/img2.png',4453128,1947672,3319272,960120)
box(4453128,2990088,3319272,1783080,'DDEBF7')
text(4590288,3030000,3136391,1737360,[("足がつる時",13,NAVY,True),("水分をこまめに・足を冷やさない",11,NAVY,False),("つったらホットタオル",13,NAVY,True),("濡れタオルをレンジで10〜20秒→",11,NAVY,False),("ビニール袋に入れて足に当てる",11,NAVY,False),("胃腸炎の季節",13,NAVY,True),("去年の後始末はバッチリ。足すなら",11,NAVY,False),("食べる前の手洗い・ご飯の時間をずらす",11,NAVY,False)])
box(4453128,4892040,3319272,804672,'FFF4D6')
text(4590288,4937760,3136391,731520,[("ホットタオルは目元に当てても",10.5,NAVY,False),("リラックスできます。",10.5,NAVY,False),("喉のスプレーは「危ない時だけ」に",10.5,NAVY,True)])
# col3
box(8138160,1325880,3593592,4498848,'FFFFFF')
text(8366760,1463039,3227832,411480,[("3　次にやること",22,NAVY,True)])
pic(B+'/img3.png',8366760,1947672,3136392,1051560)
items=[("飲み物を手元に","集中する前に、まず一口"),("夜はレッグウォーマー","持っているものを使う"),("喉のスプレーを1本","市販のもので、危ない時だけ"),("家族がかかったら","早寝・みかん・お味噌汁"),("申告書を教わる時期","確定申告のあと、作業を見ながら")]
for i,(a,b) in enumerate(items):
    y=3163824+i*530352
    c=box(8394192,y,365760,365760,'3EB09A',MSO_SHAPE.OVAL)
    tf=c.text_frame; r=tf.paragraphs[0].add_run(); r.text=str(i+1); r.font.name='Meiryo'; r.font.size=Pt(15); r.font.bold=True; r.font.color.rgb=RGBColor(255,255,255)
    from pptx.enum.text import PP_ALIGN; tf.paragraphs[0].alignment=PP_ALIGN.CENTER
    text(8869680,y-36576,2679192,502920,[(a,13,NAVY,True),(b,10.5,GRAY,False)])
# footer
box(457200,5943600,11274552,731520,'FFFFFF',MSO_SHAPE.RECTANGLE)
pic(B+'/img4.png',548640,6016752,1051560,585216)
text(1783080,6035040,5800000,594360,[("困った時は、メールでどうぞ",18,NAVY,True),("お子さんの病気のことなど、いつでもご相談ください。",11,GRAY,False)])
box(7680960,6099048,2514600,420624,'DDEBF7')
t=text(7680960,6099048,2514600,420624,[("次回：確定申告のあと（相談して）",11,NAVY,True)])
from pptx.enum.text import PP_ALIGN
t.paragraphs[0].alignment=PP_ALIGN.CENTER
text(10195560,6053328,1463040,502920,[("髙橋 由香",22,BLUE,True)])
p.save(sys.argv[2])
