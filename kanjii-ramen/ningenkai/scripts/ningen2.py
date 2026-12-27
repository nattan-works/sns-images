# 実写の動画で、前のかんじいたちを「人間界の3人」に入れかえる。服の顔が動く（ピョン吉のように飛び出す）
import cv2,numpy as np,subprocess,math,sys
from scipy import ndimage as nd
W,H,F=1080,1920,30
A=cv2.imread('sa.png',-1);B=cv2.imread('sb.png',-1);C=cv2.imread('sc.png',-1)
def cut(img,box):
    x0,y0,x1,y1=box;s=img[y0:y1,x0:x1].copy();l,c=nd.label(s[:,:,3]>30)
    k=1+np.argmax([ (l==i+1).sum() for i in range(c)]);s[:,:,3]=np.where(nd.binary_dilation(l==k,iterations=2),s[:,:,3],0);return s
def bowl(img,box):  # 服の器だけ切り抜く
    x0,y0,x1,y1=box;p=26;r=img[y0-p:y1+p,x0-p:x1+p,:3].copy();m=np.full(r.shape[:2],cv2.GC_PR_BGD,np.uint8)
    h,w=r.shape[:2];m[:p-6]=m[-p+6:]=cv2.GC_BGD;m[:,:p-6]=cv2.GC_BGD;m[:,-p+6:]=cv2.GC_BGD
    hs=cv2.cvtColor(r,cv2.COLOR_BGR2HSV);red=((hs[:,:,0]<6)|(hs[:,:,0]>172))&(hs[:,:,1]>150)&(hs[:,:,2]>90)
    m[red]=cv2.GC_FGD;yy,xx=np.mgrid[:h,:w]
    m[(yy>h*.30)&(yy<h*.80)&(abs(xx-w/2)<(w/2-p)*(1-.55*np.clip((yy/h-.45)/.4,0,1)))]=cv2.GC_FGD
    m[(yy>p+8)&(yy<h*.4)&(abs(xx-w/2)<w*.30)&(m!=cv2.GC_FGD)]=cv2.GC_PR_FGD
    cv2.grabCut(r,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    a=((m==1)|(m==3));l,c=nd.label(a);a=l==(1+np.argmax([(l==i+1).sum() for i in range(c)]));a=nd.binary_fill_holes(a)
    a=nd.binary_opening(a,iterations=2)
    o=cv2.copyMakeBorder(np.dstack([r,(a*255).astype(np.uint8)]),14,14,14,14,cv2.BORDER_CONSTANT)
    d=cv2.dilate(o[:,:,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)));d=cv2.GaussianBlur(d,(0,0),1.2)  # 白ふち
    al=cv2.GaussianBlur(o[:,:,3],(0,0),1)[:,:,None]/255.
    return np.dstack([(255*(1-al)+o[:,:,:3]*al).astype(np.uint8),d]),(x0-p-14,y0-p-14)
# 体: (絵, 手の範囲, 手首)  座標は切り抜きの中
BX=dict(k=(803,68,1664,1694),g=(192,470,730,1695),r=(1633,499,2209,1701),soggy=(201,81,930,1687),wallet=(1233,71,2219,1689),peace=(238,68,1039,1694),watch=(1325,70,2095,1694))
SRCI=dict(soggy=B,wallet=B,peace=C,watch=C)
SP={n:cut(SRCI.get(n,A),b) for n,b in BX.items()}
HAND=dict(k=((1425,60,1670,322),(1553,325)),g=((590,795,735,938),(622,940)),r=((2050,800,2212,946),(2098,948)))
BW=dict(k=(1015,682,1322,982),soggy=(414,695,712,1010),wallet=(1614,685,1915,982),peace=(508,690,808,984),watch=(1544,690,1844,984))
BOWL={}
W0=C.copy();W0[640:1034,1036+458:1036+858]=C[640:1034,458:858]   # 手で隠れた器を、左の絵の器で直し、
for (x0,y0,x1,y1) in [(552,792,772,868)]:                        # 目だけ「待ちくたびれた目」にする
    p=W0[y0:y1,x0+1036:x1+1036,:3].astype(np.float32);q=C[y0:y1,x0+1036:x1+1036,:3].astype(np.float32)
    m=np.zeros(p.shape[:2],np.uint8);m[8:-8,8:-8]=255;m=cv2.GaussianBlur(m,(0,0),4)[:,:,None]/255.;W0[y0:y1,x0+1036:x1+1036,:3]=(p*(1-m)+q*m).astype(np.uint8)
