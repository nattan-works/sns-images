import cv2,numpy as np
c={n:cv2.imread(f'c{n}.png') for n in range(1,7)}
def bl(d,s,m,k=6):
    a=cv2.GaussianBlur(m,(0,0),k)[:,:,None]/255.;return (d*(1-a)+s*a).astype(np.uint8)
def sh(i,dx,dy,wh): return cv2.warpAffine(i,np.float32([[1,0,dx],[0,1,dy]]),wh,borderMode=cv2.BORDER_REPLICATE)
def poly(i,p):
    m=np.zeros(i.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(p)],255);return m
def tone(i,m,s,sel=None,da=0,dl=0):
    L=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32)
    if sel is not None: m=cv2.bitwise_and(m,sel(i))
    o=L.copy();o[...,2]=128+(L[...,2]-128)*s;o[...,1]+=da;o[...,0]+=dl
    return bl(i,cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR),m,1.2)
skin=lambda i:(lambda h:(((h[...,0]>5)&(h[...,0]<38)&(h[...,1]>70)&(h[...,2]>120)).astype(np.uint8)*255))(cv2.cvtColor(i,cv2.COLOR_BGR2HSV))
yel=lambda i:(lambda h:(((h[...,0]>17)&(h[...,0]<36)&(h[...,1]>120)).astype(np.uint8)*255))(cv2.cvtColor(i,cv2.COLOR_BGR2HSV))
# 1 ひげ
c[1]=tone(c[1],poly(c[1],[[480,640],[720,640],[720,760],[480,760]]),.68,yel)
# 2 空の頭 → 1枚目の背景
i=c[2];h,w=i.shape[:2]
s=sh(c[1],-54,6,(w,h));m=np.zeros((h,w),np.uint8);m[:478]=255;m[405:,790:]=0;c[2]=bl(i,s,m,5)
# 3
i=c[3]
c[3]=tone(i,poly(i,[[395,300],[640,300],[640,520],[395,520]]),.66,skin,3,6)
c[3]=tone(c[3],poly(c[3],[[930,390],[1050,390],[1050,570],[930,570]]),.25,yel,0,25)
i=c[3];st=i[540:860,284:330].copy();i[540:860,240:284]=st[:,::-1][:,-44:]
p=i[540:860,240:340];q=cv2.cvtColor(p,cv2.COLOR_BGR2HSV);q[...,1]=np.where((q[...,0]<40)&(q[...,1]>60),25,q[...,1]);i[540:860,240:340]=cv2.cvtColor(q,cv2.COLOR_HSV2BGR)
c[3]=c[3][100:848,248:1082]
# 4
i=c[4];c[4]=tone(i,poly(i,[[385,300],[640,300],[640,520],[385,520]]),.66,skin,3,6)[0:886]
# 5 手 → 3枚目のこぶし
src=cv2.imread('c3.png')[120:300,225:375].copy();g=np.full(src.shape[:2],2,np.uint8)
g[:]=0;g[8:178,18:128]=3;bm=np.zeros((1,65));fm=np.zeros((1,65));cv2.grabCut(src,g,None,bm,fm,8,cv2.GC_INIT_WITH_MASK)
fk=((g==1)|(g==3)).astype(np.uint8)*255
n,l,sx,_=cv2.connectedComponentsWithStats(fk);fk=(l==1+np.argmax(sx[1:,4])).astype(np.uint8)*255;cv2.imwrite('fist.png',np.dstack([src,fk]))
i=c[5];h,w=i.shape[:2];bg=sh(c[6],30,0,(w,h))
np.save('fk.npy',fk)
m=poly(i,[[165,120],[260,120],[318,170],[318,210],[262,262],[165,285]]);m|=poly(i,[[725,120],[880,100],[880,262],[800,250],[740,215]])
i=bl(i,bg,m,4)
def put(i,cx,cy,ang,fl,sc):
    a=np.dstack([src,fk]);a=a[:,::-1] if fl else a
    M=cv2.getRotationMatrix2D((75,90),ang,sc);M[0,2]+=cx-75;M[1,2]+=cy-90
    o=cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_AREA);k=cv2.GaussianBlur(cv2.erode(o[...,3],np.ones((3,3))),(0,0),.8)[:,:,None]/255.
    return (i*(1-k)+o[...,:3]*k).astype(np.uint8)
i=put(i,248,205,34,False,.95);i=put(i,792,196,-34,True,.95);c[5]=i
# 6 後ろの黄色
i=c[6]
for P in ([[140,640],[200,640],[200,800],[140,800]],[[830,640],[900,640],[880,760],[840,760]]):
    c[6]=tone(c[6],poly(i,P),.1,yel)
c[6]=c[6][:1180]
for n in c: cv2.imwrite(f'p{n}.png',c[n])
T=[]
for n in range(1,7):
    a=c[n];k=min(640/a.shape[1],760/a.shape[0]);b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);z=np.full((760,640,3),255,np.uint8);z[:b.shape[0],:b.shape[1]]=b;T.append(z)
cv2.imwrite('fx.jpg',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
