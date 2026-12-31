# 形がおかしい鏡もちを消す（クレジットなし）。python3 kagami_kesu.py
import cv2,numpy as np
s=cv2.imread('e/0104_top_ima_moto.png');k=s.shape[1]/920
X=lambda v:int((180+v/2)*k);Y=lambda v:int((480+v/2)*k)
x0,x1=X(328),X(468);w=x1-x0
o=s.copy()
# 壁：すぐ上の壁（部屋の角の線ごと）を下へのばし、明るさは左どなりの壁に合わせる
top=s[Y(-6):Y(14),x0:x1].astype(float).mean(0);l0=s[Y(-6):Y(14),x0-14:x0-4].astype(float).mean((0,1))
for y in range(Y(14),Y(164)):o[y,x0:x1]=np.clip(top*(s[y-3:y+4,x0-14:x0-4].astype(float).mean((0,1))/l0),0,255)
n=np.random.default_rng(1).normal(0,1.6,(Y(164)-Y(14),w,1));r=o[Y(14):Y(164),x0:x1].astype(float)+n
o[Y(14):Y(164),x0:x1]=np.clip(cv2.GaussianBlur(r,(5,5),0),0,255)
# 台の上に残った金色を、すぐ下の木の色で消す
h=Y(172)-Y(163);o[Y(163):Y(172),X(345):X(450)]=cv2.GaussianBlur(o[Y(172)+2:Y(172)+2+h,X(345):X(450)][::-1],(9,9),0)
cv2.imwrite('e/0104_top_ima.png',o)
cv2.imwrite('/home/claude/tts/k.png',cv2.resize(o[Y(-40):Y(330),X(150):X(700)],None,fx=2,fy=2) if k<2 else o[Y(-40):Y(330),X(150):X(700)])
