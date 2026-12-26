# 下絵：えびしを小さくして、たんごろうとほーちゃんの前に仮置き（描き直しの元にする）
import cv2,numpy as np
b=cv2.imread('/home/claude/sns-images/nattanworks/brand/wallpaper/wallpaper_2560x1440.png')
c=cv2.imread('/home/claude/tangorou-web/app/public/oheya/s-normal.webp',cv2.IMREAD_UNCHANGED)
X,Y,S,Z=1030,690,400,3
r=cv2.resize(b[Y:Y+S,X:X+S],None,fx=Z,fy=Z,interpolation=cv2.INTER_LANCZOS4)
H=132*Z;W=round(H*c.shape[1]/c.shape[0]);c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)
x,y=(1172-X)*Z,(1012-132-Y)*Z
a=c[:,:,3:]/255.;r[y:y+H,x:x+W]=(r[y:y+H,x:x+W]*(1-a)+c[:,:,:3]*a).astype(np.uint8)
cv2.imwrite('shitae.png',r)
