import cv2,numpy as np
# AIの絵から3人だけを取り、本物の写真（元の画面）にのせる
A_=cv2.imread('o2.png');R=cv2.imread('z_o2.png');h,w=R.shape[:2]
s=cv2.SIFT_create(6000);k1,d1=s.detectAndCompute(cv2.cvtColor(cv2.resize(A_,(w,h),interpolation=cv2.INTER_AREA),6),None);k2,d2=s.detectAndCompute(cv2.cvtColor(R,6),None)
q=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.7*b.distance]
P=np.float32([k1[a.queryIdx].pt for a in q]);Q=np.float32([k2[a.trainIdx].pt for a in q])
M,inl=cv2.estimateAffinePartial2D(P,Q,ransacReprojThreshold=4);print(len(q),inl.sum(),M.round(3).tolist())
S=np.array([[w/A_.shape[1],0,0],[0,h/A_.shape[0],0],[0,0,1]]);N=(np.vstack([M,[0,0,1]])@S)[:2]
W=cv2.warpAffine(A_,N,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
T=np.zeros((h,w),np.uint8);R0=cv2.inpaint(R,T,7,cv2.INPAINT_TELEA)
f=cv2.GaussianBlur(W,(0,0),2).astype(float);g=cv2.GaussianBlur(R0,(0,0),2).astype(float)
lf=cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(float);lg=cv2.cvtColor(np.clip(g,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(float)
d=np.abs(lf-lg);chroma=np.hypot(lf[...,1]-lg[...,1],lf[...,2]-lg[...,2])
np.save('d.npy',chroma);cv2.imwrite('W.png',W)
gc=np.full((h,w),cv2.GC_BGD,np.uint8);y0=int(h*.55);gc[y0:]=cv2.GC_PR_BGD
gc[y0:][chroma[y0:]>9]=cv2.GC_PR_FGD
c=cv2.erode((chroma>20).astype(np.uint8),np.ones((9,9)));gc[(c>0)&(np.indices((h,w))[0]>y0)]=cv2.GC_FGD
PQ=lambda p,v:cv2.fillPoly(gc,[(np.array(p)*1080/1536).astype(np.int32)],v)
PF=lambda p,v:cv2.fillPoly(gc,[np.array(p,np.int32)],v)
PF([(640,1290),(640,1335),(690,1358),(745,1405),(760,1425),(940,1425),(940,1290)],0)
PF([(788,1712),(800,1702),(858,1698),(918,1702),(928,1712),(920,1750),(900,1780),(830,1785),(800,1755)],1)
b=np.zeros((1,65));e=np.zeros((1,65));cv2.grabCut(W,gc,None,b,e,6,cv2.GC_INIT_WITH_MASK)
m=((gc==1)|(gc==3)).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,n) if st[i,4]>6000]).astype(np.uint8)
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m2=np.zeros_like(m);cv2.drawContours(m2,cs,-1,1,-1);cv2.imwrite('m.png',m2*255)

m2=cv2.morphologyEx(m2*255,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));al=cv2.GaussianBlur(cv2.erode(m2,np.ones((3,3),np.uint8)),(0,0),1.1)
cv2.imwrite('kao_o.png',np.dstack([W,al]))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    pg=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});pg.set_content('''<body style="margin:0;background:transparent"><div style="position:absolute;left:62px;top:1128px;font-family:VT323,'Share Tech Mono','Space Mono','DejaVu Sans Mono',monospace;font-size:47px;font-weight:700;line-height:1;color:#FFA63D;text-shadow:0 0 10px rgba(255,90,0,.9),0 0 3px #a33c00,0 2px 4px rgba(0,0,0,.6)">DEC 2026</div>''');pg.screenshot(path='dec.png',omit_background=True)
t=cv2.GaussianBlur(cv2.dilate(T,np.ones((9,9))),(0,0),4)[...,None]/255.;o=R*(1-t)+cv2.GaussianBlur(R0,(0,0),1)*t
al=al[...,None]/255.;o=o*(1-al)+W*al;D=cv2.imread('dec.png',-1);x=D[...,3:]/255.;o=o*(1-x)+D[...,:3]*x
cv2.imwrite('fuji5.png',np.clip(o,0,255).astype(np.uint8))
