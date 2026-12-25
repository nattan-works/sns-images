import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
im=cv2.imread('/home/claude/sns-images/tangoro/higgsfield/new-2026-12-12/tangoro_expressions.png');k=2048/1054
def cut(x0,y0,x1,y1):
    c=im[int(y0*k):int(y1*k),int(x0*k):int(x1*k)];c=cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    h,w=c.shape[:2];lum=c.min(-1);bgm=(lum>205).astype(np.uint8)
    pad=cv2.copyMakeBorder(bgm,3,0,3,3,cv2.BORDER_CONSTANT,value=1);n,l=cv2.connectedComponents(pad,connectivity=4);out=(l==l[0,0])[3:,3:-3]
    m=(~out).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)));n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255
    m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.2)
    return Image.fromarray(np.dstack([c[...,::-1],m]))
A=cut(0,4,262,243);B=cut(0,350,255,590)
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
SKY=(205,235,250);NAVY=(38,52,95)
def icon(ch,w,dx=0,y=395):
    o=Image.new('RGB',(1000,1000),SKY);d=ImageDraw.Draw(o)
    d.text((500,140),'ゲームで',font=J(122),fill=NAVY,anchor='mm');d.text((500,295),'英単語',font=J(190),fill=NAVY,anchor='mm')
    bb=ch.getbbox();c=ch.crop(bb);h=int(c.height*w/c.width);c=c.resize((w,h),Image.LANCZOS)
    P=30;a=Image.new('L',(w+2*P,h+2*P),0);a.paste(c.split()[3],(P,P));st=a.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.5))
    x=500-w//2+dx;o.paste((255,255,255),(x-P,y-P),st);o.paste(c,(x,y),c);print(w,h,y+h);return o
if __name__=='__main__':
    old=Image.open('/home/claude/sns-images/tangoro/profile/icon_400.png').convert('RGB').resize((1000,1000))
    L=[('今',old),('1 やったー',icon(A,660)),('2 正解',icon(B,640))]
    src=open('emoji.py').read();s=src[src.index("J=ImageFont"):].replace('icon_LJ_{"ABC"[j]}','tango_usual_{j}').replace('kanjii_icon_learn_japanese.png','tangoro_icon_mihon.png').replace(";kan(1000).save('kanjii_emoji.png')","")
    exec(s)
