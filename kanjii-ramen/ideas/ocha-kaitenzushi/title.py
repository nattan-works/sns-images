# 1枚目の文字入れ（かんじい「お茶（回転寿司）」）: python3 title.py 元の絵 出力
import sys
from PIL import Image,ImageDraw,ImageFont
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920),Image.LANCZOS);d=ImageDraw.Draw(im)
A=lambda s:ImageFont.truetype(sys.argv[3],s)
J=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',170)
N=(18,38,84)
def t(y,s,f,c,sw,sc): d.text((540,y),s,font=f,fill=c,stroke_width=sw,stroke_fill=sc,anchor='mm')
t(375,'WAIT... IS THIS',A(160),'white',14,N)
t(560,'A SINK?!',A(205),(255,214,40),14,N)
t(790,'お茶',J,N,14,'white')
im.save(sys.argv[2],quality=93)
