# 1/4 お年玉：最初の1枚。python3 top.py 出力.png（文字：Luckiest Guy、白＋赤ふち／黄＋黒ふち、飾りなし）
import sys,os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/';F=os.environ.get('LG','/home/claude/tts/LG.ttf')
s=Image.open(H+'e/0104_top_moto.png').convert('RGB');k=s.width/920
o=s.crop((round(112*k),round(8*k),round(916*k),round(1437*k))).resize((1080,1920),Image.LANCZOS).convert('RGBA')  # 下の石を切る
def word(t,w,fill,ring,outer,a,cy):
    S=3;f=ImageFont.truetype(F,300);bw=f.getbbox(t)[2]-f.getbbox(t)[0];f=ImageFont.truetype(F,int(300*w*S/bw));b=f.getbbox(t);p=60*S
    im=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p),(0,0,0,0));d=ImageDraw.Draw(im);xy=(p-b[0],p-b[1])
    d.text((xy[0],xy[1]+6*S),t,font=f,fill=outer,stroke_width=20*S,stroke_fill=outer);d.text(xy,t,font=f,fill=outer,stroke_width=20*S,stroke_fill=outer)
    d.text(xy,t,font=f,fill=ring,stroke_width=9*S,stroke_fill=ring);d.text(xy,t,font=f,fill=fill)
    im=im.rotate(a,Image.BICUBIC,expand=True);im=im.resize((im.width//S,im.height//S),Image.LANCZOS);o.alpha_composite(im,(540-im.width//2,cy-im.height//2))
K=(28,18,24,255);W=(255,255,255,255);R=(214,20,34,255);Y=(255,214,30,255)
word('GRANDMA GAVE ME',800,W,R,K,2,318)
word('CASH!',640,Y,K,W,2,470)
word("...IT WASN'T FOR ME.",760,W,K,K,2,622)
o.convert('RGB').save(sys.argv[1])
