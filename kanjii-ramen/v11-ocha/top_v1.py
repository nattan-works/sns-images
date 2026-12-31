# 1/8 お茶：最初の1枚。python3 top.py 出力.png [nomoji]（文字：Anton。白＋黒ふち／黄〜オレンジ＋赤ふち、飾りなし）
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/'
a=Image.open(H+'e/0108_top_moto.png').convert('RGB').resize((2160,3840),Image.LANCZOS)
def soft(size,pts,blur=1.2,S=3):
    m=Image.new('L',(size[0]*S,size[1]*S),0);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
# 1) お湯のしずくを消す（右どなりの金属をうつす）
bx=(1070,2226,1116,2330);p=a.crop((1122,2226,1168,2330));m=Image.new('L',p.size,0);ImageDraw.Draw(m).rectangle((5,7,40,98),fill=255);a.paste(p,bx[:2],m.filter(ImageFilter.GaussianBlur(3)))
# 2) 黒いボタン（水がかかっていた上半分は、下半分を返して使う）
b=np.array(Image.open(H+'e/button_moto.png').convert('RGB'));b[:80,48:104]=b[::-1][:80,48:104];b=Image.fromarray(b)
m=Image.new('L',(480,480),0);ImageDraw.Draw(m).ellipse((48,46,432,434),fill=255);m=m.resize((160,160),Image.LANCZOS)
sh=Image.new('L',a.size,0);ImageDraw.Draw(sh).ellipse((1092-62,2374-52,1092+66,2374+84),fill=95);a.paste((70,60,55),(0,0),sh.filter(ImageFilter.GaussianBlur(11)));a.paste(b,(1092-80,2374-80),m)
# 3) 首から下げたカメラ（ほかの絵から切り取り）
k=1.035/2;q=[(168,580),(205,535),(292,487),(362,468),(368,428),(490,361),(543,381),(642,334),(716,366),(730,420),(744,690),(690,742),(560,832),(290,996),(192,958),(172,740)]
c=Image.open(H+'e/camera_moto.png').convert('RGB');cm=soft(c.size,[(x*k,y*k) for x,y in q],.8);z=.92
c=c.resize((round(500*z),round(560*z)),Image.LANCZOS);cm=cm.resize(c.size,Image.LANCZOS);ox,oy=48,3040
def sl(x):return float(np.interp(x,[180,230,290,334,400,480],[3100,3126,3156,3172,3158,3132]))   # そでの下の線
def strap(x0,x1,y1,w):
    t=[(x0-w/2,sl(x0-w/2)+2),(x0+w/2,sl(x0+w/2)+2),(x1+w/2,y1),(x1-w/2,y1)]
    a.paste((40,22,18),(0,0),soft(a.size,[(t[0][0]-4,t[0][1]),(t[1][0]+4,t[1][1]),(t[2][0]+4,t[2][1]),(t[3][0]-4,t[3][1])],.7,2));a.paste((104,54,38),(0,0),soft(a.size,t,.7,2))
lug=lambda x,y:(ox+x*k*z,oy+y*k*z)
L=lug(180,600);Rr=lug(705,372)
sh=Image.new('L',a.size,0);sh.paste(cm.point(lambda v:v*110//255),(ox+10,oy+16));a.paste((120,84,58),(0,0),sh.filter(ImageFilter.GaussianBlur(9)))
strap(206,L[0]+6,L[1]+4,24);strap(400,Rr[0]-4,Rr[1]+6,24)
o=Image.new('L',a.size,0);o.paste(cm,(ox,oy));a.paste((26,20,20),(0,0),o.filter(ImageFilter.MaxFilter(7)));a.paste(c,(ox,oy),cm)
# 4) 上の壁を足し、レーンの前の板を細くする
r=Image.new('RGB',(2160,3840));y=0
for s in(a.crop((0,0,2160,200)).resize((2160,420),Image.LANCZOS),a.crop((0,200,2160,1652)),a.crop((0,1742,2160,3840))):r.paste(s,(0,y));y+=s.height
o=r.resize((1080,1920),Image.LANCZOS).convert('RGBA')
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
    word('EVERYONE SCREAMED.',880,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,690,2)
o.convert('RGB').save(sys.argv[1])
