# 手を振る3人の絵：ぐるちゃんの目をはちみつ色に
import sys,numpy as np
from PIL import Image,ImageFilter
im=Image.open(sys.argv[1]).convert('RGBA');A=np.array(im).astype(float)
for x0,y0,x1,y1 in((374,744,428,816),(470,744,528,816)):
    r=A[y0:y1,x0:x1,:3];l=r.mean(2);blue=r[...,2]-r[...,0]
    w=np.clip((blue-2)/14,0,1)*np.clip((225-l)/40,0,1)
    w=np.array(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)))/255.
    g=np.clip((l-25)/100,0,1.1)[...,None];n=(np.array((222,136,42))*(.36+.74*g)).clip(0,255);w=w[...,None]
    r[...]=r*(1-w)+n*w
Image.fromarray(A.clip(0,255).astype('uint8'),'RGBA').save(sys.argv[2])
