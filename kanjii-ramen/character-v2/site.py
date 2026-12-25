import cv2,numpy as np
from PIL import Image
R='/home/claude/kr-site/apps/web/'
im=cv2.imread('/tmp/kanjii_v2.png');H,W=im.shape[:2]
bg=np.median(im[:100,:100].reshape(-1,3),0).astype(np.float32)
f=im.astype(np.float32);df=np.abs(f-bg).max(-1)
# silhouette: dark outline/colour, filled
m=((bg-f).max(-1)>22).astype(np.uint8)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
m[int(.873*H):][(hsv[int(.873*H):,:,1]<60)&(hsv[int(.873*H):,:,2]>195)]=0
m[int(.913*H):]=0
m[:int(.31*H),int(.38*W):int(.515*W)][(hsv[:int(.31*H),int(.38*W):int(.515*W),1]<40)]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea)
a=np.zeros((H,W),np.uint8);cv2.drawContours(a,[c],-1,255,-1);gap=((np.abs(f-bg).max(-1)<40)&(hsv[...,1]<40)).astype(np.uint8);gap[:int(.79*H)]=0;gap[:,:int(.44*W)]=0;gap[:,int(.555*W):]=0;a[gap>0]=0;a[int(.895*H):,int(.455*W):int(.535*W)]=0;a=cv2.erode(a,np.ones((3,3)));a=cv2.GaussianBlur(a,(0,0),1.2)
rgba=Image.fromarray(np.dstack([im[...,::-1],a]));rgba.save('/tmp/kanjii_v2_cut.png')
b=rgba.getbbox();c=rgba.crop(b);s=max(c.size);q=Image.new('RGBA',(s,s),(0,0,0,0));q.paste(c,((s-c.width)//2,(s-c.height)//2))
for n in 'ab':
    for z in (128,320): q.resize((z,z),Image.LANCZOS).save(R+f'img/kanjii-{n}-{z}.webp',quality=92)
full=Image.open('/tmp/kanjii_v2.png').convert('RGB').resize((720,720),Image.LANCZOS)
for n in '34': full.save(R+f'lp/img/kanjii-{n}.webp',quality=90)
ic=Image.open('/tmp/kanjii_icon.png').convert('RGB');ic.resize((180,180),Image.LANCZOS).save(R+'img/apple-touch-icon.png')
# favicon: emoji face only on yellow disc (words are unreadable at 64px)
src=open('/tmp/emoji3.py').read();g={};exec(src[:src.index("L=[(")],g)
fv=Image.new('RGB',(512,512),(255,214,60));k=g['kan'](335);fv.paste(k,(88,52),k)
mk=Image.new('L',(2048,2048),0);from PIL import ImageDraw;ImageDraw.Draw(mk).ellipse((0,0,2047,2047),fill=255)
fv.putalpha(mk.resize((512,512),Image.LANCZOS));fv.resize((64,64),Image.LANCZOS).save(R+'img/favicon-64.png')
o=Image.new('RGB',(1500,900),(120,170,220));z=q.resize((640,640));o.paste(z,(0,0),z);z=fv.resize((256,256));o.paste(z,(660,0),z);z=Image.open(R+'img/favicon-64.png');o.paste(z,(700,300),z)
sc=Image.open('/home/claude/sns-images/kanjii-ramen/character-v2/scenes/1227_sushi_scene_v2.png').convert('RGB');print(sc.size);sc.thumbnail((506,900));o.paste(sc,(980,0));o.save('/tmp/chk.png')
