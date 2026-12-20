"""かんじい Threads 朝（クイズ）の画像（2026-12-20 新しい形・たんごろう v2 のかんじい版）
上：黄色の札（悩みへの呼びかけ）→ レベル＋パワーワード → 大きな問題 → 3択 → 下：お願い帯（♡など／保存）
文字はすべて英語（日本語は問題の単語だけ）。
使い方: python3 kanjii_threads_v2.py scene.png out.jpg spec.json
"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
RED='#E53935'; INK='#3A1F1A'
def F(p,s): return ImageFont.truetype(p,s,index=0)
def fit(d,t,p,s,maxw):
    while s>24 and d.textlength(t,font=F(p,s))>maxw: s-=2
    return F(p,s)
scene,out,specf=sys.argv[1:4]
S=json.load(open(specf))
W,H=1080,1350
src=Image.open(scene).convert('RGB')
src=src.resize((W,round(src.height*W/src.width)),Image.LANCZOS)
off=S.get('scene_y',190)   # 絵を下にずらす量（上のすき間は絵の上の色で埋める）
im=Image.new('RGB',(W,H)); im.paste(src.crop((0,0,W,2)).resize((W,max(off,1))),(0,0))
im.paste(src,(0,off))
im=im.convert('RGBA'); d=ImageDraw.Draw(im)
# 黄色の札
d.rounded_rectangle((50,44,1030,150),radius=18,fill='#FFD93B',outline=INK,width=5)
d.text((540,97),S['callout'],font=fit(d,S['callout'],B,64,920),fill=RED,anchor='mm')
# レベル＋パワーワード
f=fit(d,S['level']+S['power'],B,38,880); g=S['level']; p=S['power']
gw=d.textlength(g,font=f); pw=d.textlength(p,font=f); tw=gw+pw+90; x0=540-tw/2
d.rounded_rectangle((x0,178,x0+tw,246),radius=34,fill=RED)
d.rounded_rectangle((x0+6,184,x0+gw+46,240),radius=28,fill='white')
d.text((x0+26+gw/2,212),g,font=f,fill=RED,anchor='mm')
d.text((x0+gw+66+pw/2,212),p,font=f,fill='white',anchor='mm')
# 大きな問題（1〜2行）
y=S.get('q_y',330)
for t,s in S['question']:
    d.text((540,y),t,font=fit(d,t,B,s,1000),fill='white',anchor='mm',stroke_width=9,stroke_fill=INK)
    y+=int(s*1.12)
# 3択
y=S.get('choices_y',y+8)
for i,c in enumerate(S['choices']):
    d.rounded_rectangle((170,y,910,y+84),radius=42,fill=(255,255,255,240),outline=RED,width=5)
    d.ellipse((182,y+10,246,y+74),fill=RED)
    d.text((214,y+41),'ABC'[i],font=F(B,40),fill='white',anchor='mm')
    d.text((570,y+40),c,font=fit(d,c,B,48,600),fill=INK,anchor='mm')
    y+=100
# 下のお願い帯
# 下の帯：絵が透けて見えるよう、下に向かって少しずつ暗くする
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for yy in range(H-230,H):
    a=int(175*min(1,(yy-(H-230))/150)); sd.line((0,yy,W,yy),fill=(40,20,16,a))
im=Image.alpha_composite(im,sh); d=ImageDraw.Draw(im)
d.text((540,H-106),S['ask'],font=fit(d,S['ask'],B,46,1000),fill='white',anchor='mm',stroke_width=6,stroke_fill='#3A1F1A')
d.text((540,H-46),S['save'],font=fit(d,S['save'],B,38,1000),fill='#FFD93B',anchor='mm',stroke_width=6,stroke_fill='#3A1F1A')
im.convert('RGB').save(out,quality=92)
