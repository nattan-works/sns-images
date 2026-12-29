# おち：NEXT DAY... また凶。python3 ochi.py 出力.png
import sys,os
import numpy as np
from PIL import ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_ochi.png').convert('RGB');src=s.copy()
def ell(cx,cy,a,b,g):                                  # 黒目を正面へ（拡大図 520,1510 から6倍）
    m=Image.new('L',(1620,960),0);ImageDraw.Draw(m).ellipse((cx-a-g,cy-b-g,cx+a+g,cy+b+g),fill=255);return m.resize((270,160),Image.LANCZOS)
B=(520,1510,790,1670);c=src.crop(B);n=c.copy()
for cx,cy,dx,dy,w in((494,567,-104,-22,(330,600)),(1022,435,74,-42,(1160,440))):
    col=tuple(int(v) for v in np.array(c.resize((1620,960)).crop((w[0]-25,w[1]-25,w[0]+25,w[1]+25))).reshape(-1,3).mean(0))
    n.paste(col,(0,0),ell(cx,cy,57,87,7).filter(ImageFilter.GaussianBlur(.5)))
for cx,cy,dx,dy,w in((494,567,-104,-22,0),(1022,435,74,-42,0)):
    big=c.resize((1620,960),Image.LANCZOS);m=ell(cx,cy,55,85,0).resize((1620,960),Image.LANCZOS)
    L=Image.new('RGB',big.size);L.paste(big,(dx,dy));M=Image.new('L',big.size,0);M.paste(m,(dx,dy))
    n.paste(L.resize((270,160),Image.LANCZOS),(0,0),M.resize((270,160),Image.LANCZOS))
s.paste(n,B[:2])
o=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
P=lambda x,y:(x*1.05-27,y*1.05-85);Q=4;S='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';J=lambda n:ImageFont.truetype(S,n);INK_=(44,32,36)
def kami(cx,cy,w,rot,t,col):
    L=Image.new('RGB',(200*Q,330*Q),'white');d=ImageDraw.Draw(L);c=100*Q
    d.text((c,30*Q),'おみくじ',font=J(int(w*.215*Q)),fill=INK_,anchor='mm');u=int(w*.43*Q);d.line((c-u,48*Q,c+u,48*Q),fill=INK_,width=2*Q)
    if len(t)==1:d.text((c,(54+w*.40)*Q),t,font=J(int(w*.80*Q)),fill=col,anchor='mm')
    else:
        for i,x in enumerate(t):d.text((c,(52+w*.28+i*w*.50)*Q),x,font=J(int(w*.49*Q)),fill=col,anchor='mm')
    L=L.rotate(rot,Image.BICUBIC,fillcolor='white').resize((200,330),Image.LANCZOS);x,y=round(cx-100),round(cy)
    b=o.crop((x,y,x+200,y+330)).convert('RGB');o.paste(ImageChops.multiply(b,L),(x,y))
kami(P(632,0)[0],P(0,1096)[1],112,0,'凶',(206,16,30));kami(P(967,0)[0],P(0,1155)[1],86,-1,'大吉',(190,120,0))
def fuda(t,cx,cy,w,col,rot):
    f=ImageFont.truetype(F2,int(46*Q));im=Image.new('RGBA',(int((w+30)*Q),84*Q),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8*Q,10*Q,im.width-8*Q,74*Q),15*Q,fill=col+(255,),outline=W+(255,),width=5*Q)
    d.text((im.width//2-4*Q,43*Q),t,font=f,fill=W,anchor='mm');im=im.rotate(rot,Image.BICUBIC,expand=True).resize((int(im.rotate(rot,expand=True).width/Q),int(im.rotate(rot,expand=True).height/Q)),Image.LANCZOS)
    o.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
fuda('GREAT LUCK',930,1068,206,(206,134,0),3)
put(o,word('NEXT DAY...',F2,120,W,W,0,K,15,K,9,700),540,322,3)
put(o,word('BAD LUCK AGAIN?!',F2,230,(255,58,52),(206,10,26),12,W,28,K,18,890),540,492,3)
d=ImageDraw.Draw(o);d.rounded_rectangle((250,622,830,764),28,fill=(255,255,255,255),outline=K,width=5)
d.text((540,672),'ハイ、チーズ！',font=J(68),fill=INK_,anchor='mm');d.text((540,734),'Hai, chiizu! = Say cheese!',font=ImageFont.truetype(G+'Poppins-Bold.ttf',32),fill=(34,58,110),anchor='mm')
o.convert('RGB').save(sys.argv[1])
