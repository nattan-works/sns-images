# おちの絵：moto1（店内・3人・のびた服）＋ moto2（お風呂のかんじいの顔）＋いつもの湯のみ（写真）。python3 ochi.py 出力.png
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/'
o=Image.open(H+'e2/0108_ochi_moto1.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
def poly(size,pts,bl=1.,S=3):
    m=Image.new('L',(size[0]*S,size[1]*S),0);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl))
# 1) えりから出ていた布を、むねの真ん中から出るように：上の部分をセーターの編み目でうめる
Wd,Ht=140,126;tx=np.array(o.crop((45,1656,165,1766)).resize((Wd,Ht),Image.LANCZOS)).astype(float)
ref=np.array(o.crop((178,1420,205,1470))).astype(float).mean((0,1));tx=tx-tx.mean((0,1))+(ref*.55+tx.mean((0,1))*.45)
g=np.linspace(0,1,Wd)[None,:,None];tx=tx*(1+.02*(1-g)-.07*g**2);tx[:22]*=(.84+.16*np.linspace(0,1,22))[:,None,None]
X0,Y0=180,1236;pt=[(188,1242),(200,1247),(228,1248),(254,1245),(271,1237),(276,1262),(284,1300),(297,1340),(300,1349),(282,1343),(258,1341),(232,1346),(216,1356),(209,1345),(197,1300),(191,1262)]
L=o.copy();L.paste(Image.fromarray(tx.clip(0,255).astype('uint8')),(X0,Y0));o.paste(L,(0,0),poly(o.size,pt,1.1))
def line(ps,w,col=(34,20,16)):
    global o
    S=4;b=(150,1200,350,1480);im=Image.new('L',((b[2]-b[0])*S,(b[3]-b[1])*S),0)
    P=np.array(ps,float);t=np.linspace(0,1,len(P));tt=np.linspace(0,1,60);k=min(3,len(P)-1);q=[np.polyval(np.polyfit(t,P[:,i],k),tt) for i in (0,1)]
    d=ImageDraw.Draw(im)
    for i in range(59):
        r=w*S*(.35+.65*np.sin(np.pi*(i+.5)/59));d.line([((q[0][j]-b[0])*S,(q[1][j]-b[1])*S) for j in (i,i+1)],fill=255,width=max(1,int(r)))
        x,y=(q[0][i]-b[0])*S,(q[1][i]-b[1])*S;d.ellipse((x-r/2,y-r/2,x+r/2,y+r/2),fill=255)
    im=im.resize((b[2]-b[0],b[3]-b[1]),Image.LANCZOS);o.paste(Image.new('RGB',im.size,col),b[:2],im)
line([(208,1362),(222,1347),(254,1338),(286,1341),(303,1355)],2.6)
line([(199,1352),(196,1338),(188,1322)],1.8);line([(226,1337),(220,1318),(208,1300)],1.8);line([(262,1330),(262,1310),(256,1290)],1.8);line([(292,1333),(288,1318),(280,1304)],1.6)
# 2) 古い器のまわりを整える
a=np.array(o);a[1466:1560,640:674]=a[1466:1560,676:710];a[1482:1530,428:470]=a[1470:1518,388:430];o=Image.fromarray(a)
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
