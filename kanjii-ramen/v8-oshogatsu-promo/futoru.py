# 3ページ目：かんじいの体だけ横に太らせる（クレジットなし）。python3 futoru.py
import cv2,numpy as np
A=cv2.imread('e/0101_ojigi_torii_moto.png');H,W=A.shape[:2];S=W/900
y,x=np.mgrid[0:H,0:W].astype(np.float32)/S
sm=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
c=338.;hw=84.;r=lambda:0
# 高さごとの太らせ方：顔まわり少し、背中〜おなか多め、足は少し
g=1+.05*sm(y,870,915)*(1-sm(y,930,960))+.24*sm(y,930,1050)*(1-sm(y,1150,1330))+.05*sm(y,1150,1250)*(1-sm(y,1350,1388))
u=x-c;hn=hw*g;lim=np.where(u<0,c-226.,456.-c)              # 左右の子にかからない所まで
a=np.abs(u);src=np.where(a<hn,a/g,np.where(a<np.maximum(lim,hn+4),hw+(a-hn)*(lim-hw)/np.maximum(lim-hn,4),a))
sx=c+np.sign(u)*src;m=(y>860)&(y<1395);sx=np.where(m,sx,x)
B=cv2.remap(A,(sx*S).astype(np.float32),(y*S).astype(np.float32),cv2.INTER_CUBIC)
cv2.imwrite('e/0101_ojigi_torii.png',B)
