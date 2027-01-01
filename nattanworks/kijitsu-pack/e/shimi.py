# 服のうすいしみを、となりの布の色で消す（haha35 と tame。ほかの2枚は袖の線のかげで目立たないので、さわらない）
import cv2,numpy as np
for f in ('haha35.png','haha35-tame.png'):
    im=cv2.imread(f);x0,x1,y0,y1=552,622,1660,1742;p=im[y0:y1,x0:x1].astype(np.float32);q=im[y0-10:y1-10,x0+80:x1+80].astype(np.float32)
    q=cv2.GaussianBlur(q,(0,0),6)
    m=(p.mean(2)>95).astype(np.uint8);m=cv2.erode(m,np.ones((3,3)));e=np.zeros_like(m);cv2.line(e,(54,16),(24,70),1,34)
    a=cv2.GaussianBlur((m*e).astype(np.float32),(0,0),1.5)[...,None]*m[...,None];im[y0:y1,x0:x1]=(p*(1-a)+q*a).astype(np.uint8);cv2.imwrite(f,im)
