# ズボンの落書きのような線を消す（元の絵に1回だけ）
import cv2,numpy as np
a=cv2.imread('e/0102_musubu.png').astype(float)
q=lambda P:np.array([(800+x/8,2400+y/8) for x,y in P],np.int32)
m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[q([(270,505),(500,468),(860,398),(1130,345),(1130,420),(860,640),(470,740),(270,690)])],255)
f=np.tile(np.array([[[30,44,66]]],float),a.shape[:2]+(1,))+np.random.default_rng(1).normal(0,3,a.shape)
w=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.6)[...,None]/255.
cv2.imwrite('e/0102_musubu.png',(a*(1-w)+f*w).clip(0,255).astype('uint8'))
