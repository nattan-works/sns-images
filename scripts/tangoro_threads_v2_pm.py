"""たんごろう Threads 夕方（答え合わせ）の画像（2026-12-20 新しい形）
上：答え（大）＋意味 → 例文カード → 寄り添いの一言 → 下：お願い帯（絵文字など／保存）
使い方: python3 tangoro_threads_v2_pm.py scene.png out.jpg spec.json
"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,s): return ImageFont.truetype(p,s,index=0)
def fit(d,t,p,s,maxw):
    while s>24 and d.textlength(t,font=F(p,s))>maxw: s-=2
    return F(p,s)
scene,out,specf=sys.argv[1:4]
S=json.load(open(specf))
W,H=1080,1350
im=Image.open(scene).convert('RGB')
im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
top=S.get('crop_top',450); im=im.crop((0,top,W,top+H)).convert('RGBA')
veil=Image.new('RGBA',(W,H),(0,0,0,0)); vd=ImageDraw.Draw(veil)
for y in range(0,720): vd.line((0,y,W,y),fill=(255,250,240,int(160*(1-y/720))))
im=Image.alpha_composite(im,veil); d=ImageDraw.Draw(im)
d.rounded_rectangle((300,48,780,122),radius=37,fill='#F2547D')
d.text((540,85),'今朝のクイズの答え',font=F(B,42),fill='white',anchor='mm')
d.text((540,235),S['en'],font=fit(d,S['en'],B,170,960),fill='#F2547D',anchor='mm',stroke_width=12,stroke_fill='white')
d.text((540,365),'＝ '+S['ja'],font=F(B,58),fill='#2A2440',anchor='mm',stroke_width=7,stroke_fill='white')
d.rounded_rectangle((90,425,990,605),radius=24,fill=(255,255,255,235),outline='#2A2440',width=4)
d.text((540,488),S['ex_en'],font=fit(d,S['ex_en'],B,56,860),fill='#2A2440',anchor='mm')
d.text((540,560),S['ex_ja'],font=fit(d,S['ex_ja'],BD,36,860),fill='#555',anchor='mm')
d.rounded_rectangle((150,635,930,715),radius=40,fill='#FFD93B',outline='#2A2440',width=4)
d.text((540,675),S['yorisoi'],font=fit(d,S['yorisoi'],B,40,740),fill='#2A2440',anchor='mm')
d.rectangle((0,H-150,W,H),fill=(42,36,64,235))
d.text((540,H-108),S['ask'],font=fit(d,S['ask'],B,44,1000),fill='white',anchor='mm')
d.text((540,H-48),S['save'],font=fit(d,S['save'],B,38,1000),fill='#FFD93B',anchor='mm')
im.convert('RGB').save(out,quality=92)
