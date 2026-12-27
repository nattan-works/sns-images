import cv2,numpy as np
# 4枚目：ぐるちゃんの目を、緑→青みのある灰色に
O=cv2.imread('a1.png');x0,y0,x1,y1=1240,2160,1410,2275
H=cv2.cvtColor(O[y0:y1,x0:x1],cv2.COLOR_BGR2HSV);m=((H[...,0]>32)&(H[...,0]<90)&(H[...,1]>45)).astype(np.float32);print(m.sum())
G=H.copy();G[...,0]=101;G[...,1]=(H[...,1]*.55).astype(np.uint8);G=cv2.cvtColor(G,cv2.COLOR_HSV2BGR);m=cv2.GaussianBlur(m,(0,0),.8)[...,None]
O[y0:y1,x0:x1]=(O[y0:y1,x0:x1]*(1-m)+G*m).astype(np.uint8);cv2.imwrite('a2.png',O)
