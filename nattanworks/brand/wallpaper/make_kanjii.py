# 壁紙のかんじいだけを新しい見た目（character-v2）に入れかえる
# 使い方: make_kanjii.py えびし入り壁紙2560.png work/kanjii_kakinaoshi.png 出力名
import cv2,numpy as np,sys
base,gen,out=sys.argv[1:4]
im=cv2.imread(base); X,Y,S=1270,620,400
o=cv2.resize(im[Y:Y+S,X:X+S],(1200,1200),interpolation=cv2.INTER_LANCZOS4)
g=cv2.resize(cv2.imread(gen),(1200,1212),interpolation=cv2.INTER_AREA)[:1200]  # 縦に1%ちぢんでいた分をもどす
P=lambda *p:[np.array(p,np.int32)]
m=np.zeros((1200,1200),np.uint8)
cv2.fillPoly(m,P((250,440),(300,428),(900,428),(924,440),(922,600),(922,690),(895,740),(884,800),(850,830),(770,890),(735,905),(740,962),(640,985),(625,998),(540,998),(530,985),(430,962),(432,900),(380,855),(320,790),(280,700),(256,560)),255)
# れんげちゃんと、ほーちゃんの持ち物は、元の絵のまま前に出す
cv2.circle(m,(1050,780),170,0,-1)
cv2.fillPoly(m,P((276,608),(302,608),(302,662),(324,685),(326,740),(320,798),(292,800),(282,826),(244,826)),0)
m=cv2.GaussianBlur(m,(0,0),3)
# テーブルの影はゆるくなじませる
k=np.zeros_like(m); cv2.ellipse(k,(585,935),(200,40),0,0,360,255,-1); k=cv2.GaussianBlur(k,(0,0),14); k[:, :]=np.where(np.arange(1200)[:,None]>880,k,0)
m=np.maximum(m,k)
A=cv2.resize(m,(S,S),interpolation=cv2.INTER_AREA)[...,None]/255.
G=cv2.resize(g,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32)
r=im.astype(np.float32); r[Y:Y+S,X:X+S]=r[Y:Y+S,X:X+S]*(1-A)+G*A
r=np.clip(r,0,255).astype(np.uint8)
cv2.imwrite(out+'_2560x1440.png',r); cv2.imwrite(out+'_1920x1080.png',cv2.resize(r,(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/k.png',cv2.resize(r[Y:Y+S,X:X+S],(1200,1200),interpolation=3)); cv2.imwrite('/tmp/full.jpg',cv2.resize(r,(1600,900),interpolation=cv2.INTER_AREA))
