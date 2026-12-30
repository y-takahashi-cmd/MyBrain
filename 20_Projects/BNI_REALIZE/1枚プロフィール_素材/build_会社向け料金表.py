import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as M
from pptx.oxml.ns import qn
H=os.path.dirname(os.path.abspath(__file__))
NAVY,DEEP,SKY,PALE,GR,W=[C.from_string(x) for x in ('1A3A5C','2E6BA6','74B2E0','F2F8FC','4A4A4A','FFFFFF')]
pr=Presentation(); pr.slide_width=Inches(13.33); pr.slide_height=Inches(7.5)
s=pr.slides.add_slide(pr.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=PALE
I=lambda v:Inches(v/100)
def box(x,y,w,h,fill,line=None,r=.05):
    b=s.shapes.add_shape(S.ROUNDED_RECTANGLE if r else S.RECTANGLE,I(x),I(y),I(w),I(h)); b.shadow.inherit=False
    if r: b.adjustments[0]=r
    b.fill.solid(); b.fill.fore_color.rgb=fill
    if line is None: b.line.fill.background()
    else: b.line.color.rgb=line; b.line.width=Pt(1.25)
def text(x,y,w,h,paras,al=A.LEFT,sp=1.0):
    t=s.shapes.add_textbox(I(x),I(y),I(w),I(h)).text_frame; t.word_wrap=True; t.vertical_anchor=M.MIDDLE
    t.margin_left=t.margin_right=t.margin_top=t.margin_bottom=0
    for i,runs in enumerate(paras):
        p=t.paragraphs[0] if i==0 else t.add_paragraph(); p.alignment=al; p.line_spacing=sp
        for tx,sz,co,bo in (runs if isinstance(runs,list) else [runs]):
            r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.color.rgb=co; r.font.bold=bo; r.font.name='Meiryo'
            r._r.rPr.append(r._r.rPr.makeelement(qn('a:ea'),{'typeface':'Meiryo'}))
text(40,18,1253,60,[[('企業のオンライン保健室　',22,DEEP,True),('ご利用料金',34,NAVY,True),('（税別）',18,NAVY,True)]],A.CENTER)
def table(y,title,sub,rows,rh):
    h=rh*len(rows); box(40,y,250,h,SKY,r=.06)
    text(48,y,234,h,[(title,20,W,True)]+[(x,12.5,W,True) for x in sub],A.CENTER,1.1)
    for i,(a,b,c,d) in enumerate(rows):
        yy=y+i*rh; box(298,yy,995,rh-6,W,SKY,r=.1)
        text(316,yy,600,rh-6,[(a,17,NAVY,True),(b,12,GR,False)],sp=1.05)
        text(846,yy,430,rh-6,[[(c,25,DEEP,True),(d,14,NAVY,True)]],A.RIGHT)
table(92,'オンライン保健室',['声を聴いて、続けて支える'],[
('社員さんの面談','看護師がオンラインで話を聴きます','10,000円','／1人'),
('会社への報告書','個人が分からない形で、会社全体の傾向をまとめます','10,000円','／出す月ごと'),
('問診票の分析・性質分析','はじめに行います（面談とは別料金）。体と心の状態、その人の強みや伝わり方','各3,000円','／1人'),
('社長さんの相談','月1回・6か月から。初回のみ別に30,000円','30,000円','／月')],72)
table(394,'ストレスチェック',['1人あたり・年額','＋初期費用 50,000円','（初年度のみ）'],[
('ライト','実施は会社で。集団分析（簡易版）・報告書','2,600円','×人数／年'),
('スタンダード','実施までお任せ。集団分析（詳細版）・報告書　面談は1時間15,000円','5,400円','×人数／年'),
('プレミアム','やったあとの面談まで。面談は10人あたり年6回まで込み','14,400円','×人数／年')],72)
box(40,616,1253,68,W,DEEP,r=.2)
text(50,616,1233,68,[[('例）社員10人・全員と面談＋報告書　　',14,NAVY,True),('1回だけ ',14,NAVY,True),('110,000円',21,DEEP,True),('　／　3か月に1回ずつ続ける ',14,NAVY,True),('月37,000円',21,DEEP,True)],[('＋はじめに 問診票の分析・性質分析 1人6,000円（10人で60,000円）が別にかかります',12,NAVY,True)]],A.CENTER)
text(40,688,1253,46,[('髙橋 由香（看護師／ストレスチェック実施者）　BNI REALIZE　｜　https://kokorocare.business',13,NAVY,True),('会社の人数や内容に合わせてお見積りします',11,GR,False)],A.CENTER)
pr.save(os.path.join(H,'会社向け料金表_v0.1.pptx'))
