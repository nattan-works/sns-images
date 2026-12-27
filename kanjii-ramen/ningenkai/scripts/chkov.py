import cv2,numpy as np
def g(f,t):
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_MSEC,t*1000);return c.read()[1]
def cmp(f,t,o):
    fr=g(f,t).astype(np.float32);v=cv2.imread(f'ov/{o}.png',-1);m=v[:,:,3]>250;best=[]
    for dy in (range(-260,60,1) if f[0]=='f' else range(-3,4)):
        ys,xs=np.where(m);q=ys+dy;k=(q>=0)&(q<1920);best.append((round(float(np.abs(fr[q[k],xs[k]]-v[ys[k],xs[k],:3]).mean()),1),dy))
    print(f,t,o,sorted(best)[:2])
for t,o in [(1,'A'),(5,'B'),(9,'Q2'),(11,'E'),(15,'G'),(15,'S'),(19,'F')]:cmp('hachi_src.mp4',t,o)
v=cv2.imread('ov/L.png',-1);w=v.copy();w[:600]=0;cv2.imwrite('ov/D.png',w);cmp('hachi_src.mp4',11,'D');cmp('fuji_src.mp4',10,'D');cmp('fuji_src.mp4',1,'D')
G=cv2.resize(cv2.imread('grid_c.png'),(1300,1000),interpolation=cv2.INTER_AREA)
sf=cv2.SIFT_create(4000)
for n,t,(x,y),(gx,gy) in [('Q',8,(30,1395),(0,0)),('E',11,(0,1420),(650,0)),('G',14,(0,880),(0,500)),('F',18,(430,1050),(650,500))]:
    fr=g('hachi_src.mp4',t);a=G[gy:gy+500,gx:gx+650];b=fr[y:y+500,x:x+650]
    k1,d1=sf.detectAndCompute(a,None);k2,d2=sf.detectAndCompute(b,None);m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.75*q.distance]
    M,i=cv2.estimateAffinePartial2D(np.float32([k1[p.queryIdx].pt for p in m]),np.float32([k2[p.trainIdx].pt for p in m]),ransacReprojThreshold=2);print(n,M.round(3).tolist(),int(i.sum()),len(m))
    a=cv2.warpAffine(a,M,(650,500),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ok=cv2.GaussianBlur((np.abs(a.astype(int)-b).max(2)<30).astype(np.float32),(0,0),6)>.8
    a=np.clip(a+((b.astype(np.float32)-a)[ok].mean(0)),0,255).astype(np.uint8);F=fr.copy();F[y:y+500,x:x+650]=a;cv2.imwrite(f'clean_{n}.png',F)
