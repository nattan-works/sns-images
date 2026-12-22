"""看板の赤い面を周りの建物になじませる"""
import cv2,numpy as np
from PIL import Image,ImageOps
q=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/28c3457b-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR)
o=q.copy();H,W=q.shape[:2]
hsv=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)
red=(((hsv[...,0]>165)|(hsv[...,0]<6))&(hsv[...,1]>140)&(hsv[...,2]>50)).astype(np.uint8)
def fill(m,src):
    m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1)[...,None];o[:]=np.clip(o*(1-m)+src*m,0,255).astype(np.uint8)
# 右：後ろのビルをそのまま下へ伸ばす（1階ぶん約100.6px）
P=503;src=q.astype(np.float32).copy();y0=1492
for y in range(y0,H): src[y]=q[y-P] if y-P<y0 else q[y-2*P]
m=np.zeros((H,W),np.uint8);m[y0+4:,1012:]=1
# 左：同じビルの外壁の質感で、無地の壁にする
wall=q[180:1480,1368:1432].copy()
fine=q[1010:1105,1366:1436]
s=np.zeros_like(src);x0,x1,yy0,yy1=276,880,1504,1966
w=cv2.resize(q[560:900,1444:1510],(302,462),interpolation=cv2.INTER_CUBIC).astype(np.float32)
w=np.hstack([w,w[:,::-1]]);g=cv2.GaussianBlur(w,(0,0),25);w=(w-g)*.9
base=np.array([150,143,138],np.float32)
sh=np.linspace(1.06,.86,yy1-yy0)[:,None,None]*np.linspace(1.03,.95,x1-x0)[None,:,None]
face=base*sh+w[:yy1-yy0,:x1-x0]
for k in range(1,4): face[:,int((x1-x0)*k/4)-1:int((x1-x0)*k/4)+1]*=.82
for k in range(1,3): face[int((yy1-yy0)*k/3)-1:int((yy1-yy0)*k/3)+1]*=.82
face+=np.random.default_rng(1).normal(0,2,face.shape[:2])[...,None]
s[yy0:yy1,x0:x1]=face
ml=np.zeros((H,W),np.uint8);ml[yy0:yy1,x0:x1]=red[yy0:yy1,x0:x1]
c,_=cv2.findContours(ml,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);hull=cv2.convexHull(max(c,key=cv2.contourArea))
ml[:]=0;cv2.fillConvexPoly(ml,hull,1);ml=cv2.dilate(ml,np.ones((7,7),np.uint8))
fill(m,src);fill(ml,s)
cv2.polylines(o,[hull],True,(98,92,88),2,cv2.LINE_AA)
# ロゴ：周りの壁の色で埋める
lm=np.zeros((H,W),np.uint8);lm[1137:1184,756:801]=1
wl=np.repeat(q[:,738:754].mean(1,keepdims=True).astype(np.float32),W,1);fill(lm,cv2.GaussianBlur(wl,(1,9),0))
cv2.imwrite('ph.png',o)
cv2.imwrite('b1.jpg',cv2.resize(o[:,94:1228],(850,1511),interpolation=cv2.INTER_AREA))
