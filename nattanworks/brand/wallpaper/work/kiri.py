# 描き直したえびしを透明の切り抜きにする
import cv2,numpy as np
g=cv2.imread('/home/claude/sns-images/nattanworks/brand/wallpaper/work/ebishi_kakinaoshi.png'); g=g[int(560*2048/1200):int(1000*2048/1200),int(410*2048/1200):int(850*2048/1200)]
f=2048/1200; q=lambda *p:[np.array([((x-410)*f,(y-560)*f) for x,y in p],np.int32)]
m=np.full(g.shape[:2],cv2.GC_BGD,np.uint8)
outer=q((450,590),(472,574),(505,574),(560,604),(640,604),(700,572),(730,574),(748,640),(752,745),(748,790),(728,815),(724,832),(735,860),(748,820),(775,804),(812,806),(832,830),(826,862),(790,890),(772,935),(735,955),(715,960),(690,978),(500,978),(470,945),(468,900),(492,850),(495,822),(450,800),(434,760),(446,735),(446,640))
cv2.fillPoly(m,outer,cv2.GC_PR_FGD)
inner=[q((466,600),(500,590),(560,625),(640,625),(705,590),(728,600),(735,650),(735,750),(730,785),(690,810),(500,808),(460,785),(452,755),(460,700)),q((515,830),(680,830),(705,890),(705,935),(670,960),(520,960),(488,935),(490,890)),q((725,925),(750,930),(768,890),(810,850),(815,830),(790,820),(765,835),(750,880),(725,890))]
for p in inner: cv2.fillPoly(m,p,cv2.GC_FGD)
cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
a=cv2.GaussianBlur(a,(0,0),2.5); a=np.clip(a.astype(np.float32)*1.6-90,0,255).astype(np.uint8)
for p1,p2 in [((32,335),(60,338)),((45,390),(68,378)),((565,333),(602,336)),((555,372),(582,390))]: cv2.line(a,p1,p2,255,8,cv2.LINE_AA)  # ひげ
out=np.dstack([g,a]); cv2.imwrite('ebishi_kiri.png',out)
bg=np.full(g.shape,(200,60,60),np.uint8); al=a[...,None]/255.; cv2.imwrite('/tmp/c.png',np.hstack([(g*al+bg*(1-al)).astype(np.uint8),g]))
print(g.shape)
