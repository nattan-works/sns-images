# おちの絵：moto1（店内・3人）＋ nashi（布なし）＋ moto2（お風呂のかんじいの顔）＋いつもの湯のみ（写真）。python3 ochi.py 出力.png
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
o=Image.open(H+'e2/0108_ochi_moto1.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
def poly(size,pts,bl=1.,S=3):
    m=Image.new('L',(size[0]*S,size[1]*S),0);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl))
E0=lambda cx,cy,A,B,t0=0,t1=360:[(cx+A*np.cos(np.radians(t)),cy+B*np.sin(np.radians(t))) for t in np.linspace(t0,t1,24)]
# 1) のびた布を消す（moto_nashi＝布も器もない絵を、ずれを合わせて必要な所だけ使う）
n=Image.open(H+'e2/0108_ochi_nashi_moto.png').convert('RGB').resize((1080,1890),Image.LANCZOS);N=np.array(n.resize((1080,1920),Image.LANCZOS))
A=np.array(o);ga,gn=(cv2.cvtColor(v,cv2.COLOR_RGB2GRAY).astype(np.float32) for v in (A,N))
em=np.full(ga.shape,255,np.uint8);em[1230:1810,180:670]=0;wp=np.eye(2,3,dtype=np.float32)
_,wp=cv2.findTransformECC(ga,gn,wp,cv2.MOTION_AFFINE,(3,200,1e-6),em,5)
N=cv2.warpAffine(N,wp,(1080,1920),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
N=np.array(Image.fromarray(N).filter(ImageFilter.UnsharpMask(1.5,60,2)))
mk=poly(o.size,[(183,1247),(198,1251),(228,1252),(254,1249),(273,1239),(290,1262),(330,1390),(350,1440),(400,1452),(480,1440),(492,1290),(530,1272),(545,1345),(585,1362),(648,1380),(648,1500),(645,1600),(648,1838),(440,1838),(420,1640),(318,1600),(300,1560),(240,1470),(205,1390),(188,1300)],2.)
o.paste(Image.fromarray(N),(0,0),mk)
# 2) セーターに残ったシルエット（ぬけがら）
K=1.85;sx,sy0=252,1428;r=lambda p:[(sx+x*K,sy0+y*K) for x,y in p]
v=np.array(o).astype(int);ok=((v.sum(2)>440)&(v[:,:,0]-v[:,:,2]<78)).astype(np.uint8);ok[:,:120]=0;ok[:,345:]=0;ok[:1235]=0;ok[1640:]=0   # セーターの所だけ（手・ひも・カメラの後ろにかくれる）
ok=cv2.morphologyEx(ok,cv2.MORPH_OPEN,np.ones((3,3)));_,lb=cv2.connectedComponents(ok,connectivity=4);ok=(lb==lb[1400,262]).astype(np.uint8)*255;ok=cv2.morphologyEx(ok,cv2.MORPH_CLOSE,np.ones((5,5)));ok[1380:1570,232:298]=255;SW=Image.fromarray(cv2.GaussianBlur(ok,(0,0),.7))
L=[(-44,-20),(-43,-4),(-38,14),(-28,30),(-17,39),(-16,47)];T=[(x,y) for x,y in E0(0,-22,38,22,200,340)]
q=r([(-46,-22)]+L[1:]+[(-x,y) for x,y in L[:0:-1]]+[(46,-22)]+T[::-1])
hi=[[(0,8),(-8,4),(-18,4),(-27,10),(-34,8),(-29,17),(-18,20),(-7,17),(0,12),(7,17),(18,20),(29,17),(34,8),(27,10),(18,4),(8,4)]]
sm=poly(o.size,q,.7)
for h in hi: sm=ImageChops.subtract(sm,poly(o.size,r(h),.6).point(lambda v:int(v*.8)))
for ex in (-16,16):
    e=Image.new('L',(o.width,o.height),0);ImageDraw.Draw(e).arc((sx+(ex-8)*K,sy0-9*K,sx+(ex+8)*K,sy0+5*K),195,345,fill=255,width=6);sm=ImageChops.subtract(sm,e.filter(ImageFilter.GaussianBlur(.6)).point(lambda v:int(v*.9)))
sm=ImageChops.multiply(sm,SW);sm=np.array(sm).astype(float)/255;a=np.array(o).astype(float);a=a*(1-sm[:,:,None])+(a*np.array([.70,.56,.49]))*sm[:,:,None];o=Image.fromarray(a.clip(0,255).astype('uint8'))
S=4;im=Image.new('L',(300*S,320*S),0);d=ImageDraw.Draw(im);Q=[((x-100)*S,(y-1280)*S) for x,y in q+q[:1]];acc=0
for (xa,ya),(xb,yb) in zip(Q,Q[1:]):
    ln=np.hypot(xb-xa,yb-ya)
    for t in np.arange(0,ln,1.5):
        if ((acc+t)%(15*S))<9*S: x,y=xa+(xb-xa)*t/ln,ya+(yb-ya)*t/ln;d.ellipse((x-1.7*S,y-1.7*S,x+1.7*S,y+1.7*S),fill=255)
    acc+=ln
im=im.resize((300,320),Image.LANCZOS);im=ImageChops.multiply(im,SW.crop((100,1280,400,1600)));o.paste(Image.new('RGB',im.size,(255,250,238)),(100,1280),im)
# 3) 湯のみ（いつもの写真）
C=(1200,4000,2000,4900);c=Image.open(H+'e/0108_shashin_moto.png').convert('RGB').crop(C);s=.60;sy=s*.76
cw,ch=round(800*s),round(900*sy);c2=c.resize((cw,ch),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,90,2))
E=lambda cx,cy,A,B,t0=0,t1=360:[(cx+A*np.cos(np.radians(t)),cy+B*np.sin(np.radians(t))) for t in np.linspace(t0,t1,120)]
body=E(388,276,250,158,180,360)+[(637,300),(634,420),(622,520),(598,610),(560,690),(538,735),(530,770),(500,800),(450,820),(390,827),(330,818),(280,795),(248,765),(240,735),(205,680),(172,600),(150,500),(139,380),(137,300)]
sc=lambda p:[(x*s,y*sy) for x,y in p]
cx,cyb=548,1792;ox,oy=round(cx-388*s),round(cyb-827*sy)
cu=np.array(c2).astype(float)
cm=poly((cw,ch),sc(body),.8);inn=poly((cw,ch),sc(E(388,279,221,131)),1.)
# お茶
tea=Image.open(H+'e2/0108_ochi_moto2.png').convert('RGB')
q=np.array(inn).astype(float)/255;yy,xx=np.mgrid[0:ch,0:cw];wl=poly((cw,ch),sc(E(388,318,206,104)),1.2);q=q*np.array(wl)/255
col=np.array([74,138,34.])*(1+.22*((yy/sy-318)/104)[:,:,None]*-.6)+18*np.exp(-(((xx/s-300)/120)**2+((yy/sy-360)/22)**2))[:,:,None]
cu=cu*(1-q[:,:,None])+col*q[:,:,None]
# 影と貼りつけ
sh=Image.new('L',o.size,0);ImageDraw.Draw(sh).ellipse((cx-70,cyb-52,cx+190,cyb+10),fill=105);sh=sh.filter(ImageFilter.GaussianBlur(9));o.paste(Image.new('RGB',o.size,(120,66,34)),(0,0),sh)
cup=Image.fromarray(cu.clip(0,255).astype('uint8'));o.paste(cup,(ox,oy),cm)
# 4) お風呂のかんじいの顔
B=(800,3500,2400,5100);f=tea.crop(B).resize((1000,1000),Image.LANCZOS);F=np.array(f)[:,:,::-1].copy()
P=[(300,78),(350,66),(430,72),(520,60),(542,98),(556,140),(640,152),(690,178),(696,205),(688,280),(660,380),(620,440),(560,478),(588,520),(600,545),(617,570),(612,582),(560,590),(512,578),(520,545),(325,545),(326,575),(290,588),(222,580),(214,560),(235,530),(245,500),(285,472),(232,430),(185,360),(155,270),(146,200),(165,170),(220,142),(296,134)]
m0=np.array(poly((1000,1000),P,0));ke=np.ones((15,15),np.uint8);gm=np.full(m0.shape,cv2.GC_BGD,np.uint8);gm[cv2.dilate(m0,ke)>128]=cv2.GC_PR_FGD;gm[cv2.erode(m0,ke)>128]=cv2.GC_FGD
cv2.grabCut(F,gm,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
m=((gm==1)|(gm==3)).astype(np.uint8)*255;n,lb,st,_=cv2.connectedComponentsWithStats(m);m=np.where(lb==1+st[1:,4].argmax(),255,0).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)))
m=cv2.GaussianBlur(m,(0,0),1.6);k=.43;sz=(round(1000*k),)*2
bx,by=round(cx-420*k),round(oy+ (279+118)*sy-588*k)
# 器の影をお茶に
bm=Image.fromarray(m).resize(sz,Image.LANCZOS);bi=f.resize(sz,Image.LANCZOS)
o.paste(bi,(bx,by),bm)
# 湯気
st=np.zeros((1920,1080),np.float32)
for x0,ph,am in((cx-95,0,.34),(cx+20,1.7,.30),(cx+105,3.1,.32)):
    for y in range(by-170,by+70):
        t=(y-(by-170))/240;x=x0+22*np.sin(y/34+ph);w=7+13*(1-t);st[y]+=am*np.sin(np.pi*t)**.8*np.exp(-((np.arange(1080)-x)/w)**2)
st=cv2.GaussianBlur(st,(0,0),5).clip(0,.45)[:,:,None];a=np.array(o).astype(float);o=Image.fromarray((a*(1-st)+255*st).clip(0,255).astype('uint8'))
o.save(sys.argv[1])
