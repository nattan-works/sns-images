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
# --- えびし ---
c=cv2.imread(cat,cv2.IMREAD_UNCHANGED); H=185; W=round(c.shape[1]*H/c.shape[0])
a=c[:,:,3:]/255.; pm=np.dstack([c[:,:,:3]*a,a*255]).astype(np.float32)
pm=cv2.resize(pm,(W,H),interpolation=cv2.INTER_AREA)
x,y=1692,801   # テーブルの上、れんげちゃんの右どなり（ぬいぐるみの大きさ）
sh=np.zeros(im.shape[:2],np.uint8)
cv2.ellipse(sh,(x+82,y+H-5),(66,8),0,0,360,130,-1)
cv2.ellipse(sh,(x+66,y+H-3),(72,10),0,0,360,60,-1)
sh=cv2.GaussianBlur(sh,(0,0),5)[...,None]/255.
r=im.astype(np.float32); r=r*(1-sh)+r*np.array([.55,.66,.80])*sh
al=pm[:,:,3:]/255.
pm[:,:,:3]=pm[:,:,:3]*.90+np.array([38,52,78])*.10*al   # まわりの絵に線の濃さをなじませる
r[y:y+H,x:x+W]=r[y:y+H,x:x+W]*(1-al)+pm[:,:,:3]
r=np.clip(r,0,255).astype(np.uint8)
cv2.imwrite(out+'_2560x1440.png',r)
cv2.imwrite(out+'_1920x1080.png',cv2.resize(r,(1920,1080),interpolation=cv2.INTER_AREA))
f=np.hstack([cv2.resize(p0,None,fx=3,fy=3,interpolation=3),cv2.resize(r[Y0:Y0+220,X0:X0+250],None,fx=3,fy=3,interpolation=3)])
cv2.imwrite('/tmp/cmp.png',f); cv2.imwrite('/tmp/full.jpg',cv2.resize(r,(1600,900),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/cat.png',cv2.resize(r[650:1100,1040:1960],None,fx=1.6,fy=1.6,interpolation=3))
