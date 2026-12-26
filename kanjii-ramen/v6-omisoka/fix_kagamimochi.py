# 鏡もちが浮いて見えたので、細い台を消し、たんすの上（テレビの横）に載せ直す。クレジットなし
import cv2, numpy as np, sys
src=cv2.imread(sys.argv[1]); out=src.copy().astype(np.float32); H,W=src.shape[:2]
rng=np.random.default_rng(1)
def c(pts): return (np.array(pts,np.float32)/2+[0,1180])   # 拡大図の座標→元の座標
def poly(pts,ss=1):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(c(pts)*16).astype(np.int32)],255,cv2.LINE_AA,4); return m
# --- 切り抜き ---
tv=poly([(20,99),(36,94),(545,133),(551,140),(551,524),(545,530),(354,545),(354,558),(470,564),(474,580),(196,599),(132,585),(132,575),(240,568),(240,549),(36,562),(20,554)])
rough=poly([(545,322),(590,322),(588,285),(625,250),(625,200),(680,178),(675,130),(712,90),(790,92),(790,115),(765,140),(765,178),(812,205),(812,248),(850,275),(850,322),(902,325),(902,372),(856,374),(856,514),(700,520),(587,512),(587,372),(548,372)])
gc=np.where(rough>127,cv2.GC_PR_FGD,cv2.GC_BGD).astype(np.uint8)
gc[cv2.erode(rough,np.ones((7,7)))>127]=cv2.GC_FGD
x0,y0,x1,y1=250,1200,470,1460
sub=gc[y0:y1,x0:x1].copy()
cv2.grabCut(src[y0:y1,x0:x1],sub,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
mo=np.zeros((H,W),np.uint8); mo[y0:y1,x0:x1]=np.where((sub==1)|(sub==3),255,0)
mo=cv2.GaussianBlur(cv2.morphologyEx(mo,cv2.MORPH_OPEN,np.ones((3,3))),(3,3),0)
mo=np.minimum(mo,rough)
# --- 後ろの壁・柱・床をもどす ---
wallrow=cv2.GaussianBlur(src[1180:1214,:412].astype(np.float32).mean(0,keepdims=True),(41,1),0)
back=np.interp(np.arange(412),[0,250,280,360,411],[1471,1459,1458,1467,1606])
for x in range(0,408):
    lim=int(back[x]) if x<361 else 1606
    out[1214:lim,x]=wallrow[0,x]+rng.normal(0,1.2,(lim-1214,1))
w=np.linspace(0,1,84)[:,None,None]; out[1130:1214,:408]=out[1130:1214,:408]*(1-w)+wallrow[0,:408][None]*w
clean=src[1106:1235,408:446].astype(np.float32); n=1606-1235
t=np.concatenate([clean[::-1],clean,clean[::-1]])[:n]; out[1235:1606,408:446]=t
hd=out[1310:1356,456:461].copy()
fl=np.repeat(cv2.GaussianBlur(src[1632:1644,366:400].astype(np.float32).mean(1,keepdims=True),(1,5),0),38,1)
out[1235:1460,445:461]=np.median(src[1235:1300,452:461].astype(np.float32),(0,1))[None,None]+rng.normal(0,1.2,(225,16,1)); out[1310:1356,456:461]=hd; out[1235:1460,445:447]=out[1235:1460,445:447]*.5+out[1235:1460,443:444]*.5
for x in range(361,448):
    out[1606:1609,x]=[60,95,140]
    out[1609:1634,x]=np.concatenate([fl[::-1],fl,fl[::-1]])[:25,(x-361)%38 if (x-361)//38%2==0 else 37-(x-361)%38]
    if x>=404: out[1634:1640,x]=fl[-1,20]
fc=np.median(src[1641:1646,364:380].astype(np.float32),(0,1))
for y in range(1609,1642):
    xe=448 if y<1636 else 430
    out[y,361:xe]=fc+(np.sin(y*.9)*3+np.sin(y*.37)*3)
out[1600:1640,361:448]=cv2.GaussianBlur(out[1600:1640,361:448],(5,3),0)
tv_d=cv2.dilate(tv,np.ones((13,13)))
u=np.clip(out,0,255).astype(np.uint8)
m=np.zeros((H,W),np.uint8); m[1455:1484,60:245]=tv_d[1455:1484,60:245]
for x in range(60,245): m[:int(back[x])+1,x]=0
out=u.astype(np.float32); top=np.median(src[1463:1474,246:300].astype(np.float32),(0,1))
yy,xx=np.where(m>0); out[yy,xx]=top+(np.sin(yy*1.9+xx*.02)*3+rng.normal(0,1,len(yy)))[:,None]
sm=cv2.GaussianBlur(out,(31,1),0); q=np.zeros((H,W),np.float32); q[1450:1484,45:250]=cv2.dilate(m,np.ones((9,9)))[1450:1484,45:250]/255.
q=cv2.GaussianBlur(q,(5,1),0)[...,None]; out=out*(1-q)+sm*q
# たんす・キラキラは元の絵を上に重ねる
tan=poly([(0,590),(480,560),(560,558),(719,574),(719,945),(0,1100)]); keep=np.where((tan>127)&(q[...,0]<.02),1.,0.)
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); core=np.zeros((H,W),np.uint8)
for a,b,cc,d in [(462,1385,522,1470),(428,1466,488,1540),(433,1564,484,1624)]:
    core[a and b:d,a:cc]=np.where((hsv[b:d,a:cc,1]>150)&(hsv[b:d,a:cc,2]>235),255,0)
core=cv2.morphologyEx(core,cv2.MORPH_CLOSE,np.ones((15,15)))
dist=cv2.distanceTransform(255-core,cv2.DIST_L2,5); star=np.clip((9-dist)/6,0,1); star[:, :425]=0
glow=np.clip((13-dist)/10,0,1)*.6; glow[:,:415]=0; glow[:,520:]=0
z=np.zeros((H,W)); z[1470:1640,415:446]=glow[1470:1640,415:446]; out=out*(1-z[...,None])+255*z[...,None]
a=np.maximum(keep,star)[...,None]; out=out*(1-a)+src*a
# --- 載せ直す ---
def put(mask,s,frm,to,shadow=None):
    global out
    M=np.float32([[s,0,to[0]-s*frm[0]],[0,s,to[1]-s*frm[1]]])
    f=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_CUBIC); al=cv2.warpAffine(mask,M,(W,H))/255.
    if shadow:
        sh=cv2.GaussianBlur(np.roll(al,shadow,(1,0)).astype(np.float32),(0,0),6)*.16; sh[1475:]*=.0
        out*= (1-sh[...,None])
    out=out*(1-al[...,None])+f*al[...,None]
def contact(cx,cy,rx,ry,k):
    global out
    s=np.zeros((H,W),np.float32); cv2.ellipse(s,(int(cx),int(cy)),(int(rx),int(ry)),-2,0,360,1,-1); s=cv2.GaussianBlur(s,(0,0),2)*k; out*=1-s[...,None]
put(tv,.74,c([(300,599)])[0],c([(212,600)])[0],(5,3))
b=c([(566,577)])[0]; contact(b[0],b[1]-1,56,3,.5)
put(mo,.82,c([(720,516)])[0],b,(5,3))
cv2.imwrite(sys.argv[2],np.clip(out,0,255).astype(np.uint8))
