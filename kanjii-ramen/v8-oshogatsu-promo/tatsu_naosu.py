# 立つ絵：前の5人だけ切り抜いて、おじぎの絵の背景（後ろの列）に置く＋セーターの汗を消す。クレジットなし
import cv2,numpy as np
h=cv2.imread('e/0101_tatsu_moto.png');r=cv2.imread('e/0101_rei.png');H,W=h.shape[:2];BOT=2430
P=[[(0,310),(40,285),(90,285),(130,320),(145,380),(132,430),(165,460),(170,600),(165,780),(168,880),(0,880)],
 [(232,365),(262,362),(280,390),(268,415),(310,440),(332,490),(336,560),(300,580),(325,600),(338,780),(322,860),(330,880),(168,880),(178,800),(165,760),(180,600),(205,580),(146,555),(150,490),(170,430),(220,408),(258,402)],
 [(450,165),(490,146),(530,165),(535,185),(575,220),(587,280),(600,310),(588,370),(560,395),(620,415),(655,480),(660,600),(650,730),(645,790),(615,840),(615,880),(368,880),(375,835),(340,770),(325,660),(325,540),(345,450),(420,400),(418,375),(388,340),(385,300),(400,240),(450,190)],
 [(690,375),(740,358),(800,375),(825,430),(812,480),(830,520),(805,555),(780,560),(822,640),(828,790),(812,870),(810,880),(668,880),(650,800),(652,640),(675,585),(700,560),(665,530),(655,480),(668,410)],
 [(870,230),(920,195),(980,215),(1000,260),(1000,880),(848,880),(850,830),(828,780),(820,600),(830,520),(815,440),(835,385),(888,355),(868,290)]]
P=[[(x*1.52,y*1.52+1100) for x,y in p] for p in P];out=np.zeros((H,W),np.uint8);s=slice(1290,BOT)
for p in P:
    a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.int32(p)],255);big=cv2.dilate(a,np.ones((27,27)));sm=cv2.erode(a,np.ones((55,55)))
    m=np.full((H,W),cv2.GC_BGD,np.uint8);m[big>0]=cv2.GC_PR_BGD;m[cv2.erode(a,np.ones((9,9)))>0]=cv2.GC_PR_FGD;m[sm>0]=cv2.GC_FGD;mm=m[s].copy()
    cv2.grabCut(h[s],mm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);f=((mm==1)|(mm==3)).astype(np.uint8)*255;f=cv2.morphologyEx(cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((11,11)))
    n,l,st,_=cv2.connectedComponentsWithStats(f);f=((l==1+np.argmax(st[1:,4]))*255).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(255-f)
    for i in range(1,n):
        if st[i,4]<2500:f[l==i]=255
    out[s]|=f
cv2.fillPoly(out,[np.int32([(x*1.52,y*1.52+1100) for x,y in[(790,520),(828,500),(834,515),(815,530),(822,552),(800,540)]])],255);cv2.imwrite('e/0101_tatsu_mask.png',out)
sw=np.zeros((H,W),np.uint8)
for x,y in((669,1960),(846,1958)):cv2.ellipse(sw,(x,y),(7,18),0,0,360,255,-1)
h=cv2.inpaint(h,sw,4,cv2.INPAINT_TELEA)
yy=np.arange(H)[:,None];t=np.clip((yy-1790)/70,0,1)*np.ones((1,W));m=np.maximum(cv2.GaussianBlur(out,(5,5),0).astype(float)/255,t)[...,None]
o=(h*m+r*(1-m)).astype(np.uint8);cv2.imwrite('e/0101_tatsu.png',o)
v=h.copy();v[out==0]=(0,255,0);c=lambda q:cv2.resize(q[1200:2500],(1000,855));cv2.imwrite('/home/claude/work/q.png',np.hstack([c(o),c(v)]))
