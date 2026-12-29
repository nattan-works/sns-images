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
INK=(28,24,38)
def badge(o,n,cx,cy,r=74):
    l=Image.new('RGBA',(r*4+40,)*2,(0,0,0,0));d=ImageDraw.Draw(l);c=r*2+20;d.ellipse((c-2*r,c-2*r,c+2*r,c+2*r),fill=INK+(255,));d.ellipse((c-2*r+18,c-2*r+18,c+2*r-18,c+2*r-18),fill=(214,20,34,255))
    l=l.resize((l.width//2,)*2,Image.LANCZOS);ImageDraw.Draw(l).text((l.width/2,l.height/2+2),str(n),font=ImageFont.truetype(F3,int(r*1.25)),fill='white',anchor='mm');o.alpha_composite(l,(int(cx-l.width/2),int(cy-l.height/2)))
st=sys.argv[2];cx,cy,r=C1 if st=='1' else C5
dim=Image.blend(s,Image.new('RGB',s.size,(20,14,24)),.28);m=Image.new('L',s.size,0);ImageDraw.Draw(m).ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill=255)
hand=s.crop((0,820,1080,1920))
o=Image.blend(s,dim,.55);o.paste(s,(0,0),m.filter(ImageFilter.GaussianBlur(3)));o=o.convert('RGBA')
l=Image.new('RGBA',(2160,3840),(0,0,0,0));d=ImageDraw.Draw(l);R=(r+16)*2
d.ellipse((cx*2-R-8,cy*2-R-8,cx*2+R+8,cy*2+R+8),outline=(40,20,10,255),width=34);d.ellipse((cx*2-R,cy*2-R,cx*2+R,cy*2+R),outline=(255,222,40,255),width=18)
o.alpha_composite(l.resize((1080,1920),Image.LANCZOS));RD=(214,20,34)
if st=='1':
    put(o,word('MANY PEOPLE GIVE',F3,84,W,W,0,K,17,K,9,790),592,330,0);badge(o,3,122,330)
    put(o,word('100 YEN',F3,190,W,W,0,K,28,K,16,880),540,500,-2)
else:
    put(o,word('BUT 5 YEN IS SPECIAL!',F3,86,YT,YB,0,RD,20,RD,10,800),592,322,-2);badge(o,3,122,322)
    for y,k,r,e in((412,'五円','ごえん','= 5 yen'),(558,'ご縁','  　えん','= good connection')):
        d=ImageDraw.Draw(o);d.rounded_rectangle((44,y,1036,y+134),36,fill=(255,255,255),outline=INK,width=8);f=J(84);d.text((66,y+117),k,font=f,fill=RD,anchor='ls')
        if k=='五円':d.text((108,y+27),'ご',font=J(28),fill=RD,anchor='mm');d.text((192,y+27),'えん',font=J(28),fill=RD,anchor='mm')
        else:d.text((192,y+27),'えん',font=J(28),fill=RD,anchor='mm')
        d.text((262,y+72),'go-en',font=P(56),fill=RD,anchor='lm');d.text((452,y+72),e,font=P(56),fill=INK,anchor='lm')
d=ImageDraw.Draw(o);d.text((540,668 if st=='1' else 752),'Any amount is OK!' if st=='1' else 'Same sound!',font=P(50),fill=(28,24,38),stroke_width=10,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
