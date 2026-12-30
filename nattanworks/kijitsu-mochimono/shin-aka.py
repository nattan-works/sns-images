# 筆箱の写真：赤えんぴつの芯が黒くできたので、芯だけ赤にする
from PIL import Image, ImageFilter
import numpy as np
im=Image.open('e/fudebako.png').convert('RGB');a=np.asarray(im).astype(float)
x0,y0,x1,y1=494,1784,543,1830
c=a[y0:y1,x0:x1];mx=c.max(2);mn=c.min(2)
m=((mx-mn)<38)&(mx<175)
M=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.9))
k=(np.asarray(M)/255.)[...,None];l=c.mean(2,keepdims=True)
red=np.clip(np.concatenate([l*1.15+95,l*.45+8,l*.42+8],2),0,255)
a[y0:y1,x0:x1]=c*(1-k)+red*k
Image.fromarray(a.astype('uint8')).save('e/fudebako-aka.png')
