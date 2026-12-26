# えびしを、たんごろうとほーちゃんの間へ寄せる
# 使い方: yoseru.py 今の壁紙2560.png 元の壁紙2560.png ebishi_kiri.png 出力名
import cv2,numpy as np,sys
cur,org,cut,out=sys.argv[1:5]
DX,DY=26,-34
im=cv2.imread(cur); o=cv2.imread(org)
im[855:1045,1135:1325]=o[855:1045,1135:1325]          # いったん、えびしのいない絵にもどす
c=cv2.imread(cut,cv2.IMREAD_UNCHANGED); N=147
a=c[...,3:]/255.; pm=cv2.resize(np.dstack([c[...,:3]*a,a*255]).astype(np.float32),(N,N),interpolation=cv2.INTER_AREA)
x,y=1167+DX,877+DY
r=im.astype(np.float32)
sh=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(sh,(x+70,y+134),(50,7),0,0,360,170,-1); sh=cv2.GaussianBlur(sh,(0,0),4)      # テーブルの影
s2=np.zeros_like(sh); s2[y+3:y+N+3,x-3:x+N-3]=(pm[...,3]*.38).astype(np.uint8); s2=cv2.GaussianBlur(s2,(0,0),4)                    # うしろの2人に落ちる影
k=np.maximum(sh,s2)[...,None]/255.
r=r*(1-k)+r*np.array([.42,.58,.76])*k
al=pm[...,3:]/255.; r[y:y+N,x:x+N]=r[y:y+N,x:x+N]*(1-al)+pm[...,:3]
r=np.clip(r,0,255).astype(np.uint8)
cv2.imwrite(out+'_2560x1440.png',r); cv2.imwrite(out+'_1920x1080.png',cv2.resize(r,(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/k.png',cv2.resize(r[690:1070,1040:1420],None,fx=3,fy=3,interpolation=3)); cv2.imwrite('/tmp/full.jpg',cv2.resize(r,(1600,900),interpolation=cv2.INTER_AREA))
