import cv2,numpy as np
from PIL import Image,ImageOps
R='/home/claude/nattan-works/sns-images/kanjii-ramen/higgsfield/new-2026-12-12/'
def cut(f,box,out):
    im=cv2.imread(R+f);x0,y0,x1,y1=box;im=im[y0:y1,x0:x1]
    h,w=im.shape[:2]
    m=np.full((h,w),cv2.GC_PR_FGD,np.uint8)
    ff=np.zeros((h+2,w+2),np.uint8)
    for p in [(1,1),(w-2,1),(1,h-2),(w-2,h-2)]:
        cv2.floodFill(im.copy(),ff,p,0,(7,7,7),(7,7,7),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    fg=(ff[1:-1,1:-1]==0).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(fg)
    fg=(l==1+s[1:,4].argmax()).astype(np.uint8)
    c,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    a=np.zeros((h,w),np.uint8);cv2.drawContours(a,c,-1,255,-1)
    a=cv2.erode(a,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(3,3),0)
    Image.fromarray(np.dstack([im[:,:,::-1],a])).crop(Image.fromarray(a).getbbox()).save(out)
K='kanjii_expressions.png';G='guruchan_renge_expressions.png'
cut(K,(1540,770,2048,1200),'k_star.png')
cut(K,(1490,55,2048,540),'k_ok.png')
cut(K,(0,55,512,540),'k_ho.png')
cut(G,(0,20,512,515),'g_yay.png')
cut(G,(512,120,1024,540),'g_whoa.png')
cut(G,(0,640,512,1225),'r_go.png')
cut(G,(1024,640,1536,1225),'r_nice.png')
U='/mnt/user-data/uploads/'
for n,b,o in [('a11f40a0',(190,0,1324,2016),'fuji'),('a1ee42c6',(600,500,1180,1531),'cross'),('3f1f03a0',(330,100,1110,1487),'park')]:
    im=ImageOps.exif_transpose(Image.open(U+n+'-image.jpg')).convert('RGB');print(im.size)
    im.crop(b).resize((1080,1920),Image.LANCZOS).save(o+'.jpg',quality=93)
ims=[Image.open(f+'.png') for f in ['k_star','k_ok','k_ho','g_yay','g_whoa','r_go','r_nice']]+[Image.open(f+'.jpg').resize((270,480)) for f in ['fuji','cross','park']]
o=Image.new('RGB',(3300,520),(60,120,200));x=0
for m in ims:
    o.paste(m,(x,0),m if m.mode=='RGBA' else None);x+=m.width+10
o.crop((0,0,x,520)).save('chk.jpg')
