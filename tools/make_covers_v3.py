# X(1500x500)とThreads(1500x1000)のバナー v3（2026-12-26 スマホ基準）
# スマホのXは左右が約125pxずつ切れ、上24%に時計・電波、左上に＜、右上に🔍、左下にアイコンが重なる
# → 大事なものは x345〜1155 / y120〜430 に入れる。Threadsは同じ配置を190px下げる
import sys,random,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
D,OUT=sys.argv[1:3]   # 素材フォルダ（tangoro_ex.png hochan_ex.png kv2.png）、出力先
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',int(s))
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',int(s))
YEL=(255,214,60);INK=(38,38,46);SKY=(205,235,250);NAVY=(38,52,95);CREAM=(251,248,243);S=2;L=Image.LANCZOS
def cut(im,x0,y0,x1,y1,k):
    c=im[int(y0*k):int(y1*k),int(x0*k):int(x1*k)];c=cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    b=(c.min(-1)>205).astype(np.uint8);p=cv2.copyMakeBorder(b,3,0,3,3,cv2.BORDER_CONSTANT,value=1)
    n,l=cv2.connectedComponents(p,connectivity=4);m=(~(l==l[0,0])[3:,3:-3]).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)));n,l,s,_=cv2.connectedComponentsWithStats(m)
    m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255;m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.2)
    r=Image.fromarray(np.dstack([c[...,::-1],m]));return r.crop(r.getbbox())
def put(o,c,h,x,floor):
    w=c.width*h//c.height;o.paste(c.resize((w*S,h*S),L),(x*S,(floor-h)*S),c.resize((w*S,h*S),L));return x+w
def tango(H,dy):
    o=Image.new('RGB',(1500*S,H*S),SKY);d=ImageDraw.Draw(o);random.seed(4);d.rectangle((0,(430+dy)*S,1500*S,H*S),fill='white')
    W='adventure picnic journey winter forest promise dream courage library island music treasure morning future'.split();i=0
    for r,y in enumerate(range(445+dy,H,75)):
        x=-40-(r%2)*110
        while x<1500: t=W[i%len(W)];i+=1;d.text((x*S,y*S),t,font=P(36*S),fill=(190,224,243));x+=d.textlength(t,font=P(36*S))/S+60
    d.rectangle((0,0,1500*S,(430+dy)*S),fill=SKY)
    a=cv2.imread(D+'/tangoro_ex.png');b=cv2.imread(D+'/hochan_ex.png')
    e=put(o,cut(a,0,4,262,243,2048/1054),285,330,430+dy);f=put(o,cut(b,14,10,230,224,2048/950),150,1112,430+dy);print('tangoro',e,f)
    d.text((875*S,(178+dy)*S),'ゲームで',font=J(80*S),fill=NAVY,anchor='mm');d.text((875*S,(305+dy)*S),'英単語',font=J(144*S),fill=NAVY,anchor='mm')
    return o.resize((1500,H),L)
def kanjii(H,dy):
    o=Image.new('RGB',(1500*S,H*S),YEL);d=ImageDraw.Draw(o);R=88
    for r,y in enumerate(range(H*S+R*2,-R,-R)):
        for x in range(-R*2+(r%2)*R,1500*S+R*2,R*2):
            d.ellipse((x-R,y-R,x+R,y+R),fill=YEL)
            for q in (R-4,R-28,R-52): d.ellipse((x-q,y-q,x+q,y+q),outline=(250,201,38),width=5)
    d.rectangle((0,0,1500*S,(430+dy)*S),fill=CREAM)
    a=np.asarray(Image.open(D+'/kv2.png').convert('RGB')).astype(np.float32);bg=np.median(a[:80,:80].reshape(-1,3),0)
    a=np.clip(a/bg*np.array(CREAM),0,255)[40:1890,150:1740]
    h,w=a.shape[:2];m=np.zeros((h,w),np.uint8);m[45:-25,45:-45]=255;m=cv2.GaussianBlur(m,(0,0),14)[...,None]/255.;a=a*m+np.array(CREAM)*(1-m)
    c=Image.fromarray(a.astype(np.uint8)).convert('RGBA');print('kanjii',put(o,c,310,340,427+dy))
    f=100
    while d.textlength('JAPANESE',font=P(f*S))<530*S: f+=1
    for t,y,s,col in (('LEARN',170,f,INK),('JAPANESE',272,f,INK),('1 word a day',364,52,(34,58,110))): d.text((622*S,(y+dy)*S),t,font=P(s*S),fill=col,anchor='lm')
    return o.resize((1500,H),L)
for n,g in (('tangoro',tango),('kanjii',kanjii)):
    g(500,0).save(f'{OUT}/{n}_x_header.png');g(1000,190).save(f'{OUT}/{n}_threads_cover.png')
