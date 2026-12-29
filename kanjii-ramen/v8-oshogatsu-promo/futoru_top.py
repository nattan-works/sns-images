# 1・2ページ目のかんじいを太らせる（クレジットなし）：かんじいだけ切り抜いて、ほほ・おなか・ズボンを横に広げ、ぐるとれんげの後ろに置く
import cv2,numpy as np
r=cv2.imread('e/0101_hatsumode_1_moto.png');H,W=r.shape[:2];k=W/1456;BOT=int(2338*k)
G={'kan':[(630,1325),(690,1290),(742,1316),(805,1340),(845,1385),(862,1450),(866,1500),(878,1535),(862,1595),(835,1640),(900,1660),(960,1750),(982,1850),(970,1940),(905,1990),(930,2060),(925,2150),(905,2200),(900,2338),(550,2338),(548,2200),(525,2130),(530,2040),(560,1985),(480,1940),(472,1850),(500,1740),(560,1660),(640,1635),(600,1610),(560,1600),(540,1540),(550,1450),(590,1370)],
 'guru':[(345,1585),(400,1572),(425,1620),(410,1650),(470,1700),(500,1790),(495,1860),(450,1895),(490,1960),(508,2060),(470,2150),(480,2200),(512,2338),(228,2338),(265,2180),(230,2100),(235,2000),(270,1920),(300,1895),(215,1860),(205,1800),(235,1700),(300,1645),(385,1635)],
 'renge':[(1090,1600),(1150,1575),(1230,1600),(1255,1660),(1235,1720),(1250,1800),(1220,1860),(1180,1870),(1215,1960),(1240,2050),(1215,2120),(1200,2250),(1195,2338),(970,2338),(965,2250),(960,2130),(925,2070),(940,1970),(1000,1880),(975,1800),(965,1710),(1000,1650)]}
def cut(p):
    a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.int32(np.array(p)*k)],255);s=slice(1250,BOT);big=cv2.dilate(a,np.ones((31,31)));sm=cv2.erode(a,np.ones((61,61)))
    m=np.full((H,W),cv2.GC_BGD,np.uint8);m[big>0]=cv2.GC_PR_BGD;m[cv2.erode(a,np.ones((9,9)))>0]=cv2.GC_PR_FGD;m[sm>0]=cv2.GC_FGD;mm=m[s].copy()
    cv2.grabCut(r[s],mm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);f=((mm==1)|(mm==3)).astype(np.uint8)*255;f=cv2.morphologyEx(cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((11,11)))
    n,l,st,_=cv2.connectedComponentsWithStats(f);f=((l==1+np.argmax(st[1:,4]))*255).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(255-f)
    for i in range(1,n):
        if st[i,4]<2500:f[l==i]=255
    o=np.zeros((H,W),np.uint8);o[s]=f;return o
K=cut(G['kan']);cv2.fillPoly(K,[np.int32(np.array([(795,1362),(812,1378),(828,1400),(838,1428),(846,1458),(849,1484),(800,1470)])*k)],255);cv2.fillPoly(K,[np.int32(np.array([(798,1325),(830,1325),(845,1380),(812,1372),(796,1356)])*k)],0);g=cut(G['guru']);l=cut(G['renge'])
# 横の広げ方：高さごとの倍率（まんなかの器・手・目鼻はそのまま、外がわほど広げる）
Y=np.array([1290,1440,1560,1595,1640,1700,1860,1960,2060,2150,2210,2338])*k;Z=np.array([1,1,1,1,1,1.05,1.06,1.17,1.36,1.38,1.30,1.26])
CX=np.array([698,698,700,708,725,725,725,725,725,725,725,725])*k;I=np.array([20,60,75,75,140,150,240,120,105,105,60,30])*k      # I＝そのままにするまんなかの半分はば
R=np.array([60,150,165,160,165,215,255,200,200,200,185,178])*k
yy=np.arange(H,dtype=np.float32);z=np.interp(yy,Y,Z);cx=np.interp(yy,Y,CX);i=np.interp(yy,Y,I);h=np.interp(yy,Y,R)
xx=np.tile(np.arange(W,dtype=np.float32),(H,1));d=xx-cx[:,None];a=np.abs(d);I2=i[:,None];R2=h[:,None];N=R2*z[:,None]      # 新しい半分はば N → もとの R
src=np.where(a<=I2,a,I2+(a-I2)*(R2-I2)/np.maximum(N-I2,1));mx=(cx[:,None]+np.sign(d)*src).astype(np.float32);my=np.tile(yy[:,None],(1,W)).astype(np.float32)
fk=cv2.remap(r,mx,my,cv2.INTER_CUBIC);mk=cv2.GaussianBlur(cv2.remap(K,mx,my,cv2.INTER_LINEAR),(3,3),0).astype(np.float32)[...,None]/255
o=r*(1-mk)+fk*mk
# 顔：ゆがめずに、頭ぜんたいを同じ割合で横に広げて上に重ねる（12/29 本人「かおがくずれてる」）
hp=np.zeros((H,W),np.uint8);cv2.fillPoly(hp,[np.int32(np.array([(500,1270),(890,1270),(890,1560),(868,1612),(838,1628),(822,1652),(792,1678),(745,1692),(700,1688),(655,1668),(632,1645),(606,1632),(500,1632)])*k)],255)
hm=cv2.bitwise_and(cv2.dilate(K,np.ones((3,3))),hp);SX,SY,AX,AY=1.10,1.03,715*k,1690*k;A=np.float32([[SX,0,AX-AX*SX],[0,SY,AY-AY*SY]])
hf=cv2.warpAffine(r,A,(W,H),flags=cv2.INTER_CUBIC);hm=cv2.GaussianBlur(cv2.warpAffine(hm,A,(W,H)),(3,3),0).astype(np.float32)[...,None]/255;o=o*(1-hm)+hf*hm
for m in(g,l): m=cv2.GaussianBlur(m,(3,3),0).astype(np.float32)[...,None]/255;o=o*(1-m)+r*m
o=o.astype(np.uint8);o[BOT-3:]=r[BOT-3:];cv2.imwrite('e/0101_hatsumode_1.png',o)
c=lambda q:cv2.resize(q[1300:2560],(760,630));cv2.imwrite('/home/claude/work/f.png',np.hstack([cv2.resize(x[int(1290*k):int(2360*k),int(400*k):int(1060*k)],(800,1297)) for x in(r,o)]));cv2.imwrite('/home/claude/work/q.png',np.hstack([c(r),c(o)]))
v=r.copy();v[(K|g|l)==0]=(0,255,0);cv2.imwrite('/home/claude/work/q2.png',c(v))
