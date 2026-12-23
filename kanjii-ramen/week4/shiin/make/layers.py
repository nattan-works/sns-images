# 枯れ葉を絵から切り出して別に動かす＋れんげ・ぐるの「パチパチ」用のまばたき版を作る
import cv2,numpy as np
b=cv2.imread('bg.jpg')
def quiet(o):
    g=cv2.cvtColor(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(cv2.addWeighted(o,.3,g,.7,0),.72,np.full_like(o,(70,45,35)),.28,0)
ox,oy=307,1082                              # leaf0の左上（4倍で見た座標/4）
c=np.array([(232,220),(262,255),(330,236),(420,256),(470,350),(520,345),(530,368),(480,395),(400,432),(320,415),(255,340),(236,250)],np.float32)/4+[ox,oy]
m=np.zeros(b.shape[:2],np.uint8);cv2.fillPoly(m,[np.round(c*16).astype(np.int32)],255,cv2.LINE_AA,4)
lx0,ly0,lx1,ly1=ox+54,oy+50,ox+138,oy+112
leaf=np.dstack([b,cv2.GaussianBlur(m,(0,0),.7)])[ly0:ly1,lx0:lx1]
cv2.imwrite('leaf.png',cv2.resize(leaf,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
w=np.zeros_like(m);cv2.ellipse(w,(ox+90,oy+83),(64,50),0,0,360,255,-1)
n=cv2.inpaint(b,w,5,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(n,(0,0),5);a=cv2.GaussianBlur(w,(0,0),3)[...,None]/255.
n=(n*(1-a)+bl*a).astype(np.uint8)
cv2.imwrite('b1.jpg',n,[1,94]);cv2.imwrite('b2.jpg',quiet(n),[1,93])
k=n.copy()
for x,y in [(513,1141),(580,1142),(753,1164),(818,1164)]:
    e=np.zeros_like(m);cv2.circle(e,(x,y),9,255,-1);k=cv2.inpaint(k,e,4,cv2.INPAINT_TELEA);cv2.line(k,(x-7,y+1),(x+7,y+1),(28,38,70),3,cv2.LINE_AA)
cv2.imwrite('b2k.jpg',quiet(k),[1,93])
cv2.imwrite('/home/claude/chk.png',cv2.resize(np.hstack([n[1050:1260,300:900],k[1050:1260,300:900]]),None,fx=1.6,fy=1.6))
