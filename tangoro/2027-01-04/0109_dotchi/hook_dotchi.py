# 1/9 文字さがし：冒頭の二択をくらべる見本。python3 hook_dotchi.py ゲームの1コマ.png （本番はゲームを録り直す）
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/'
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
B=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920))
t=B.crop((0,0,1080,600)).filter(ImageFilter.GaussianBlur(60));B.paste(t,(0,0))
b=B.crop((90,640,990,1540)).filter(ImageFilter.GaussianBlur(3));B.paste(b,(90,640))
def T(d,x,y,s,z,c,sw=0,sc=(20,16,30)):
    f=ImageFont.truetype(F,z,index=0);d.text((x,y),s,font=f,fill=c,anchor='mm',stroke_width=sw,stroke_fill=sc)
def make(n,lines,a,b2,q,tag='中学の英単語'):
    im=B.copy();d=ImageDraw.Draw(im)
    d.rounded_rectangle((350,140,730,215),38,fill=(25,32,80));T(d,540,176,tag,42,(255,255,255))
    for (s,z,c),y in zip(lines,(330,480)): T(d,540,y,s,z,c,16)
    for x,w in ((300,a),(780,b2)):
        d.rounded_rectangle((x-215,760,x+215,1010),36,fill=(255,253,240),outline=(20,16,30),width=10);T(d,x,880,w,88,(25,32,80))
    if q: T(d,540,1110,q,84,(255,255,255),14)
    im.save(H+n+'.jpg',quality=90)
W,Y=(255,255,255),(255,222,0)
make('0109_a_sabaku',[('デザートのつもりが、',98,W),('砂漠。',150,Y)],'desert','dessert','どっち？')
make('0109_b_dessert',[('「デザート」は、',110,W),('どっち？',150,Y)],'desert','dessert','')
make('0109_c_shizuka',[('「静かな」は、',110,W),('どっち？',150,Y)],'quiet','quite','')
# 直した版：文字盤の字を消し、「どっち？」を2つの札の間へ
def make2(n):
    im=B.copy();d=ImageDraw.Draw(im)
    d.rounded_rectangle((84,650,996,1540),30,fill=(255,253,240))
    d.rounded_rectangle((350,140,730,215),38,fill=(25,32,80));T(d,540,176,'中学の英単語',42,W)
    T(d,540,330,'デザートのつもりが、',98,W,16);T(d,540,490,'砂漠。',160,Y,18)
    for y,w in ((820,'dessert'),(1330,'desert')):
        d.rounded_rectangle((170,y-145,910,y+145),36,fill=W,outline=(20,16,30),width=10);T(d,540,y-8,w,168,(25,32,80))
    T(d,540,1072,'デザートは、どっち？',86,(214,40,40))
    im.save(H+n+'.jpg',quality=90)
make2('0109_a3_sabaku')   # a2は上下が逆で字が小さい版（採点に使った）
