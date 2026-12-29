# かんじい 人間界の3人バナー（X 1500x500 / YouTube 2560x1440）
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage
SRC,OUT=sys.argv[1],sys.argv[2]
YEL=(255,214,60);INK=(38,38,46);NAVY=(34,58,110);LINE=(250,201,38);RED=(205,40,38)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
im=Image.open(SRC).convert('RGBA');A=np.asarray(im)
lab,n=ndimage.label(A[...,3]>40);sz=ndimage.sum(np.ones(lab.shape),lab,range(1,n+1))
big=sorted(np.argsort(sz)[-3:]+1,key=lambda i:ndimage.center_of_mass(lab==i)[1])
print('parts',n,sorted(sz)[-4:])
def cut(i):
    m=ndimage.binary_dilation(lab==i,iterations=4);b=A.copy();b[...,3]=np.where(m,b[...,3],0);return Image.fromarray(b)
g,k,r=[cut(i) for i in big]
S=im.width+400
grp=Image.new('RGBA',(S,im.height+80));
for p,dx in((k,0),(g,150),(r,-215)):
    l=Image.new('RGBA',grp.size);l.paste(p,(200+dx,40));grp.alpha_composite(l)
def outline(g,w):
    a=g.split()[3].filter(ImageFilter.GaussianBlur(w*.6)).point(lambda v:255 if v>18 else 0).filter(ImageFilter.GaussianBlur(1))
    o=Image.new('RGBA',g.size,(255,255,255,0));o.putalpha(a);o.alpha_composite(g);return o
bb=grp.getbbox();print('group',bb);grp=grp.crop(bb)
def bg(W,H,R):
    o=Image.new('RGB',(W*2,H*2),YEL);d=ImageDraw.Draw(o)
    for q,y in enumerate(range(H*2+R*2,-R,-R)):
        for x in range(-R*2+(q%2)*R,W*2+R*2,R*2):
            d.ellipse((x-R,y-R,x+R,y+R),fill=YEL)
            for z in(R-6,int(R*.7),int(R*.42)):d.ellipse((x-z,y-z,x+z,y+z),outline=LINE,width=6)
    return o.resize((W,H),Image.LANCZOS)
def put(o,scale,x,y):
    p=grp.resize((int(grp.width*scale),int(grp.height*scale)),Image.LANCZOS)
    c=Image.new('RGBA',(p.width+40,p.height+40));c.paste(p,(20,20));c=outline(c,7)
    o.paste(c,(x-20,y-20),c);print('at',x,y,p.size)
def bubble(d,x,y,t,s):
    w=d.textlength(t,font=J(s));p=s*.6;h=s*1.7
    d.rounded_rectangle((x,y,x+w+2*p,y+h),h/2,fill=RED);d.text((x+p,y+h/2),t,font=J(s),fill='white',anchor='lm');return x+w+2*p
# Facebookページのカバー v2：2026-12-29 の実機プレビューに合わせた。1170x784 の枠に全体が出て、下72pxは白い面で隠れる（画面=画像x.78）
# 避ける所：真ん中のアイコン 中心(750,809) 半径331。パソコンは y217-787 あたりだけ見えるので、大事な物はその中に
o=bg(1500,1005,110);d=ImageDraw.Draw(o)
put(o,.29,1004,264)
d.text((74,184),'LEARN',font=F(148),fill=INK);d.text((74,316),'JAPANESE',font=F(148),fill=INK)
bubble(d,580,240,'日本語',50)
d.text((80,540),'1 word a day',font=F(46),fill=NAVY)
o.save(OUT+'/facebook_cover_v2_1500x1005.png')
