# なったんワークスの壁紙：目を少し寄せる＋えびしを足す（新しい絵の生成なし）
import cv2, numpy as np, sys
base,cat,out=sys.argv[1:4]
MOVE=float(sys.argv[4]) if len(sys.argv)>4 else 7.0   # 片目を寄せる量（2560幅でのpx）
im=cv2.imread(base)
# --- 目 ---
X0,Y0,Z=1880,480,5
ax=np.array([465.,-80.]);ax/=np.linalg.norm(ax)
yy,xx=np.mgrid[0:220,0:250].astype(np.float32)
dx=np.zeros_like(xx);dy=np.zeros_like(xx)
for (cx,cy,rx,ry,s) in [(330,578,92,84,1),(812,498,88,84,-1)]:
    d=np.sqrt(((xx*Z-cx-s*MOVE*Z*ax[0])/rx)**2+((yy*Z-cy-s*MOVE*Z*ax[1])/ry)**2)
    w=np.clip((1.85-d)/.85,0,1); w=w*w*(3-2*w)
    dx-=w*s*MOVE*ax[0]; dy-=w*s*MOVE*ax[1]
p=im[Y0:Y0+220,X0:X0+250].copy(); p0=p.copy()
# 頬の白い点は伸びないように、いったん消して、動かしたあと元の場所に描き直す
dots=[(321,701,13),(892,573,10),(926,604,9)]
m=np.zeros(p.shape[:2],np.uint8)
for u,v,q in dots+[(915,551,5)]: cv2.circle(m,(round(u/Z),round(v/Z)),round(q/Z)+2,255,-1)
p=cv2.inpaint(p,m,4,cv2.INPAINT_TELEA)
im[Y0:Y0+220,X0:X0+250]=cv2.remap(p,xx+dx.astype(np.float32),yy+dy.astype(np.float32),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
big=np.zeros((220*8,250*8),np.uint8)
for u,v,q in dots: cv2.circle(big,(round(u/Z*8),round(v/Z*8)),round(q/Z*8),255,-1)
k=cv2.resize(big,(250,220),interpolation=cv2.INTER_AREA)[...,None]/255.*.92
q=im[Y0:Y0+220,X0:X0+250]; im[Y0:Y0+220,X0:X0+250]=(q*(1-k)+np.array([250,252,255])*k).astype(np.uint8)
# --- えびし --- 下絵（work/ebishi_shitae.png）をぬいぐるみの質感に描き直した絵から、えびしの部分だけを移す
g=cv2.resize(cv2.imread(cat),(1200,1200),interpolation=cv2.INTER_AREA)
X,Y,S=1030,690,400
m=np.zeros((1200,1200),np.uint8)
head=[(462,582),(500,578),(560,610),(640,608),(700,576),(735,585),(745,650),(745,735),(762,760),(762,800),(735,812),(700,830),(500,830),(470,815),(430,800),(425,745),(448,735),(450,650)]
cv2.fillPoly(m,[np.array(head)],255)
cv2.fillPoly(m,[np.array([(490,815),(725,815),(735,850),(760,808),(800,800),(832,820),(828,860),(790,895),(770,945),(800,965),(740,985),(620,990),(500,985),(420,970),(420,935),(462,925),(470,880)])],255)
m=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)),(0,0),3)
k=np.zeros_like(m); cv2.ellipse(k,(605,945),(225,42),0,0,360,255,-1); m=np.maximum(m,cv2.GaussianBlur(k,(0,0),14))  # 影のふちをなじませる
o=cv2.resize(im[Y:Y+S,X:X+S],(1200,1200),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
# 色の差は、影のかからない場所（着物・テーブル・スカーフ）でくらべる
ring=np.zeros(m.shape,bool); ring[850:930,260:400]=1; ring[470:560,560:640]=1; ring[780:1000,850:900]=1; ring[660:700,320:420]=1
off=(o[ring].mean(0)-g[ring].mean(0))*.6; print('色の差',off)
A=cv2.resize(m,(S,S),interpolation=cv2.INTER_AREA)[...,None]/255.
G=cv2.resize(np.clip(g+off,0,255).astype(np.uint8),(S,S),interpolation=cv2.INTER_AREA)
r=im.astype(np.float32); r[Y:Y+S,X:X+S]=r[Y:Y+S,X:X+S]*(1-A)+G*A
r=np.clip(r,0,255).astype(np.uint8)
cv2.imwrite(out+'_2560x1440.png',r)
cv2.imwrite(out+'_1920x1080.png',cv2.resize(r,(1920,1080),interpolation=cv2.INTER_AREA))
f=np.hstack([cv2.resize(p0,None,fx=3,fy=3,interpolation=3),cv2.resize(r[Y0:Y0+220,X0:X0+250],None,fx=3,fy=3,interpolation=3)])
cv2.imwrite('/tmp/cmp.png',f); cv2.imwrite('/tmp/full.jpg',cv2.resize(r,(1600,900),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/cat.png',cv2.resize(r[690:1070,1040:1420],None,fx=3,fy=3,interpolation=3))
