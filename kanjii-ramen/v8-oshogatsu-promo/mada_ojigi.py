# 7ページ目のおち：セーターの顔だけ、まだおじぎ（目をつぶって、器が前にかたむく）。クレジットなし
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('e/0101_hakushu.png').convert('RGB');B=(620,1880,900,2140);org=im.crop(B);c=org.resize((1120,1040),Image.LANCZOS);src=c.copy()
a=np.array(c);med=lambda x,y,r=10:tuple(int(v) for v in np.median(a[y-r:y+r,x-r:x+r].reshape(-1,3),axis=0))
def nuru(poly,col,b=6):
    m=Image.new('L',c.size,0);ImageDraw.Draw(m).polygon(poly,fill=255);m=m.filter(ImageFilter.GaussianBlur(b));c.paste(Image.new('RGB',c.size,col),(0,0),m)
nuru([(305,600),(310,555),(350,528),(420,528),(485,560),(485,605)],med(550,520));nuru([(640,605),(645,555),(700,522),(780,530),(825,560),(825,600)],med(590,520))
# 口をとじる（ひげの下）
nuru([(425,800),(470,790),(520,770),(560,725),(585,725),(630,770),(690,790),(705,805),(690,890),(600,928),(520,922),(445,870)],med(330,850),4)
h=(np.array(src).astype(int));yy,xx=np.mgrid[0:1040,0:1120]
hg=((h[...,1]>110)&(h[...,0]-h[...,2]>75)&(h[...,1]-h[...,2]>35)&(yy>615)&(yy<812)&(xx>205)&(xx<910))|(((xx-567)/70)**2+((yy-621)/50)**2<1)
c.paste(src,(0,0),Image.fromarray((hg*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.5)))
d=ImageDraw.Draw(c)
for x in(395,735):d.arc((x-72,505,x+72,600),15,165,fill=(38,18,14),width=17)
d.arc((520,790,614,850),200,340,fill=(48,20,16),width=9)
# 前にかたむける：上（めん）を広げ、下（顔）をちぢめる
A=np.array(c);n0,n1,n2,m1=20,455,972,640
new=np.arange(1040,dtype=np.float32);old=np.interp(new,[0,n0,m1,n2,1040],[0,n0,n1,n2,1040]).astype(np.float32)
mx=np.tile(np.arange(1120,dtype=np.float32),(1040,1));my=np.tile(old[:,None],(1,1120))
t=np.clip(np.minimum(mx-40,1080-mx)/60,0,1);my=my*t+np.arange(1040,dtype=np.float32)[:,None]*(1-t)
w=Image.fromarray(cv2.remap(A,mx,my.astype(np.float32),cv2.INTER_CUBIC))
q=ImageDraw.Draw(w);K=med(1060,700) if 0 else (214,172,136)
q.polygon([(90,240),(208,155),(207,236),(150,276),(119,322),(106,372),(90,400)],fill=K);q.polygon([(1018,228),(905,140),(921,214),(958,254),(990,310),(1003,372),(1018,400)],fill=K)   # うでの線の二重を消す
m=Image.new('L',w.size,0);z=ImageDraw.Draw(m);z.rectangle((0,0,97,700),fill=255);z.rectangle((1016,0,1120,700),fill=255);ImageDraw.Draw(m).polygon([(0,0),(352,0),(330,45),(215,152),(105,238),(0,272)],fill=255);ImageDraw.Draw(m).polygon([(778,0),(1120,0),(1120,262),(1010,226),(905,140),(815,55)],fill=255)
w.paste(src,(0,0),m.filter(ImageFilter.GaussianBlur(2)))
im.paste(w.resize(org.size,Image.LANCZOS),B[:2]);im.save('e/0101_mada_ojigi.png');w.save('/home/claude/work/w.png')
