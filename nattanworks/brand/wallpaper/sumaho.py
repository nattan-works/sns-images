# スマホ用：掛け軸の紙の中を、本物の「手」と落款に差し替えて 1290x2796 にする
# 使い方: sumaho.py work/sumaho_e.png te.png seal.png 出力.png
import cv2,numpy as np,sys
g=cv2.imread(sys.argv[1]); te=cv2.imread(sys.argv[2],-1); sl=cv2.imread(sys.argv[3],-1)
Z=2796/2048; r=cv2.resize(g,(round(944*Z),2796),interpolation=cv2.INTER_LANCZOS4); o=(r.shape[1]-1290)//2 if r.shape[1]>=1290 else 0
if r.shape[1]<1290: r=cv2.resize(r,(1290,2796),interpolation=cv2.INTER_CUBIC)
sx,sy=1290/944,Z
b=r.astype(np.float32)
x0,y0,x1,y1=[round(v) for v in (180*sx,620*sy,314*sx,888*sy)]
W,H=x1-x0,y1-y0
print(W,H,b[y0+8:y0+30,x0+8:x1-8].mean((0,1)),b[y1-20:y1-6,x0+8:x0+60].mean((0,1)))
c0=b[y0+8:y0+30,x0+8:x1-8].mean((0,1)); c1=b[y1-20:y1-6,x0+8:x0+60].mean((0,1)); t=np.linspace(0,1,H)[:,None,None]
p=np.broadcast_to(c0*(1-t)+c1*t,(H,W,3)).copy()
def paste(im,cx,cy,w,op=1.):
    h=round(im.shape[0]*w/im.shape[1]); a=im[...,3:]/255.; q=cv2.resize(np.dstack([im[...,:3]*a,a*255]).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
    y,x=int(cy-h/2),int(cx-w/2); Y0,X0=max(y,0),max(x,0); Y1,X1=min(y+h,H),min(x+w,W); q=q[Y0-y:Y1-y,X0-x:X1-x]; al=q[...,3:]/255.*op
    p[Y0:Y1,X0:X1]=p[Y0:Y1,X0:X1]*(1-al)+q[...,:3]*op
hsv=cv2.cvtColor(te[...,:3],cv2.COLOR_BGR2HSV); gold=((hsv[...,1]>70)&(hsv[...,2]>95)&(te[...,3]>120)).astype(np.uint8)*255
gold=cv2.morphologyEx(gold,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); gd=cv2.GaussianBlur(cv2.dilate(gold,np.ones((7,7),np.uint8)),(0,0),1.5)[...,None]/255.
q=te.astype(np.float32); q[...,:3]=q[...,:3]*(1-gd)+np.array([70,165,225])*gd; q[...,3:]=np.maximum(q[...,3:],gd*255)
paste(q,W/2,H*.43,round(W*.95),.95); paste(sl,W*.80,H*.875,round(W*.23),.95)
m=np.zeros((H,W),np.uint8); m[5:-5,5:-5]=255; m=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.
b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-m)+p*m
r=np.clip(b,0,255).astype(np.uint8); cv2.imwrite(sys.argv[4],r)
cv2.imwrite('/tmp/s.png',cv2.resize(r[600:1320,150:520],None,fx=1.6,fy=1.6)); cv2.imwrite('/tmp/f.png',r[850:2450])
