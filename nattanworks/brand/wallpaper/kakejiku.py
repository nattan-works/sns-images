# 掛け軸の梅の絵を、ひとてまじゃぱんの「手」（書道＋金継ぎ）と落款に入れかえる
# 使い方: kakejiku.py 壁紙2560.png hitotema-te-shodo-kintsugi.png seal-hitotema.png 出力名
import cv2,numpy as np,sys
b=cv2.imread(sys.argv[1]).astype(np.float32); te=cv2.imread(sys.argv[2],-1); sl=cv2.imread(sys.argv[3],-1)
z=2.4; C=lambda x,y:(1660+x/z,20+y/z)
quad=np.float32([C(165,393),C(454,392),C(469,986),C(178,987)])   # 紙の四すみ
W,H=600,1236
p=np.zeros((H,W,3),np.float32); g=np.linspace(0,1,H)[:,None,None]
p[:]=np.array([222,238,250])*(1-g)+np.array([216,232,247])*g
rng=np.random.default_rng(3); n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),2.2); p+=n[...,None]*9
def paste(im,cx,cy,w,op=1.):
    h=round(im.shape[0]*w/im.shape[1]); a=im[...,3:]/255.; q=cv2.resize(np.dstack([im[...,:3]*a,a*255]).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
    y,x=int(cy-h/2),int(cx-w/2); y0,x0=max(y,0),max(x,0); y1,x1=min(y+h,H),min(x+w,W); q=q[y0-y:y1-y,x0-x:x1-x]; al=q[...,3:]/255.*op
    p[y0:y1,x0:x1]=p[y0:y1,x0:x1]*(1-al)+q[...,:3]*op
# 金の線は小さくなると見えにくいので、少し太く明るくする
hsv=cv2.cvtColor(te[...,:3],cv2.COLOR_BGR2HSV); gold=((hsv[...,1]>70)&(hsv[...,2]>95)&(te[...,3]>120)).astype(np.uint8)*255
gold=cv2.morphologyEx(gold,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); gd=cv2.GaussianBlur(cv2.dilate(gold,np.ones((9,9),np.uint8)),(0,0),1.5)[...,None]/255.
t=te.astype(np.float32); t[...,:3]=t[...,:3]*(1-gd)+np.array([70,165,225])*gd; t[...,3:]=np.maximum(t[...,3:],gd*255)
paste(t,300,540,560,.95); paste(sl,478,1085,130,.95)
M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),quad); S=4
M4=np.diag([S,S,1.]).astype(np.float64)@np.array([[1,0,-1700],[0,1,-160],[0,0,1.]])@M
sz=(200*S,300*S)
w=cv2.warpPerspective(np.clip(p,0,255).astype(np.uint8),M4,sz,flags=cv2.INTER_AREA); m=cv2.warpPerspective(cv2.erode(np.pad(np.full((H-2,W-2),255,np.uint8),1),np.ones((13,13),np.uint8)),M4,sz)
w=cv2.resize(w,(200,300),interpolation=cv2.INTER_AREA).astype(np.float32); m=cv2.resize(m,(200,300),interpolation=cv2.INTER_AREA)[...,None]/255.
r=b.copy(); r[160:460,1700:1900]=r[160:460,1700:1900]*(1-m)+w*m
r=np.clip(r,0,255).astype(np.uint8)
# 枠に残った赤い点と、枝の先のあとを、となりの同じ模様でかくす
def utsusu(x0,y0,x1,y1,dx,dy):
    s=r[y0+dy:y1+dy,x0+dx:x1+dx].astype(np.float32); m=np.zeros((y1-y0,x1-x0),np.uint8); m[2:-2,2:-2]=255; m=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.
    r[y0:y1,x0:x1]=(r[y0:y1,x0:x1]*(1-m)+s*m).astype(np.uint8)
utsusu(1710,262,1731,281,0,-22)
utsusu(1822,425,1853,434,-34,0)
o=sys.argv[4]; cv2.imwrite(o+'_2560x1440.png',r); cv2.imwrite(o+'_1920x1080.png',cv2.resize(r,(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/s.png',cv2.resize(r[20:520,1660:1960],None,fx=2.4,fy=2.4,interpolation=3)); cv2.imwrite('/tmp/full.jpg',cv2.resize(r,(1600,900),interpolation=cv2.INTER_AREA))
