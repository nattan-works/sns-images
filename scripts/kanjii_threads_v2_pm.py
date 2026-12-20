"""かんじい Threads 夕方（答え合わせ）の画像（2026-12-20 新しい形）
上：答え（日本語・大）＋ローマ字＋意味 → 例文カード → 寄り添いの一言 → 下：お願い帯（ランダム／保存）
使い方: python3 kanjii_threads_v2_pm.py scene.png out.jpg spec.json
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
off=S.get('scene_y',230)
im=Image.new('RGB',(W,H)); im.paste(src.crop((0,0,W,2)).resize((W,max(off,1))),(0,0)); im.paste(src,(0,off))
im=im.convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle((290,44,790,118),radius=37,fill=RED)
d.text((540,81),"This morning's answer",font=F(B,40),fill='white',anchor='mm')
d.text((540,228),S['ja'],font=fit(d,S['ja'],B,150,980),fill=RED,anchor='mm',stroke_width=12,stroke_fill='white')
d.text((540,350),S['romaji']+'  =  '+S['meaning'],font=fit(d,S['romaji']+'  =  '+S['meaning'],B,54,980),fill=INK,anchor='mm',stroke_width=7,stroke_fill='white')
d.rounded_rectangle((70,405,1010,585),radius=24,fill=(255,255,255,240),outline=INK,width=4)
d.text((540,465),S['ex_ja'],font=fit(d,S['ex_ja'],B,46,880),fill=INK,anchor='mm')
d.text((540,538),S['ex_en'],font=fit(d,S['ex_en'],BD,34,880),fill='#555',anchor='mm')
d.rounded_rectangle((120,612,960,692),radius=40,fill='#FFD93B',outline=INK,width=4)
d.text((540,652),S['yorisoi'],font=fit(d,S['yorisoi'],B,40,800),fill=INK,anchor='mm')
# 下の帯：絵が透けて見えるよう、下に向かって少しずつ暗くする
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for yy in range(H-230,H):
    a=int(175*min(1,(yy-(H-230))/150)); sd.line((0,yy,W,yy),fill=(40,20,16,a))
im=Image.alpha_composite(im,sh); d=ImageDraw.Draw(im)
d.text((540,H-106),S['ask'],font=fit(d,S['ask'],B,46,1000),fill='white',anchor='mm',stroke_width=6,stroke_fill='#3A1F1A')
d.text((540,H-46),S['save'],font=fit(d,S['save'],B,38,1000),fill='#FFD93B',anchor='mm',stroke_width=6,stroke_fill='#3A1F1A')
im.convert('RGB').save(out,quality=92)
