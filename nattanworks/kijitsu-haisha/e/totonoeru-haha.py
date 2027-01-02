# 字の場所を空けるため、絵を130px下げる（上は、反射＋ぼかしでうめる）
import cv2,numpy as np,os
for n,day in(('2-haha',1),('3-haha',0),('3-haha-toji',0)):
    f=f'{n}-moto.png'
    if not os.path.exists(f):continue
    i=cv2.resize(cv2.imread(f),(1080,1920),interpolation=cv2.INTER_AREA);s=130
    o=np.vstack([cv2.GaussianBlur(cv2.flip(i[:s],0),(0,0),30 if day else 6),i])[:1920].astype(np.float32)
    a=np.clip((235-np.arange(1920))/90,0,1)[:,None,None];c=np.array([96,84,76] if day else [44,28,20])
    cv2.imwrite(f'{n}.png',(o*(1-a)+c*a).astype(np.uint8))
