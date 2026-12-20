import sys
from PIL import Image, ImageDraw, ImageFont
line1, line2, out = sys.argv[1], sys.argv[2], sys.argv[3]
W,H=1080,1920
im=Image.new('RGBA',(W,H),(0,0,0,0))
S=3  # supersample
big=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(big)
x0,y0,x1,y1=62,224,1018,476
d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],radius=36*S,fill=(30,29,63,255),outline=(252,131,148,255),width=5*S)
big=big.resize((W,H),Image.LANCZOS); im.alpha_composite(big)
d=ImageDraw.Draw(im)
f1=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',78,index=0)
f2=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',56,index=0)
def c(t,f,y,col):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=col,anchor='la')
c(line1,f1,258,(252,131,148,255))
c(line2,f2,378,(255,255,255,255))
im.save(out)
