# 2〜5の場面に文字を入れる。python3 bamen.py → 0108_s1.jpg〜0108_s6.jpg と ichiran（一覧）。文字なしは e2/n_*.png
import os,sys,re,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(H+'top.py').read();exec(src[src.index('def word('):src.index("if 'nomoji'")])
subprocess.run([sys.executable,H+'ochi.py',H+'e2/n_ochi.png'],check=True)
fit=lambda p:Image.open(H+p).convert('RGB')
def cover(i):
    k=max(1080/i.width,1920/i.height);i=i.resize((round(i.width*k),round(i.height*k)),Image.LANCZOS);x=(i.width-1080)//2;y=(i.height-1920)//2;return i.crop((x,y,x+1080,y+1920)).filter(ImageFilter.UnsharpMask(1.6,60,2))
# 注ぐ場面：湯のみの下に落ちていたお湯を消す
a=np.array(fit('e2/0108_sosogu_moto.png')).astype(float);y0,y1,x0,x1=1113,1268,366,406;w=x1-x0
l=a[y0:y1,x0-w-4:x0-4][:,::-1];r=a[y0:y1,x1+4:x1+w+4][:,::-1];g=np.linspace(0,1,w)[None,:,None];m=np.zeros(a.shape[:2],np.float32)
new=a.copy();new[y0:y1,x0:x1]=l*(1-g)+r*g;m[y0-2:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),2.5);m[:y0]=0
pool=a.copy();a=a*(1-m[:,:,None])+new*m[:,:,None]
src2=a[1228:1268,455:535].copy();a[1228:1268,345:425]=a[1228:1268,345:425]*.15+src2*.85   # しぶきを、となりの受け皿で
cover(Image.fromarray(a.clip(0,255).astype('uint8'))).save(H+'e2/n_sosogu.png')
cover(fit('e2/0108_jaguchi_moto.png')).save(H+'e2/n_jaguchi.png');
# 粉茶：上（落ち着いたお客さん）は moto、下（3人。手が正しい）は moto2
up=fit('e2/0108_kona_moto.png').resize((1080,1890),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2));dn=fit('e2/0108_kona_moto2.png').resize((1080,1920),Image.LANCZOS)
DY=int(os.environ.get('DY','103'));SE=int(os.environ.get('SE','1062'));c=Image.new('RGB',(1080,1920));t=up.crop((0,0,1080,1));[c.paste(t,(0,y)) for y in range(DY)];c.paste(up,(0,DY));m=Image.new('L',(1080,1920),0);ImageDraw.Draw(m).rectangle((0,SE,1080,1920),fill=255);c.paste(dn,(0,0),m.filter(ImageFilter.GaussianBlur(3)));c.save(H+'e2/n_kona.png')
K=(22,16,24);W=((255,255,255),(240,240,240),[(K,12)]);Y=((255,240,70),(255,166,0),[(K,21),((214,18,32),13)])
P=subprocess.run(['fc-match','-f','%{file}|%{index}','Noto Sans CJK JP:weight=210'],capture_output=True,text=True).stdout.split('|')
J=lambda s:ImageFont.truetype(P[0],s,index=int(P[1])&0xffff)
def ja(parts,cy,size,lit=0,cx=540):   # parts=[(字,ふりがな)]。litの数だけ黄色（カラオケ）
    global o
    d=ImageDraw.Draw(o);f=J(size);r=J(round(size*.36));x=cx-sum(f.getlength(t) for t,_ in parts)/2
    for i,(t,k) in enumerate(parts):
        c=(255,214,0) if i<lit else (255,255,255);n=f.getlength(t)
        d.text((x,cy),t,font=f,fill=c,stroke_width=round(size*.11),stroke_fill=K,anchor='lm')
        if k:d.text((x+n/2,cy-size*.74),k,font=r,fill=c,stroke_width=round(size*.07),stroke_fill=K,anchor='mm')
        x+=n
def s(n,p):
    global o;o=Image.open(H+p).convert('RGBA')
def save(n):o.convert('RGB').save(H+f'0108_s{n}.jpg',quality=90)
s(1,'0108_top_v4.png');save(1)
s(2,'e/0108_top_v4_nomoji.png');word('WHY?',330,*Y,540,262,-2);word('COMMENT YOUR GUESS!',820,*W,540,690);save(2)
s(3,'e2/n_jaguchi.png');word('NOT A SINK!',700,*W,540,330);word("IT'S HOT WATER!",900,*Y,540,1380,-2);save(3)
s(4,'e2/n_kona.png');word("IT'S FOR",330,*W,290,300);ja([('お',''),('茶','ちゃ')],300,170,2,720);word('OCHA = TEA. AND IT\'S FREE!',860,*Y,540,850);save(4)
s(5,'e2/n_sosogu.png');ja([('お',''),('茶','ちゃ'),('を',''),('入','い'),('れ',''),('ま',''),('す','')],300,128,3);word('OCHA O IREMASU = I MAKE TEA',840,*W,540,425);save(5)
s(6,'e2/n_ochi.png');word('BEST BATH',560,*W,540,262);word('EVER!',400,*Y,540,725,-2);save(6)
i=Image.new('RGB',(6*480+50,853),'white')
for n in range(6): i.paste(Image.open(H+f'0108_s{n+1}.jpg').resize((480,853),Image.LANCZOS),(n*490,0))
i.save(H+'0108_ichiran.jpg',quality=90)