for n,b in BW.items():
    s,o=bowl(W0 if n=='watch' else SRCI.get(n,A),b);BOWL[n]=(s,o[0]-BX[n][0],o[1]-BX[n][1])
PL={}
for n,(q,x,y) in BOWL.items():      # 器をぬいた、無地のセーター（顔が飛び出したとき用）
    f=SP[n].copy();h,w=q.shape[:2];m=cv2.dilate((q[:,:,3]>120).astype(np.uint8)*255,np.ones((1,1),np.uint8));r=f[y:y+h,x:x+w]
    if n=='watch':m[int(h*.52):,int(w*.52):]=0
    hv=cv2.cvtColor(r[:,:,:3],cv2.COLOR_BGR2HSV);sw=(hv[:,:,1]<75)&(hv[:,:,2]>195)&(m==0)&(f[y:y+h,x:x+w,3]>250)
    c0=np.median(r[:,:,:3][sw],0);g=np.zeros((h,w,3),np.float32)+c0   # まわりのセーターの色
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.2)[:,:,None]/255.
    yy,xx=np.mgrid[:h,:w];kn=(np.abs((yy+np.abs((xx%14)-7)*.9)%12-6)-3)[:,:,None]*2.2   # 編み目
    r[:,:,:3]=np.clip(r[:,:,:3]*(1-a)+(g+kn)*a,0,255);PL[n]=f
def pm(s):
    s=s.astype(np.float32);s[:,:,:3]*=s[:,:,3:]/255.;return s
PAD=160
def body(n,t,ph=0,pop=1.,rot=0,dy=0):
    up=n in BOWL and (pop>1.001 or abs(rot)>.1 or dy)
    s=cv2.copyMakeBorder(pm(PL[n] if up else SP[n]),PAD,20,PAD,PAD,cv2.BORDER_CONSTANT)
    if n in HAND:
        (x0,y0,x1,y1),(px,py)=HAND[n];ox,oy=BX[n][0]-PAD,BX[n][1]-PAD
        a,b,c,d=max(0,x0-ox),max(0,y0-oy),x1-ox,y1-oy;L=np.zeros_like(s);L[b:d,a:c]=s[b:d,a:c];s[b:d,a:c]=0
        r=cv2.warpAffine(L,cv2.getRotationMatrix2D((px-ox,py-oy),14*math.sin(2*math.pi*(1.9*t+ph)),1),(s.shape[1],s.shape[0]))
        s=r+s*(1-r[:,:,3:]/255.)
    if n in BOWL and (pop>1.001 or abs(rot)>.1 or dy):
        b,x,y=BOWL[n];b=pm(b);h,w=b.shape[:2];M=cv2.getRotationMatrix2D((w/2,h*.45),rot,pop);M[:,2]+=(x+PAD,y+PAD+dy)
        r=cv2.warpAffine(b,M,(s.shape[1],s.shape[0]),flags=cv2.INTER_LINEAR);s=r+s*(1-r[:,:,3:]/255.)
    return s
def put(fr,s,X,Y,hh,al=1.):
    k=hh/(s.shape[0]-PAD-20);s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=s.shape[:2]
    x=int(round(X-w/2));y=int(round(Y-h+20*k));a,b,c,d=max(0,-x),max(0,-y),min(w,W-x),min(h,H-y)
    if c<=a or d<=b:return
    s=s[b:d,a:c]*al;R=fr[y+b:y+d,x+a:x+c];R[:]=np.clip(R*(1-s[:,:,3:]/255.)+s[:,:,:3],0,255).astype(np.uint8)
def shade(fr,X,Y,w,al=1.):
    x0,x1,y0,y1=max(0,int(X-w)),min(W,int(X+w)),max(0,int(Y-w*.3)),min(H,int(Y+w*.3))
    if x1<=x0 or y1<=y0:return
    R=fr[y0:y1,x0:x1];m=np.zeros(R.shape[:2],np.uint8);cv2.ellipse(m,(int(X-x0),int(Y-y0)),(int(w*.75),int(w*.13)),0,0,360,120,-1)
    m=cv2.GaussianBlur(m,(0,0),max(1,w*.05))[:,:,None]/255.*al;R[:]=(R*(1-m)).astype(np.uint8)
