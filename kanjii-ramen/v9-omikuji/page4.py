# 4ページ目：お守りだらけ＋絵馬 python3 page4.py 出力.png
import sys,os
from PIL import ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_omamori_ema.png').convert('RGB')
o=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
# 絵馬の字（木の目が見えるように、かけ合わせる）
Q=4;L=Image.new('RGB',(300*Q,190*Q),'white');d=ImageDraw.Draw(L);f=ImageFont.truetype(F2,66*Q);INK_=(30,24,30)
d.text((150*Q,66*Q),'GOOD LUCK,',font=ImageFont.truetype(F2,60*Q),fill=INK_,anchor='mm');d.text((150*Q,130*Q),'PLEASE!',font=ImageFont.truetype(F2,66*Q),fill=(200,20,30),anchor='mm')
L=L.rotate(-1.2,Image.BICUBIC,fillcolor='white').resize((300,190),Image.LANCZOS);x,y=664,1000
b=o.crop((x,y,x+300,y+190)).convert('RGB');o.paste(ImageChops.multiply(b,L),(x,y))
put(o,word('JUST IN CASE...',F2,124,W,W,0,K,15,K,9,860),540,330,3)
put(o,word('8 LUCKY CHARMS!',F2,210,YT,YB,0,K,24,K,16,890),540,494,3)
put(o,word('+ A WISH ON WOOD',F2,120,W,W,0,(214,18,32),18,K,10,760),540,664,3)
o.convert('RGB').save(sys.argv[1])
