import cv2,numpy as np,random
exec(open('/tmp/tango2.py').read().split("if __name__")[0])
im=cv2.imread('/home/claude/sns-images/tangoro/higgsfield/new-2026-12-12/hochan_expressions.png');k=2048/950
HO=cut(14,10,230,224)
im=cv2.imread('/home/claude/sns-images/tangoro/higgsfield/new-2026-12-12/tangoro_expressions.png');k=2048/1054
W,H=2560,1440
o=Image.new('RGB',(W,H),SKY);d=ImageDraw.Draw(o)
from PIL import ImageFont
PF=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
random.seed(4)
words='adventure picnic journey winter forest promise dream courage library island music treasure morning future garden bridge smile'.split()
y=70;i=0
while y<H:
    x=-60+(i%2)*170
    while x<W:
        t=words[i%len(words)];i+=1;w=d.textlength(t,font=PF(66))
        d.text((x,y),t,font=PF(66),fill=(186,222,242));x+=w+130
    y+=150;i+=3
d.rounded_rectangle((507,509,2053,931),64,fill='white')
def put(ch,h,x,yb,floor=None):
    c=ch.crop(ch.getbbox());w=int(c.width*h/c.height);c=c.resize((w,h),Image.LANCZOS);P=24
    a=Image.new('L',(w+2*P,h+2*P),0);a.paste(c.split()[3],(P,P));st=a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.2))
    if floor:
        m=Image.new('L',a.size,0);ImageDraw.Draw(m).rectangle((0,0,a.width,floor-(yb-h-P)),fill=255);from PIL import ImageChops;st=ImageChops.multiply(st,m)
        ca=c.split()[3];m2=Image.new('L',c.size,0);ImageDraw.Draw(m2).rectangle((0,0,w,floor-(yb-h)),fill=255);c.putalpha(ImageChops.multiply(ca,m2))
    o.paste('white',(x-P,yb-h-P),st);o.paste(c,(x,yb-h),c);return w
put(A,400,528,937,floor=931);put(HO,338,1716,939,floor=931)
cx=1345
d.text((cx,590),'ゲームで',font=J(84),fill=NAVY,anchor='mm')
d.text((cx,716),'英単語',font=J(158),fill=NAVY,anchor='mm')
t='たんごろう英単語｜1日1語、楽しく覚える';f=J(36);w=d.textlength(t,font=f)
d.rounded_rectangle((cx-w/2-30,826,cx+w/2+30,892),33,fill=(255,214,60));d.text((cx,858),t,font=f,fill=NAVY,anchor='mm')
print(cx-w/2-30,cx+w/2+30)
o.save('tangoro_youtube_banner.png');o.resize((1280,720),Image.LANCZOS).save('tb2.png')
Image.open('/tmp/tango_usual_1.png').save('/tmp/tangoro_icon.png')
