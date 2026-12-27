import cv2,numpy as np
# カメラを「肩から横」→「首から下げて、財布のうしろ」に直す
I=cv2.imread('m1.png').astype(np.float32);O=I.copy();h,w=I.shape[:2]
def M(P,b=1.):
    m=np.zeros((h,w),np.float32);cv2.fillPoly(m,[np.round(np.array(P,float)*16).astype(np.int32)],1,cv2.LINE_AA,4);return cv2.GaussianBlur(m,(0,0),b)[...,None]
# 1) 横のカメラとひもを消して、セーター・すそ・ズボンに
body=[(573,2436),(600,2452),(650,2466),(700,2468),(722,2468),(700,2520),(692,2640),(640,2625),(571,2606),(571,2500)]
rg=np.random.default_rng(3);nz=cv2.GaussianBlur(rg.normal(0,1,(h,w)).astype(np.float32),(0,0),2.2)*9
F=I.copy()
for x in range(560,730):
    sl=(728-x)*.24
    for y in range(2425,2650):
        yy=min(h-1,max(2482,y+sl));y0=int(yy);F[y,x]=np.median(I[y0,730:752],0)
F[2425:2650,560:730]+=nz[2425:2650,560:730,None]
sh=np.clip((x_:=np.arange(560,730))-572,0,60)/60.;F[2425:2650,560:730]*=(.93+.07*sh)[None,:,None]
# そでの下の影
yy,xx=np.mgrid[0:h,0:w];arm=np.interp(xx[0],[573,600,650,700,722],[2436,2452,2466,2468,2468]);s=np.clip(1-(yy-arm)/38.,0,1)*.22;s[(yy<arm)]=0;F*=(1-s)[...,None]
m=M(body,.8);O=O*(1-m)+F*m
# ズボン
tr=[(571,2600),(640,2620),(695,2634),(695,2660),(571,2660)];T=I.copy()
T[2595:2665,565:700]=I[2668:2738,565:700][:min(70,h-2668)] if h>=2738 else np.vstack([I[2665:2700,565:700][::-1],I[2665:2700,565:700]])
tm=M(tr,.8)*(1-m);O=O*(1-tm)+T*tm
ln=np.clip(O,0,255).astype(np.uint8).copy()
hem=M([(573,2554),(640,2572),(708,2590),(700,2640),(640,2625),(571,2606)],1);ln=np.clip(ln*(1+.05*hem),0,255).astype(np.uint8)
cv2.polylines(ln,[np.array([(574,2554),(640,2572),(712,2592)])],False,(110,140,175),3,cv2.LINE_AA)
for x in range(586,705,15):
    y=2558+(x-574)*.27;cv2.line(ln,(x,int(y+9)),(x-1,int(y+40)),(150,176,200),2,cv2.LINE_AA)
# 2) 右のひも
q=np.linspace(0,1,40)[:,None];c0,c1,c2=np.array([1062,2070.]),np.array([1102,2215.]),np.array([1058,2362.])
cl=(1-q)**2*c0+2*q*(1-q)*c1+q*q*c2;tg=np.gradient(cl,axis=0);nn=np.c_[tg[:,1],-tg[:,0]]/np.linalg.norm(tg,axis=1)[:,None]
L,Rr=cl-nn*14,cl+nn*14;s2=ln.copy();K=lambda z:[np.round(z*16).astype(np.int32)]
cv2.fillPoly(s2,K(np.vstack([L,Rr[::-1]])),(30,49,82),cv2.LINE_AA,4);cv2.polylines(s2,K(cl+nn*6),False,(26,40,66),11,cv2.LINE_AA,4)
cv2.polylines(s2,K(cl-nn*6),False,(42,68,106),4,cv2.LINE_AA,4);cv2.polylines(s2,K(L),False,(20,28,50),4,cv2.LINE_AA,4);cv2.polylines(s2,K(Rr),False,(20,28,50),4,cv2.LINE_AA,4)
sm=np.zeros((h,w),np.uint8);sm[2050:2360,1030:1110]=1
keep=M([(1040,2360),(1050,2347),(1064,2338),(1085,2326),(1110,2320),(1110,2400),(1040,2400)],.8) # うで（手前）
ch=M([(1000,2040),(1100,2030),(1096,2052),(1080,2066),(1056,2080),(1030,2092),(1000,2098)],.8) # あご（手前）
a=(sm[...,None]*(1-np.maximum(keep,ch)));O=O*(1-a)+s2*a
# 3) カメラを財布の下へ（財布と手が手前）
cam=M([(530,2503),(548,2489),(600,2486),(628,2484),(634,2508),(655,2516),(682,2540),(672,2612),(645,2630),(615,2626),(563,2604),(530,2586)],.8)
R=cv2.getRotationMatrix2D((602,2556),12,1.0);R[0,2]+=876-602;R[1,2]+=2640-2556
C=cv2.warpAffine(I,R,(w,h),flags=cv2.INTER_CUBIC);cm=cv2.warpAffine(cam[...,0],R,(w,h))[...,None]
front=M([(757,2474),(900,2480),(1000,2420),(1020,2560),(985,2562),(948,2552),(930,2564),(910,2568),(893,2566),(792,2586),(783,2580)],.8)
sh=cv2.GaussianBlur(np.roll(cm[...,0],(8,5),(0,1)),(0,0),7)[...,None]*.35*(1-front);O=O*(1-sh)
cm=cm*(1-front);O=O*(1-cm)+C*cm
cv2.imwrite('m2.png',np.clip(O,0,255).astype(np.uint8))
