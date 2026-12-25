# コンビニのオチ：外の街並みの絵に、おにぎりを抱えたかんじいを重ねる（新しいクレジットなし 2026-12-26）
import cv2,numpy as np
W,H=1080,1910
R=lambda p:cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_AREA)
bg=R('1228_konbini_machi3.png');src=R('1228_konbini_ochi.png')
# まん中のかんじいを消す（あとで新しいかんじいで隠れる）
m=np.zeros((H,W),np.uint8)
cv2.fillPoly(m,[np.array([(280,1070),(338,1070),(385,1075),(480,980),(640,960),(745,1050),(775,1170),(752,1290),(735,1440),(680,1590),(390,1590),(385,1470),(345,1390),(318,1262),(308,1240),(280,1212)],np.int32)],255)
# 色のにじみを防ぐため、両どなりの2人も含めて「道だけ」の下地を作り、消す所だけに使う
wide=cv2.dilate(m,np.ones((25,25),np.uint8));cv2.rectangle(wide,(20,1080),(300,1590),255,-1);cv2.fillPoly(wide,[np.array([(735,1250),(850,1060),(1040,1050),(1060,1300),(930,1590),(735,1590)],np.int32)],255)
sm=cv2.resize(bg,(W//2,H//2));mm=cv2.resize(wide,(W//2,H//2),interpolation=cv2.INTER_NEAREST)
clean=cv2.resize(cv2.inpaint(sm,mm,5,cv2.INPAINT_TELEA),(W,H)).astype(np.float32)
rows=np.arange(H);hv=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV);ok=(hv[...,1]<60)&(hv[...,2]>95)&(hv[...,2]<205)&(m==0)
col=np.stack([np.median(bg[y][ok[y]],0) if ok[y].sum()>60 else np.full(3,np.nan) for y in rows])
for c_ in range(3):
    q=np.isfinite(col[:,c_]);col[:,c_]=np.interp(rows,rows[q],col[q,c_])
col=cv2.GaussianBlur(col.astype(np.float32),(1,0+81),14);flat=np.repeat(col[:,None],W,1)
w=np.clip((rows-1050)/40.,0,1)[:,None,None];clean=clean*(1-w)+flat*w
tex=bg[1640:1900].astype(np.float32);tex=tex-cv2.GaussianBlur(tex,(0,0),9);T=np.vstack([tex,tex[::-1]]*5)[:H]
clean=np.clip(clean+T*w,0,255)
a=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),2.5)[...,None]/255.
keep=((cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)[...,1]>150)&((np.arange(W)[None]>792)|((np.arange(W)[None]>742)&(rows[:,None]>1296)))).astype(np.uint8);keep=cv2.dilate(keep,np.ones((3,3),np.uint8))[...,None];a=a*(1-keep)
bg=(bg*(1-a)+clean*a).astype(np.uint8)
# かんじい＋おにぎりを切り抜く
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV);h,s,v=cv2.split(hsv)
bgc=np.median(src[:200].reshape(-1,3),0)
box=np.zeros((H,W),np.uint8);cv2.fillPoly(box,[np.array([(262,960),(330,705),(480,690),(770,690),(790,960),(745,1180),(712,1300),(640,1520),(250,1520),(235,1380),(262,1250)],np.int32)],1)
dark=((v<150)|(s>95)).astype(np.uint8)*box
dark=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(dark);k=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros((H,W),np.uint8);cv2.drawContours(f,[max(c,key=cv2.contourArea)],-1,255,-1)
f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));cv2.imwrite('/tmp/mask.png',f)
al=cv2.GaussianBlur(cv2.erode(f,np.ones((3,3),np.uint8)),(0,0),.9)
ys,xs=np.where(f>0);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(x0,x1,y0,y1)
z=.93;cx=535;by=1578
M=np.float32([[z,0,cx-z*(x0+x1)/2],[0,z,by-z*y1]])
S=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_AREA);A=cv2.warpAffine(al,M,(W,H))[...,None]/255.
sh=np.zeros((H,W),np.float32);cv2.ellipse(sh,(cx+10,by-6),(235,26),0,0,360,.38,-1);sh=cv2.GaussianBlur(sh,(0,0),7)[...,None]
o=bg*(1-sh)+np.array([110,90,80])*sh;o=o*(1-A)+S*A
cv2.imwrite('1228_konbini_ochi_machi.png',np.clip(o,0,255).astype(np.uint8));cv2.imwrite('/tmp/oc.png',cv2.resize(np.hstack([src[600:1700],o.astype(np.uint8)[600:1700]]),(1300,662)))
