# 看板の3色が実在のコンビニに似たので、白＋うすい青緑の1本線に直す。全体も少し明るくする（2026-12-26）
import cv2,numpy as np
im=cv2.imread('1228_konbini_machi2.png');H,W=im.shape[:2];k=W/900
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h,s,v=[c.astype(np.float32) for c in cv2.split(hsv)]
R=np.zeros((H,W),np.uint8);cv2.fillPoly(R,[(np.array([(40,644),(392,706),(392,762),(40,730)])*k).astype(np.int32)],1)
D=np.zeros((H,W),np.uint8);D[int(795*k):int(850*k),int(205*k):int(352*k)]=1
g=((h>45)&(h<88)&(s>45)).astype(np.uint8);b=((h>=88)&(h<125)&(s>70)).astype(np.uint8)
f=im.astype(np.float32)
def soft(m): return cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),1.0)[...,None]
teal=np.array([176,164,120],np.float32);white=np.array([248,246,243],np.float32)
sh=(v/np.maximum(np.median(v[(R*g)>0]),1))[...,None].clip(.8,1.1)
a=soft(R*g);f=f*(1-a)+teal*sh*a
a=soft(R*b);f=f*(1-a)+white*a
a=soft(D*g);f=f*(1-a)+teal*a
# さっぱり：全体をふんわり明るく
f=255*np.power(np.clip(f,0,255)/255,.80)  # 暗い所ほど明るくなる（ムラが出ない）
cv2.imwrite('1228_konbini_machi3.png',np.clip(f,0,255).astype(np.uint8))
