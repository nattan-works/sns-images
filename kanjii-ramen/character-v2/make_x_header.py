# Xのヘッダー 1500x500。左下はアイコンが重なるので空ける
src=open('/tmp/tbanner.py').read();i=src.index("W,H=2560,1440");exec(src[:i])
from PIL import Image,ImageDraw,ImageFont,ImageFilter
PF=lambda s,w='Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{w}.ttf',s)
W,H=1500,500
def put(o,ch,h,x,yb):
    c=ch.crop(ch.getbbox());w=int(c.width*h/c.height);c=c.resize((w,h),Image.LANCZOS);P=16
    a=Image.new('L',(w+2*P,h+2*P),0);a.paste(c.split()[3],(P,P));st=a.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1))
    o.paste('white',(x-P,yb-h-P),st);o.paste(c,(x,yb-h),c)
o=Image.new('RGB',(W,H),SKY);d=ImageDraw.Draw(o)
words='adventure picnic journey winter forest promise dream courage library island music treasure morning future'.split();k=0
for r,y in enumerate(range(20,H,88)):
    x=-40-(r%2)*90
    while x<W:
        t=words[k%len(words)];k+=1;d.text((x,y),t,font=PF(38),fill=(186,222,242));x+=d.textlength(t,font=PF(38))+80
d.rounded_rectangle((305,70,1120,330),48,fill='white')
d.text((825,122),'ゲームで',font=J(56),fill=NAVY,anchor='mm');d.text((825,212),'英単語',font=J(112),fill=NAVY,anchor='mm')
d.text((825,300),'たんごろう英単語｜tangoro-eitango.com',font=J(27),fill=NAVY,anchor='mm')
put(o,A,370,1090,506);put(o,HO,222,330,330)
o.save('tangoro_x_header.png')
# かんじい
src=open('/tmp/banner.py').read();j=src.index("# safe area");s=src[src.index("from PIL"):j].replace("W,H=2560,1440","W,H=1500,500").replace("R=150","R=80").replace("(R-6,R-46,R-86)","(R-3,R-24,R-45)").replace("width=9","width=5")
P0='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';P=P0
exec(s)
d=ImageDraw.Draw(o);d.rounded_rectangle((330,75,1170,320),48,fill=(251,248,243))
F=lambda s:ImageFont.truetype(P0,s)
d.text((750,155),'LEARN JAPANESE',font=F(80),fill=INK,anchor='mm');d.text((750,222),'with kanjii ramen  ·  1 word a day',font=F(34),fill=(34,58,110),anchor='mm');d.text((750,280),'kanjiiramen.com',font=F(30),fill=INK,anchor='mm')
import numpy as np
c=Image.open('/tmp/kanjii_v2_cut.png');put(o,c,380,1125,492)
o.save('kanjii_x_header.png')
p=Image.new('RGB',(1500,1020),'white');p.paste(Image.open('tangoro_x_header.png'),(0,0));p.paste(o,(0,520));p.save('hd.png')
