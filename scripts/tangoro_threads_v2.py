"""たんごろう Threads 朝の画像（2026-12-20 新しい形）
上：黄色の札（悩みへの呼びかけ）→ 学年＋パワーワード → 大きな問題 → 穴埋め → 下：お願い帯（♡／保存）
使い方: python3 tangoro_threads_v2.py scene.png out.jpg spec.json
"""
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,s): return ImageFont.truetype(p,s,index=0)
scene,out,specf=sys.argv[1:4]
S=json.load(open(specf))
W,H=1080,1350
im=Image.open(scene).convert('RGB')
sc=W/im.width; im=im.resize((W,round(im.height*sc)),Image.LANCZOS)
top=S.get('crop_top',430); im=im.crop((0,top,W,top+H))
# 上の文字が読めるよう、上の方をうっすら明るく
veil=Image.new('RGBA',(W,H),(0,0,0,0)); vd=ImageDraw.Draw(veil)
for y in range(0,640):
    a=int(150*(1-y/640)); vd.line((0,y,W,y),fill=(255,250,240,a))
im=Image.alpha_composite(im.convert('RGBA'),veil)
d=ImageDraw.Draw(im)
# 黄色の札
d.rounded_rectangle((60,48,1020,150),radius=18,fill='#FFD93B',outline='#2A2440',width=5)
d.text((540,99),S['callout'],font=F(B,68),fill='#E0283A',anchor='mm')
# 学年＋パワーワード
f=F(B,40); g=S['grade']; p=S['power']
gw=d.textlength(g,font=f); pw=d.textlength(p,font=f)
x0=540-(gw+pw+90)/2
d.rounded_rectangle((x0,180,x0+gw+pw+90,250),radius=35,fill='#F2547D')
d.rounded_rectangle((x0+6,186,x0+gw+46,244),radius=29,fill='white')
d.text((x0+26+gw/2,215),g,font=f,fill='#F2547D',anchor='mm')
d.text((x0+gw+66+pw/2,215),p,font=f,fill='white',anchor='mm')
# 大きな問題
d.text((540,350),'「'+S['ja']+'」',font=F(B,150),fill='white',anchor='mm',stroke_width=10,stroke_fill='#2A2440')
d.text((540,480),'って英語で言える？',font=F(B,62),fill='white',anchor='mm',stroke_width=7,stroke_fill='#2A2440')
# 穴埋め
letters=S['blank']; n=len(letters); bw=118; gap=22
x=540-(n*bw+(n-1)*gap)/2
for ch in letters:
    filled=ch!='_'
    d.rounded_rectangle((x,545,x+bw,665),radius=16,fill='white' if filled else (255,255,255,200),outline='#F2547D',width=5)
    if filled: d.text((x+bw/2,603),ch,font=F(B,84),fill='#2A2440',anchor='mm')
    else: d.line((x+28,640,x+bw-28,640),fill='#F2547D',width=8)
    x+=bw+gap
d.text((540,700),f'ヒント：{n}文字',font=F(BD,34),fill='#2A2440',anchor='mm',stroke_width=4,stroke_fill='white')
# 下のお願い帯
d.rectangle((0,H-150,W,H),fill=(42,36,64,235))
d.text((540,H-108),S['ask'],font=F(B,46),fill='white',anchor='mm')
d.text((540,H-48),S['save'],font=F(B,38),fill='#FFD93B',anchor='mm')
im.convert('RGB').save(out,quality=92)
