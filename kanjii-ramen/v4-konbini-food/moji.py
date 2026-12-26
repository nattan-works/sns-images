# 冒頭1秒のパワーワードの見せ方（ふち・立体・かたむき・放射線）
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,os
G='/usr/share/fonts/truetype/google-fonts/'
def pick(*n):
    for x in n:
        if os.path.exists(G+x): return G+x
    return G+'Poppins-Bold.ttf'
F1='/tmp/fonts/anton.ttf';F2='/tmp/fonts/bangers.ttf';F3='/tmp/fonts/luckiest-guy.ttf'
K=(20,16,28);W=(255,255,255);Y=(255,214,20);R=(230,24,30)
def word(t,font,size,top,bot,o1=14,c1=W,o2=30,c2=K,depth=16,maxw=960):
    f=ImageFont.truetype(font,size);p=o2+depth+20
    b=f.getbbox(t,stroke_width=0);w,h=b[2]-b[0],b[3]-b[1];im=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0));xy=(p-b[0],p-b[1]);d=ImageDraw.Draw(im)
    for i in range(depth,-1,-2): d.text((xy[0]+i*.35,xy[1]+i),t,font=f,fill=c2,stroke_width=o2,stroke_fill=c2)
    d.text(xy,t,font=f,fill=c1,stroke_width=o1,stroke_fill=c1)
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text(xy,t,font=f,fill=255)
    g=Image.new('RGBA',im.size)
    gd=ImageDraw.Draw(g)
    for y in range(im.height):
        a=min(1,max(0,(y-p)/h));gd.line((0,y,im.width,y),fill=tuple(int(top[j]*(1-a)+bot[j]*a) for j in range(3))+(255,))
    im.paste(g,(0,0),m)
    if im.width>maxw+2*p-2*o2: r=(maxw+2*p-2*o2)/im.width;im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    return im
def rays(size,cx,cy,col,n=26,a=235):
    im=Image.new('RGBA',size,(0,0,0,0));d=ImageDraw.Draw(im)
    for i in range(n):
        t=2*math.pi*i/n;s=math.pi/n*.5;L=1500;d.polygon([(cx,cy),(cx+L*math.cos(t-s),cy+L*math.sin(t-s)),(cx+L*math.cos(t+s),cy+L*math.sin(t+s))],fill=col+(a,))
    return im
def put(o,w,cx,cy,rot=0,s=1):
    if s!=1:w=w.resize((int(w.width*s),int(w.height*s)),Image.LANCZOS)
    if rot:w=w.rotate(rot,Image.BICUBIC,expand=True)
    o.alpha_composite(w,(max(0,int(cx-w.width/2)),max(0,int(cy-w.height/2))))
def star(cx,cy,r1,r2,n,col):
    im=Image.new('RGBA',(1080,1100),(0,0,0,0));p=[(cx+(r1 if i%2 else r2)*math.cos(math.pi*i/n)*1.35,cy+(r1 if i%2 else r2)*math.sin(math.pi*i/n)*.62) for i in range(2*n)]
    ImageDraw.Draw(im).polygon(p,fill=col);return im
new=lambda:Image.new('RGBA',(1080,1100),(0,0,0,0))
YT,YB=(255,240,70),(255,176,0)
def A():
    o=new();put(o,word('TOURISTS',F1,150,W,(235,235,235),0,K,20,K,12),540,292,4);put(o,word('LOVE THIS!',F1,232,YT,YB,0,K,24,R,22,980),540,474,4);return o
def B():
    o=new();o.alpha_composite(star(540,410,300,395,18,K+(255,)));o.alpha_composite(star(540,410,282,374,18,R+(255,)))
    put(o,word('Tourists',F3,120,W,W,0,K,16,K,10),540,315,4);put(o,word('LOVE this!',F3,176,YT,YB,0,K,20,K,14,840),540,465,4);return o
def C():
    o=new();put(o,word('TOURISTS GO',F2,140,W,(235,235,235),0,K,20,K,12),540,292,4);put(o,word('CRAZY!',F2,300,YT,(255,120,0),0,K,24,R,22,980),540,470,4);return o

def speed(size,cx,cy,seed=3,n=150,col=(28,24,38)):
    import random;random.seed(seed);S=2;im=Image.new('RGBA',(size[0]*S,size[1]*S),(0,0,0,0));d=ImageDraw.Draw(im)
    for i in range(n):  # 漫画の集中線（太さ・長さ・間をばらばらに。放射状のしま模様にしない）
        t=random.uniform(0,2*math.pi);w=random.uniform(.0015,.011);r=random.uniform(.92,1.25);rx,ry=560*r,330*r;L=1700
        d.polygon([((cx+rx*math.cos(t))*S,(cy+ry*math.sin(t))*S),((cx+L*math.cos(t-w))*S,(cy+L*math.sin(t-w))*S),((cx+L*math.cos(t+w))*S,(cy+L*math.sin(t+w))*S)],fill=col+(230,))
    return im.resize(size,Image.LANCZOS)
