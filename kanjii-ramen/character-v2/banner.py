src=open('/tmp/emoji3.py').read();exec(src[:src.index("L=[(")])
from PIL import Image,ImageDraw,ImageFont
P0=P;W,H=2560,1440;YEL=(255,214,60);INK=(38,38,46);LINE=(250,201,38)
o=Image.new('RGB',(W*2,H*2),YEL);d=ImageDraw.Draw(o)
R=150
for r,y in enumerate(range(H*2+R*2,-R,-R//1)):
    for x in range(-R*2+(r%2)*R,W*2+R*2,R*2):
        d.ellipse((x-R,y-R,x+R,y+R),fill=YEL)
        for q in (R-6,R-46,R-86): d.ellipse((x-q,y-q,x+q,y+q),outline=LINE,width=9)
o=o.resize((W,H),Image.LANCZOS);d=ImageDraw.Draw(o)
# safe area 1546x423 centred: x 507-2053, y 509-931
d.rounded_rectangle((507,509,2053,931),60,fill=(251,248,243))
k=Image.open('/tmp/kanjii_v2.png').convert('RGB')
import numpy as np,cv2
a=np.asarray(k).astype(np.float32);bg=np.median(a[:80,:80].reshape(-1,3),0);ra=a/bg
c=Image.fromarray(np.clip(ra*np.array([251,248,243]),0,255).astype(np.uint8)).crop((150,40,1740,1890));h=404;c=c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
o.paste(c,(545,518))
F=lambda s:ImageFont.truetype(P0,s);J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
d.text((945,625),'LEARN JAPANESE',font=F(112),fill=INK,anchor='lm')
d.text((948,722),'with kanjii ramen  ·  1 word a day',font=F(52),fill=(34,58,110),anchor='lm')
x=948
for t in ('ありがとう','推し','先輩','温泉'):
    w=d.textlength(t,font=J(46));d.rounded_rectangle((x,790,x+w+56,872),41,fill=YEL);d.text((x+28,829),t,font=J(46),fill=INK,anchor='lm');x+=w+80
o.save('kanjii_youtube_banner.png');o.resize((1280,720)).save('b.png');print(Image.open('kanjii_youtube_banner.png').size)
