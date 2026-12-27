# 写真（bg.png）に、いつものイラスト（ch2.png、青背景）を白ふちのシールのように置く
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
src=cv2.imread('ch2.png',cv2.IMREAD_UNCHANGED);print(src.shape, src[5,5])
b=src[:,:,:3]; bi=b.astype(np.int16)
fg=((bi[:,:,0]-np.maximum(bi[:,:,1],bi[:,:,2]))<70).astype(np.uint8)*255
if src.shape[2]==4: fg[src[:,:,3]<200]=0
n,lab,st,_=cv2.connectedComponentsWithStats(fg)
idx=sorted([i for i in range(1,n) if st[i][4]>60000],key=lambda i:st[i][0]);print([st[i].tolist() for i in idx])
def cut(i):
    x,y,w,h,_=st[i];m=(lab==i).astype(np.uint8)*255
    p=30;y0,x0=max(0,y-p),max(0,x-p);m=m[y0:y+h+p,x0:x+w+p];c=b[y0:y+h+p,x0:x+w+p].copy()
    # 中の穴をうめない（手足のすき間は残す）。ふちの青をのぞく
    e=cv2.erode(m,np.ones((3,3),np.uint8));lim=np.maximum(c[:,:,1],c[:,:,2]);c[:,:,0]=np.minimum(c[:,:,0],np.clip(lim.astype(int)+12,0,255).astype(np.uint8))
    o=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    a=cv2.GaussianBlur(e,(3,3),0)[:,:,None]/255.
    rgb=(c*a+255*(1-a)).astype(np.uint8);o=cv2.GaussianBlur(o,(3,3),0)
    return Image.fromarray(np.dstack([rgb[:,:,::-1],o]))
G,K,R=[cut(i) for i in idx]
bg=Image.open('bg.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
def put(im,h,cx,by):
    s=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);bg.paste(s,(round(cx-s.width/2),by-h),s)
put(K,520,265,1700);put(G,300,560,1880);put(R,370,875,1890)
bg.save('kanjii_ocha_shashin.jpg',quality=94);bg.save('awase.png')
