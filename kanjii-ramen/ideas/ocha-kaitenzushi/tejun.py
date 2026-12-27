# お茶のいれ方 3枚＋一覧。写真 p1/bg/p4 に、イラスト ch2・ch3（青背景）を白ふちで置く
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F='../sns-images/kanjii-ramen/v4-konbini-food/fonts/anton.ttf'
import os
if not os.path.exists(F): F='../../v4-konbini-food/fonts/anton.ttf'
A=lambda s:ImageFont.truetype(F,s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
N=(18,38,84);Y=(255,214,40);RD=(214,38,34)
def cuts(fn):
    b=cv2.imread(fn);bi=b.astype(np.int16)
    fg=((bi[:,:,0]-np.maximum(bi[:,:,1],bi[:,:,2]))<70).astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(fg);out=[]
    for i in sorted([i for i in range(1,n) if st[i][4]>60000],key=lambda i:st[i][0]):
        x,y,w,h,_=st[i];p=30;s=np.s_[max(0,y-p):y+h+p,max(0,x-p):x+w+p];m=(lab[s]==i).astype(np.uint8)*255;c=b[s].copy()
        e=cv2.erode(m,np.ones((3,3),np.uint8));lim=np.maximum(c[:,:,1],c[:,:,2]);c[:,:,0]=np.minimum(c[:,:,0],np.clip(lim.astype(int)+12,0,255).astype(np.uint8))
        o=cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))),(3,3),0);a=cv2.GaussianBlur(e,(3,3),0)[:,:,None]/255.
        out.append(np.dstack([(c*a+255*(1-a)).astype(np.uint8)[:,:,::-1],o]))
    return out
G,K,R=cuts('ch2.png');KP,_,KD=cuts('ch3.png')   # _ はお箸の絵なので使わない
# 押すかんじいの右足のだいだい色を赤にそろえる
h,w=KP.shape[:2];r=KP[int(h*.8):int(h*.93),int(w*.45):int(w*.65),:3];hsv=cv2.cvtColor(r.copy(),cv2.COLOR_RGB2HSV);m=(hsv[:,:,0]>4)&(hsv[:,:,0]<24)&(hsv[:,:,1]>140);hsv[:,:,0][m]=1;hsv[:,:,2][m]=np.minimum(hsv[:,:,2][m],222);r[:]=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB)
def put(im,a,H,cx,by):
    s=Image.fromarray(a);s=s.resize((round(s.width*H/s.height),H),Image.LANCZOS);im.paste(s,(round(cx-s.width/2),by-H),s)
def page(fn,num,en,ja,yomi):
    im=Image.open(fn).convert('RGB').resize((1080,1920),Image.LANCZOS);d=ImageDraw.Draw(im)
    d.ellipse((470,262,610,402),fill=RD,outline='white',width=9);d.text((540,331),str(num),font=A(96),fill='white',anchor='mm')
    s=150
    while d.textlength(en,font=A(s))>900: s-=2
    d.text((540,505),en,font=A(s),fill=Y,stroke_width=14,stroke_fill=N,anchor='mm')
    w=max(d.textlength(ja,font=J(88)),d.textlength(yomi,font=J(38,'Bold')))/2+48
    d.rounded_rectangle((540-w,612,540+w,800),32,fill='white',outline=N,width=6)
    d.text((540,651),yomi,font=J(38,'Bold'),fill=(90,100,125),anchor='mm');d.text((540,728),ja,font=J(88),fill=N,anchor='mm')
    return im,d
a,_=page('p1.png',1,'ADD TEA POWDER','粉茶を入れる','こなちゃを いれる');put(a,G,400,270,1800)
b,d=page('bg.png',2,'PUSH THE CUP!','お湯を入れる','おゆを いれる');put(b,KP,560,300,1690)
d=ImageDraw.Draw(b);t="Careful, it's HOT!";w=d.textlength(t,font=P(50))/2+34;d.rounded_rectangle((540-w,836,540+w,922),43,fill=RD,outline='white',width=6);d.text((540,878),t,font=P(50),fill='white',anchor='mm')
c,_=page('p4.png',3,'ENJOY!','いただきます','itadakimasu');put(c,G,290,170,1860);put(c,KD,440,540,1880);put(c,R,390,905,1865)
S=[a,b,c]
for i,x in enumerate(S,1): x.save(f'kanjii_ocha_irekata_{i}.jpg',quality=93)
o=Image.new('RGB',(1080*3+80,1960),'white')
for i,x in enumerate(S): o.paste(x,(20+i*1100,20))
o.resize((1660,980),Image.LANCZOS).save('kanjii_ocha_irekata_ichiran.jpg',quality=92)
