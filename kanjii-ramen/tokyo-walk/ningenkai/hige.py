import cv2,numpy as np
# あごひげを消した絵(new2)に、1枚目(new)の口ひげと、耳のうしろの髪を戻す
a=cv2.imread('new.png').astype(np.float32);b=cv2.imread('new2.png').astype(np.float32)
c=lambda P:np.array([[x/2.5+840,y/2.5+1720] for x,y in P])
def pas(P,bl,dx=0,dy=0):
    global b
    m=np.zeros(b.shape[:2],np.float32);cv2.fillPoly(m,[np.round((c(P)+[dx,dy])*16).astype(np.int32)],1,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),bl)[...,None]
    b=b*(1-m)+np.roll(a,(dy,dx),(0,1))*m
pas([(668,300),(730,262),(790,300),(835,306),(920,290),(925,480),(870,610),(740,598),(700,572),(676,540),(674,497),(662,450),(668,390),(640,372),(636,330)],1.5)
pas([(216,332),(236,352),(270,367),(320,370),(376,352),(430,378),(480,410),(520,424),(545,412),(545,440),(520,476),(470,499),(415,492),(345,472),(300,448),(266,402),(240,428),(200,452),(160,459),(122,432),(104,402),(96,372),(112,378),(140,376),(172,346)],.8)
cv2.imwrite('new3.png',np.clip(b,0,255).astype(np.uint8));cv2.imwrite('fc.png',cv2.resize(np.clip(b[1600:2420,560:1300],0,255).astype(np.uint8),None,fx=1.4,fy=1.4))
