# 4ページ目：セーターの顔を、かんじい本人と同じ「ほほー」の顔に描き直す（クレジットなし）。python3 hohoo.py
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math
im=Image.open('e/0101_temizu_moto.png').convert('RGB');B=(270,1340,560,1660);S=8;k=S/4
org=im.crop(B);c=org.resize((290*S,320*S),Image.LANCZOS)
R=lambda *v:tuple(int(x*k) for x in v)
def nuru(poly,src,bl=10):  # src だけずらした場所の赤い地をうつす
    m=Image.new('L',c.size,0);ImageDraw.Draw(m).polygon([R(*p) for p in poly],fill=255);m=m.filter(ImageFilter.GaussianBlur(bl*k/2))
    a=np.array(c).astype(float);h,w=a.shape[:2]
    # 地の色：まわりの赤の平均＋ざらざら
    red=np.array(Image.new('RGB',c.size,src)).astype(float)
    n=np.random.default_rng(3).normal(0,1,(h//8,w//8));n=np.array(Image.fromarray((n*30+128).clip(0,255).astype('uint8')).resize((w,h),Image.BICUBIC)).astype(float)-128
    red+=n[...,None]*.16
    q=np.array(m)[...,None]/255.;return Image.fromarray((a*(1-q)+red*q).clip(0,255).astype('uint8'))
s=np.array(org.resize((1160,1280),Image.LANCZOS))
med=lambda x,y,r=14:tuple(int(v) for v in np.median(s[y-r:y+r,x-r:x+r].reshape(-1,3),axis=0))
top=med(660,720);lo=med(420,1075,10);l=med(180,700);r=med(1010,640,8)
c=nuru([(335,588),(585,585),(590,775),(400,825),(375,790)],med(620,690,10))
c=nuru([(745,740),(765,585),(940,600),(940,680),(890,800),(850,805)],med(700,660,10))
c=nuru([(195,630),(270,630),(270,790),(195,790)],l,8);c=nuru([(950,615),(1005,615),(1005,755),(950,755)],r,8)
# 口：ひげより下だけぬる
c=nuru([(470,1040),(520,968),(560,940),(640,905),(665,890),(690,905),(745,955),(790,1000),(790,1070),(480,1085)],lo,5)
d=ImageDraw.Draw(c);INK=(48,22,16)
def el(x,y,a,b,**w):d.ellipse(R(x-a,y-b,x+a,y+b),**w)
# 目：かんじいと同じで、手のほう（右下）を見る
for x,y,a,b in((490,735,76,88),(815,722,70,84)):
    el(x,y,a+7,b+7,fill=INK);el(x,y,a,b,fill=(244,236,226))
    px,py=x+24,y+30;el(px,py,31,38,fill=(40,20,14));el(px+3,py+6,21,25,fill=(92,52,30));el(px,py,15,19,fill=(28,14,10));el(px-10,py-16,10,12,fill=(255,255,255))
    d.arc(R(x-a-9,y-b-12,x+a+9,y+b),200,340,fill=INK,width=int(13*k))
# まゆげ：高く、まるく上がる
def brow(p0,p1,p2,w):
    P=[];n=40
    for i in range(n+1):
        t=i/n;x=(1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0];y=(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1];P.append((x,y,w*(.55+.45*math.sin(math.pi*min(1,t*1.0)))))
    for e,cl in((6,(40,20,14)),(0,(78,42,26))):
        for x,y,q in P:el(x,y,q+e,q+e,fill=cl)
brow((395,628),(480,535),(575,600),17);brow((745,592),(830,522),(905,610),16)
# 口：「ほ」のまるい口
el(640,1012,62,60,fill=INK);el(640,1012,53,51,fill=(96,22,24));m=Image.new('L',c.size,0);ImageDraw.Draw(m).ellipse(R(587,961,693,1063),fill=255)
t=Image.new('RGB',c.size,(222,104,100));u=Image.new('L',c.size,0);ImageDraw.Draw(u).ellipse(R(592,1022,688,1100),fill=255)
from PIL import ImageChops;c.paste(t,(0,0),ImageChops.multiply(m,u))
# ひげと鼻は元の絵を上にもどす（黄色と鼻）
o=org.resize(c.size,Image.LANCZOS);a=np.array(o).astype(int);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];yy=yy/k;xx=xx/k
hige=(a[...,1]>105)&(a[...,0]-a[...,2]>70)&(a[...,1]-a[...,2]>30)&(yy>800)&(yy<1040)&(xx>265)&(xx<940)
hige|=((xx-667)/64)**2+((yy-813)/54)**2<1
M=Image.fromarray((hige*255).astype('uint8')).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(2))
c.paste(o,(0,0),M)
im.paste(c.resize(org.size,Image.LANCZOS),B[:2]);im.save('e/0101_temizu.png')
