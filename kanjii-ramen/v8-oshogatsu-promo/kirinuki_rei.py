# おじぎの絵から、前の5人だけを切り抜く（後ろの人を動かさないため）。→ e/0101_rei_mask.png
import cv2,numpy as np
r=cv2.imread('e/0101_rei.png');H,W=r.shape[:2];B=2436
P=[[(0,1800),(60,1785),(150,1785),(225,1835),(262,1930),(268,2100),(255,2300),(245,B),(0,B)],
 [(300,1905),(380,1875),(450,1885),(500,1945),(512,2060),(505,2150),(500,2260),(520,B),(255,B),(280,2260),(262,2160),(250,2050),(262,1960)],
 [(505,1900),(560,1790),(650,1720),(745,1698),(840,1712),(930,1780),(975,1890),(975,2040),(945,2140),(905,2240),(885,B),(600,B),(575,2230),(540,2130),(510,2010)],
 [(995,1930),(1010,1880),(1080,1862),(1170,1868),(1215,1920),(1260,2010),(1250,2050),(1225,2060),(1240,2160),(1190,2300),(1195,B),(1010,B),(1010,2300),(970,2170),(975,2090),(1015,2020)],
 [(1215,1800),(1250,1700),(1340,1655),(1450,1668),(1520,1720),(1520,B),(1280,B),(1290,2300),(1270,2150),(1225,2000)]]
out=np.zeros((H,W),np.uint8);s=slice(1600,B)
for p in P:
    a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.array(p)],255);big=cv2.dilate(a,np.ones((27,27)));sm=cv2.erode(a,np.ones((55,55)))
    m=np.full((H,W),cv2.GC_BGD,np.uint8);m[big>0]=cv2.GC_PR_BGD;m[cv2.erode(a,np.ones((9,9)))>0]=cv2.GC_PR_FGD;m[sm>0]=cv2.GC_FGD
    mm=m[s].copy();cv2.grabCut(r[s],mm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);f=((mm==1)|(mm==3)).astype(np.uint8)*255
    f=cv2.morphologyEx(cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((11,11)));n,l,st,_=cv2.connectedComponentsWithStats(f);f=((l==1+np.argmax(st[1:,4]))*255).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(255-f)
    for i in range(1,n):
        if st[i,4]<1500:f[l==i]=255
    out[s]|=f
cv2.imwrite('e/0101_rei_mask.png',out)
v=r.copy();v[out==0]=(0,255,0);cv2.imwrite('/home/claude/work/q.png',cv2.resize(v[1600:2500],None,fx=.8,fy=.8))
