# 1/8 お茶：最初の1枚。python3 top.py 出力.png [nomoji]（文字：Anton。白＋黒ふち／黄〜オレンジ＋赤ふち、飾りなし）
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
# 後ろの3人とレーン：0108_ushiro_moto.png／手前の3人：0108_mae_moto.png の下半分（たてに縮んでいるので1.52倍に戻す）
k=2880/1080
u=Image.open(H+'e/0108_ushiro_moto.png').convert('RGB');f=Image.open(H+'e/0108_mae_moto.png').convert('RGB')
TOP,CU,CF,Z=266,704,1296,1.524          # 上に足す壁／後ろの絵の切れ目／手前の絵の切れ目／たての倍率
o=Image.new('RGB',(1080,1920))
back=u.crop((0,0,2880,round(CU*k))).resize((1080,CU),Image.LANCZOS)
o.paste(back.crop((0,0,1080,70)).resize((1080,70+TOP),Image.LANCZOS),(0,0));o.paste(back.crop((0,70,1080,CU)),(0,70+TOP))
Y0=TOP+CU
front=lambda y0,y1:f.crop((0,round(y0*k),2880,round(y1*k))).resize((1080,round((y1-y0)*Z)),Image.LANCZOS)
g=front(CF,1920);o.paste(g,(0,Y0))
pom=front(CF-8,CF+6);m=Image.new('L',pom.size,0);ImageDraw.Draw(m).ellipse((82,1,157,70),fill=255);o.paste(pom,(0,Y0-round(8*Z)),m.filter(ImageFilter.GaussianBlur(.8)))
# 文字の下から出る指を消す（となりのレーンのふちをうつす）
p=o.crop((432,758,540,817));m=Image.new('L',p.size,0);ImageDraw.Draw(m).rectangle((6,0,102,56),fill=255);o.paste(p,(322,758),m.filter(ImageFilter.GaussianBlur(3)))
# 湯気（蛇口の先から上へ。手にはかけない）
rng=np.random.default_rng(8);v=Image.new('L',(1080,1920),0)
for x0,am,ph,w0,al in((556,15,0,9,150),(584,20,1.7,11,125),(524,13,3.1,8,105)):
    l=Image.new('L',(1080,1920),0);d=ImageDraw.Draw(l)
    for i in range(170):
        t=i/170;yy=1196-t*190;xx=x0+am*np.sin(ph+t*6.5)*(.4+t);w=w0*(.6+1.5*t);d.ellipse((xx-w,yy-w*.8,xx+w,yy+w*.8),fill=int(1.5*al*np.sin(np.pi*min(1,t*1.02+.02))**.7))
    v=ImageChops.lighter(v,l.filter(ImageFilter.GaussianBlur(5)))
o.paste((255,255,255),(0,0),v)
o=o.convert('RGBA')
def word(t,w,top,bot,rings,cx,cy,rot=0):
    S=3;f0=ImageFont.truetype(H+'Anton.ttf',300);bb=f0.getbbox(t);f=ImageFont.truetype(H+'Anton.ttf',int(300*w*S/(bb[2]-bb[0])));bb=f.getbbox(t);p=50*S
    im=Image.new('RGBA',(bb[2]-bb[0]+2*p,bb[3]-bb[1]+2*p),(0,0,0,0));d=ImageDraw.Draw(im);xy=(p-bb[0],p-bb[1])
    for col,n in rings:
        d.text((xy[0],xy[1]+4*S),t,font=f,fill=col,stroke_width=n*S,stroke_fill=col);d.text(xy,t,font=f,fill=col,stroke_width=n*S,stroke_fill=col)
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text(xy,t,font=f,fill=255);h=im.height-2*p;g=np.clip((np.arange(im.height)-p)/h,0,1)[:,None,None]*np.ones((1,im.width,1));g=np.array(top)*(1-g)+np.array(bot)*g
    im.paste(Image.fromarray(g.astype('uint8')),(0,0),m);im=im.rotate(rot,Image.BICUBIC,expand=True).resize((im.width//S,im.height//S),Image.LANCZOS) if rot==0 else im.rotate(rot,Image.BICUBIC,expand=True)
    if rot:im=im.resize((im.width//S,im.height//S),Image.LANCZOS)
    o.alpha_composite(im,(round(cx-im.width/2),round(cy-im.height/2)))
K=(22,16,24)
if 'nomoji' not in sys.argv:
    word('I TRIED TO WASH MY HANDS.',800,(255,255,255),(240,240,240),[(K,12)],540,300)
    word('EVERYONE SCREAMED.',880,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,706,2)
o.convert('RGB').save(sys.argv[1])
