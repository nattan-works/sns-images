# scene.png を88%に縮めて左へ寄せ、右の壁と上下だけ広げる（右のボタンに隠れないように）
import cv2,numpy as np
im=cv2.imread('scene.png');S=1080*.88/im.shape[1]
im=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);h,w=im.shape[:2]
k=w-26;xs=np.arange(1080,dtype=np.float32);n=1080-k
mx=np.where(xs<k,xs,k+(w-1-k)*((xs-k)/n)**1.0).astype(np.float32)
top=110;my=np.arange(1920,dtype=np.float32)-top
my=np.where(my<0,-my,my);my=np.where(my>h-1,2*(h-1)-my,my).astype(np.float32)
o=cv2.remap(im,np.tile(mx,(1920,1)),np.tile(my[:,None],(1,1080)),cv2.INTER_LINEAR)
cv2.imwrite('make/bg.jpg',o,[1,94])
g=cv2.cvtColor(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)
cv2.imwrite('make/bg_quiet.jpg',cv2.addWeighted(cv2.addWeighted(o,.3,g,.7,0),.72,np.full_like(o,(70,45,35)),.28,0),[1,92])
