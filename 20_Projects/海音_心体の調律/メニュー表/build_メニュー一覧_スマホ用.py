import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as M
from pptx.oxml.ns import qn
H=os.path.dirname(os.path.abspath(__file__))
BK,CARD,GOLD,LG,W=[C.from_string(x) for x in ('0B0A08','1A1712','D4AF37','FFE08A','FFFFFF')]
pr=Presentation(); pr.slide_width=Inches(10.8); pr.slide_height=Inches(22.9)
s=pr.slides.add_slide(pr.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=BK
I=lambda v:Inches(v/100)
pic=s.shapes.add_picture(os.path.join(H,'背景_黒金.png'),0,0,width=I(1080)); full=pic.height/914400*100
pic.crop_bottom=1-230/full; pic.height=I(230)
def box(x,y,w,h,fill=None,line=None,r=.06):
    b=s.shapes.add_shape(S.ROUNDED_RECTANGLE,I(x),I(y),I(w),I(h)); b.shadow.inherit=False; b.adjustments[0]=r
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb=fill
    if line is None: b.line.fill.background()
    else: b.line.color.rgb=line; b.line.width=Pt(2)
def text(x,y,w,h,lines,al=A.LEFT,sp=1.0):
    t=s.shapes.add_textbox(I(x),I(y),I(w),I(h)).text_frame; t.word_wrap=True; t.vertical_anchor=M.MIDDLE
    t.margin_left=t.margin_right=t.margin_top=t.margin_bottom=0
    for i,(tx,px,co) in enumerate(lines):
        p=t.paragraphs[0] if i==0 else t.add_paragraph(); p.alignment=al; p.line_spacing=sp
        r=p.add_run(); r.text=tx; r.font.size=Pt(px*.72); r.font.color.rgb=co; r.font.bold=True; r.font.name='Meiryo'
        r._r.rPr.append(r._r.rPr.makeelement(qn('a:ea'),{'typeface':'Meiryo'}))
text(40,30,1000,110,[('メニュー一覧',84,LG)],A.CENTER)
text(40,142,1000,60,[('海音～心体の調律～　髙橋 由香',44,W)],A.CENTER)
y=240
def one(name,subs,price,note=None):
    global y
    h=226+(56 if note else 0); box(30,y,1020,h,CARD,GOLD)
    text(60,y+14,960,76,[(name,54,LG)])
    text(60,y+92,480,122,[(x,40,W) for x in subs],sp=1.05)
    text(540,y+92,480,122,[(price,76,LG)],A.RIGHT)
    if note: text(60,y+212,960,56,[(note,39,W)])
    y+=h+18
def many(name,rows,note=None):
    global y
    h=100+len(rows)*92+14+(56 if note else 0); box(30,y,1020,h,CARD,GOLD)
    text(60,y+14,960,76,[(name,54,LG)])
    for i,(a,b,c) in enumerate(rows):
        yy=y+98+i*92
        text(60,yy,400,88,[(a,46,W)]); text(456,yy,150,88,[(b,40,W)]); text(560,yy,460,88,[(c,66 if '円' in c else 46,LG)],A.RIGHT)
    if note: text(60,y+h-72,960,56,[(note,39,W)])
    y+=h+18
one('頭の整理壁打ち',['頭の中を整理したい方','60分'],'10,000円','エネルギーの中で整理。いつもと違う感覚に')
many('自己性質分析＋強み画像つき',[('自分を知る','60分','18,000円'),('強みを活かす','60分','40,000円'),('人との関係性まで','120分','75,000円')])
one('5次元ワーク',['行き先を決めたい方','全3回（税別）'],'50,000円','未来の自分を先に体験し、行き先を描き直す')
one('希望を叶えるあとおし',['経営者・個人事業主の方','90分＋30分（税別）'],'60,000円','決まっている希望に、力を足して叶えにいく')
one('人生を動かす月次セッション',['月1回・60分（税別）','はじめに15,000円'],'月30,000円','月に1回、立ち止まって自分を整える時間')
many('リナシータ 心体調律講座（税別）',[('初級','3か月','350,000円'),('中級','6か月','750,000円')],'エネルギーを、初級は自分に、中級は人に使える')
print('下端',y)
text(40,y,1000,2280-y,[('迷ったら、お気軽にご相談ください',48,LG)],A.CENTER)
pr.save(os.path.join(H,'メニュー一覧_スマホ用_20261230.pptx'))
