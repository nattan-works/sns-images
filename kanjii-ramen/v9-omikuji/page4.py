# 4ページ目：お守りだらけ＋絵馬 python3 page4.py 出力.png
import sys,os
from PIL import ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_omamori_ema.png').convert('RGB')
o=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
# 絵馬の字（木の目が見えるように、かけ合わせる）
Q=4;L=Image.new('RGB',(300*Q,190*Q),'white');d=ImageDraw.Draw(L);f=ImageFont.truetype(F2,66*Q);INK_=(30,24,30)
for t,yy,n,c in(('GOOD',44,54,INK_),('LUCK,',90,54,INK_),('PLEASE!',137,47,(200,20,30))):d.text((88*Q,yy*Q),t,font=ImageFont.truetype(F2,n*Q),fill=c,anchor='mm')
L=L.rotate(-1.2,Image.BICUBIC,fillcolor='white').resize((300,190),Image.LANCZOS);x,y=664,1000
b=o.crop((x,y,x+300,y+190)).convert('RGB');o.paste(ImageChops.multiply(b,L),(x,y))
# 主役はおみくじ。お守りと絵馬は小さく＋α（12/29 本人）
put(o,word('BAD LUCK? HMM...',F2,104,W,W,0,K,15,K,9,860),540,330,3)
put(o,word('JUST IN CASE!',F2,250,YT,YB,0,K,25,K,17,880),540,512,3)
def fuda(t,cx,cy,tip,col,n=54):
    f=ImageFont.truetype(F2,n*2);w=ImageDraw.Draw(o).textlength(t,font=f)/2+40;b=Image.new('RGBA',(2160,3840),(0,0,0,0));d=ImageDraw.Draw(b);h=n*.62
    for g,c in((13,K),(5,W),(0,col)):d.polygon([((cx-20)*2-g*1.3,(cy+h-8)*2),((cx+20)*2+g*1.3,(cy+h-8)*2),(tip[0]*2,tip[1]*2+g*1.6)],fill=c+(255,))
    for g,c in((13,K),(5,W),(0,col)):d.rounded_rectangle(((cx-w/2)*2-g,(cy-h)*2-g,(cx+w/2)*2+g,(cy+h)*2+g),26+g,fill=c+(255,))
    d.polygon([((cx-18)*2,(cy+h-10)*2),((cx+18)*2,(cy+h-10)*2),(tip[0]*2,tip[1]*2-12)],fill=col+(255,))
    d.text((cx*2,cy*2+3),t,font=f,fill=W,anchor='mm');o.alpha_composite(b.resize((1080,1920),Image.LANCZOS))
fuda('+ LUCKY CHARMS',218,866,(286,972),(24,108,200),50);fuda('+ A WISH',826,866,(806,930),(214,18,32),50)
o.convert('RGB').save(sys.argv[1])
