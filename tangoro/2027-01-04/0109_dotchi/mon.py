# 着物の紋のくずれだけを、丸いTに直す。python3 mon.py もと.png 出力.png
import sys
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB').resize((1800,3200),Image.LANCZOS)
S=4;NAVY=im.getpixel((540+215,1540+500))
for x,y,r,a in ((106,535,20,12),(177,543,20,4),(316,519,19,0),(368,569,20,-8),(92,656,20,10)):
    x+=540;y+=1540;c=NAVY
    n=2*r+8;t=Image.new('RGBA',(n*S,n*S),(0,0,0,0));d=ImageDraw.Draw(t);m=n*S/2;q=(r-3.5)*S
    d.ellipse((m-q,m-q,m+q,m+q),fill=c+(255,));w=(196,204,218,255)
    d.rectangle((m-10*S,m-9*S,m+10*S,m-4*S),fill=w);d.rectangle((m-2.6*S,m-9*S,m+2.6*S,m+10*S),fill=w)
    t=t.rotate(a,Image.BICUBIC).resize((n,n),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6));im.paste(t,(round(x-n/2),round(y-n/2)),t)
im.save(sys.argv[2])
