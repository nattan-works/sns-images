# 会社の絵：窓の外を夜に、150px下げて上を字のために空ける
import cv2,numpy as np
im=cv2.imread('1-kaisha-moto.png');k=1600/788
m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array([(592,212),(788,118),(788,664),(606,655)])*k).astype(int)],1)
f=im.astype(np.float32);l=f.mean(2);a=cv2.GaussianBlur((m*(l>60)).astype(np.float32),(0,0),2)[...,None]
r=np.zeros_like(m);cv2.fillPoly(r,[(np.array([(590,560),(640,560),(640,668),(590,668)])*k).astype(int)],1);r=(r*((f[...,2]-f[...,0])>5)).astype(np.uint8);a=np.maximum(a,cv2.GaussianBlur(cv2.dilate(r,np.ones((7,7))).astype(np.float32),(0,0),2)[...,None])
y=np.linspace(0,1,im.shape[0])[:,None,None];n=np.array([62,34,20])*(1+1.1*y)+l[...,None]*.05
f=f*(1-a)+n*a
im=cv2.resize(np.clip(f,0,255).astype(np.uint8),(1080,1922),interpolation=cv2.INTER_AREA);s=150
t=cv2.GaussianBlur(cv2.flip(im[:s],0),(0,0),16);cv2.imwrite('1-kaisha.png',np.vstack([t,im])[:1920])