def clean(fr,boxes):
    if not boxes:return
    x0=max(0,min(b[0] for b in boxes)-30);y0=max(0,min(b[1] for b in boxes)-30);x1=min(W,max(b[2] for b in boxes)+30);y1=min(H,max(b[3] for b in boxes)+30)
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));R=fr[y0:y1,x0:x1];m=np.zeros(R.shape[:2],np.uint8)
    for b in boxes:cv2.rectangle(m,(int(b[0]-x0),int(b[1]-y0)),(int(b[2]-x0),int(b[3]-y0)),255,-1)
    q=.5;s=cv2.inpaint(cv2.resize(R,None,fx=q,fy=q,interpolation=cv2.INTER_AREA),cv2.resize(m,None,fx=q,fy=q,interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA)
    s=cv2.resize(s,(R.shape[1],R.shape[0]),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(m,(0,0),2)[:,:,None]/255.;R[:]=(R*(1-a)+s*a).astype(np.uint8)
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def jump(u,d=.55):   # 服の顔が飛び出してもどる 0→1→0
    return math.sin(math.pi*min(1,max(0,u/d)))**.7 if 0<u<d else 0

def pyon(t,starts,amp=.55,leap=0):   # 大きさ, かたむき, 上に飛ぶ高さ(画面のpx)
    j=max([jump(t-s,.62) for s in starts]+[0]);return 1+amp*j,(8*math.sin(22*t) if j>0 else 0),leap*j
class Lay:
    def __init__(s):s.a=np.zeros((H,W,4),np.float32)
    def add(s,n,t,X,top,hh,pop=(1,0,0),al=1.,ph=0,occ=None,hop=.012):
        k=hh/SP[n].shape[0];sp=body(n,t,ph,pop[0],pop[1],-pop[2]/k) if n in BOWL else body(n,t,ph)
        Y=top+hh-abs(math.sin(2*math.pi*(.95*t+ph)))*hh*hop
        q=cv2.resize(sp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=q.shape[:2]
        x=int(round(X-w/2));y=int(round(Y-h+20*k));a,b,c,d=max(0,-x),max(0,-y),min(w,W-x),min(h,H-y)
        if c<=a or d<=b:return
        q=q[b:d,a:c]*al
        if occ is not None:q=q*(1-occ[y+b:y+d,x+a:x+c,None])
        R=s.a[y+b:y+d,x+a:x+c];R[:]=R*(1-q[:,:,3:]/255.)+q
    def onto(s,fr,ovs):
        al=s.a[:,:,3:]/255.;ys=np.where(s.a[:,:,3].any(1))[0]
        if not len(ys):return fr
        y0,y1=ys[0],ys[-1]+1;al=al[y0:y1];base=fr[y0:y1].astype(np.float32);top=base*(1-al)+s.a[y0:y1,:,:3]
        for o,f in ovs:                      # 文字は、かんじいたちの手前に
            v=OV[o][y0:y1];m=v[:,:,3:]*f/255.;top=top*(1-m*al)+v[:,:,:3]*m*al
        fr=fr.copy();fr[y0:y1]=np.clip(top,0,255).astype(np.uint8);return fr
import glob
OV={f[3:-4]:cv2.imread(f,-1).astype(np.float32) for f in glob.glob('ov/*.png')}
def paste_box(fr,src,boxes,sg=3):
    m=np.zeros((H,W),np.uint8)
    for a,b,c,d in boxes:cv2.rectangle(m,(int(a),int(b)),(int(c),int(d)),255,-1)
    a=cv2.GaussianBlur(m,(0,0),sg)[:,:,None]/255.;return (fr*(1-a)+src*a).astype(np.uint8)
exec(open(sys.argv[1]).read())
chk=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
cap=cv2.VideoCapture(SRC);i=0;shots=[]
if not chk: ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -i {SRC} -map 0:v -map 1:a -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE)
want=set(int(x*F) for x in chk) if chk else None
while True:
    ok,fr=cap.read()
    if not ok:break
    if chk is None or i in want:
        fr=edit(fr,i/F)
        if chk:shots.append(cv2.resize(fr,(360,640),interpolation=cv2.INTER_AREA))
        else:ff.stdin.write(fr.tobytes())
    i+=1
if chk:cv2.imwrite(OUT+'.jpg',np.vstack([np.hstack(shots[k:k+5]+[np.zeros_like(shots[0])]*(5-len(shots[k:k+5]))) for k in range(0,len(shots),5)]))
else:ff.stdin.close();ff.wait()
print('done',i)
