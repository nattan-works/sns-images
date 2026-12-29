# 1/1 初もうで：お賽銭の場面（かんじいの手のひら）。python3 osaisen.py 出力.png 1|2
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
from PIL import ImageEnhance
J=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',n)
P=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',n)
s=Image.open(H+'e/0101_tenohira.png').convert('RGB');s=s.resize((1080,round(s.height*1080/s.width)),Image.LANCZOS).crop((0,0,1080,1920)) if s.height*1080/s.width>=1920 else s.resize((1080,1920),Image.LANCZOS)
C1,C5=(441,1335,128),(699,1343,124)                                  # 100円玉、5円玉（中心と半径）
m=Image.new('L',s.size,0);ImageDraw.Draw(m).ellipse((C1[0]-C1[2],C1[1]-C1[2],C1[0]+C1[2],C1[1]+C1[2]),fill=255)
s.paste(ImageEnhance.Brightness(s).enhance(1.22),(0,0),m.filter(ImageFilter.GaussianBlur(2)))      # 100円玉を少し明るく
st=sys.argv[2];cx,cy,r=C1 if st=='1' else C5
dim=Image.blend(s,Image.new('RGB',s.size,(20,14,24)),.28);m=Image.new('L',s.size,0);ImageDraw.Draw(m).ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill=255)
hand=s.crop((0,820,1080,1920))
o=Image.blend(s,dim,.55);o.paste(s,(0,0),m.filter(ImageFilter.GaussianBlur(3)));o=o.convert('RGBA')
l=Image.new('RGBA',(2160,3840),(0,0,0,0));d=ImageDraw.Draw(l);R=(r+16)*2
d.ellipse((cx*2-R-8,cy*2-R-8,cx*2+R+8,cy*2+R+8),outline=(40,20,10,255),width=34);d.ellipse((cx*2-R,cy*2-R,cx*2+R,cy*2+R),outline=(255,222,40,255),width=18)
o.alpha_composite(l.resize((1080,1920),Image.LANCZOS));RD=(214,20,34)
if st=='1':
    put(o,word('MANY PEOPLE GIVE',F3,84,W,W,0,K,17,K,9,920),540,330,0)
    put(o,word('100 YEN',F3,190,W,W,0,K,28,K,16,880),540,500,-2)
else:
    put(o,word('BUT 5 YEN IS SPECIAL!',F3,86,YT,YB,0,RD,20,RD,10,930),540,322,-2)
    d=ImageDraw.Draw(o);d.rounded_rectangle((70,420,1010,690),44,fill=(255,255,255),outline=(28,24,38),width=9)
    d.text((540,474),'5 yen = go-en',font=P(58),fill=(28,24,38),anchor='mm')
    f=J(130);w=d.textlength('ご縁',font=f);d.text((290,600),'ご縁',font=f,fill=RD,anchor='mm');d.text((290+w*.25,526),'えん',font=J(32),fill=RD,anchor='mm')
    d.text((445,574),'= a good',font=P(58),fill=(28,24,38),anchor='lm');d.text((500,636),'connection',font=P(58),fill=(28,24,38),anchor='lm')
d=ImageDraw.Draw(o);d.text((540,668 if st=='1' else 752),'Any amount is OK!',font=P(50),fill=(28,24,38),stroke_width=10,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
