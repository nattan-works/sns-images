# 6ページ目の拍手：後ろの列の人は手を合わせず待つ（おじぎの絵の列を使う）＋セーターの汗を消す。クレジットなし
import cv2,numpy as np
h=cv2.imread('e/0101_hakushu_moto.png');r=cv2.imread('e/0101_rei.png');H,W=h.shape[:2];Y=1180
Pf=[ # 前の5人のおおよその形（外側ぎりぎり）
 [(0,1545),(40,1520),(130,1520),(200,1560),(235,1640),(225,1740),(250,1790),(300,1900),(0,1900)],
 [(335,1665),(365,1650),(410,1655),(430,1690),(405,1725),(470,1760),(505,1840),(510,1900),(215,1900),(215,1800),(270,1735),(345,1712),(392,1695)],
 [(690,1370),(710,1320),(765,1315),(815,1345),(825,1385),(880,1440),(900,1530),(910,1580),(885,1670),(960,1700),(1030,1800),(1030,1900),(480,1900),(490,1790),(560,1710),(625,1680),(585,1590),(590,1510),(610,1430)],
 [(1025,1800),(1050,1740),(1130,1690),(1150,1660),(1210,1645),(1300,1670),(1335,1740),(1320,1840),(1330,1900),(1030,1900)],
 [(1310,1470),(1350,1415),(1420,1395),(1520,1425),(1520,1900),(1300,1900),(1310,1720),(1262,1660),(1275,1610),(1330,1580)]]
g=np.full((H,W),cv2.GC_BGD,np.uint8);out=np.zeros((H,W),np.uint8)
for p in Pf:
    a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.array(p)],255)
    big=cv2.dilate(a,np.ones((25,25)));sm=cv2.erode(a,np.ones((61,61)))
    m=np.full((H,W),cv2.GC_BGD,np.uint8);m[big>0]=cv2.GC_PR_FGD;m[sm>0]=cv2.GC_FGD
    ring=(big>0)&(cv2.erode(a,np.ones((9,9)))==0);m[ring]=cv2.GC_PR_BGD
    s=slice(1290,1900);mm=m[s].copy();cv2.grabCut(h[s],mm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=((mm==1)|(mm==3)).astype(np.uint8)*255;f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9)));n,l,st,_=cv2.connectedComponentsWithStats(f);k=1+np.argmax(st[1:,4]);f=((l==k)*255).astype(np.uint8)
    inv=255-f;n,l,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if st[i,4]<2500:f[l==i]=255
    out[s]|=f
cv2.imwrite('/home/claude/work/mask.png',out[Y:1900])
m=cv2.GaussianBlur(out,(5,5),0).astype(float)/255
yy=np.arange(H)[:,None];t=np.clip((yy-1790)/70,0,1)*np.ones((1,W));m=np.maximum(m,t);m[:0]=0
o=h*m[...,None]+r*(1-m[...,None]);o=o.astype(np.uint8)
sw=np.zeros((H,W),np.uint8)
for x,y in((198,540),(922,532)):cv2.ellipse(sw,(620+x//4,1880+y//4),(8,18),0,0,360,255,-1)
o=cv2.inpaint(o,sw,4,cv2.INPAINT_TELEA);cv2.imwrite('e/0101_hakushu.png',o)
