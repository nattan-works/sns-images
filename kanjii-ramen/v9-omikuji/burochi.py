# れんげちゃんのブローチを、お手本（ningenkai_v5）のものに入れかえる
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
k=1520/1080
a=cv2.imread('e/0102_top_moto.png');b=Image.open('../ningenkai/ningenkai_v5_densha.png').convert('RGB')
f=120*k/480;X=lambda x:330*k+x*f;Y=lambda y:1700*k+y*f
m=np.zeros(a.shape[:2],np.uint8)
pts=[(80,560),(95,470),(165,400),(170,380),(205,375),(245,250),(300,190),(345,190),(385,235),(370,330),(335,400),(375,430),(355,560),(290,650),(200,655),(120,620)]
cv2.fillPoly(m,[np.array([(X(x),Y(y)) for x,y in pts],np.int32)],255)
a=cv2.inpaint(a,m,9,cv2.INPAINT_TELEA)
o=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)).convert('RGBA')
fl=Image.new('RGBA',o.size,(168,60,46,255));mm=Image.fromarray(m).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(3))
low=Image.new('L',o.size,0);ImageDraw.Draw(low).rectangle((0,Y(400),o.width,o.height),fill=255);from PIL import ImageChops
o.paste(fl,(0,0),ImageChops.multiply(mm,low.filter(ImageFilter.GaussianBlur(6))))
c=b.crop((1185,1785,1315,1935)).resize((780,900),Image.LANCZOS)
P=[(85,600),(100,530),(170,450),(240,403),(340,350),(430,225),(500,140),(580,103),(650,115),(687,165),(677,215),(603,285),(553,370),(532,440),(570,440),(602,475),(602,570),(555,622),(500,580),(480,662),(420,740),(320,790),(220,780),(130,715)]
cm=Image.new('L',(780,900),0);ImageDraw.Draw(cm).polygon(P,fill=255);cm=cm.filter(ImageFilter.GaussianBlur(3))
tone=Image.new('RGB',c.size,(235,205,190));c=ImageChops.multiply(c,tone);c.putalpha(cm)
g=1.62/6;c=c.resize((round(780*g),round(900*g)),Image.LANCZOS)
px,py=int(X(212)-290*g),int(Y(485)-600*g)
sh=Image.new('RGBA',o.size,(0,0,0,0));sh.paste((60,10,10,130),(px+3,py+5),c.split()[3]);o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
o.alpha_composite(c,(px,py));o.convert('RGB').save('e/0102_top.png')
