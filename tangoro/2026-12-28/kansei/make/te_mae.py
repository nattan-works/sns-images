# t1b.png（黒板を向いて書く絵）の右腕を、顔と髪の手前に塗り直す → t4a.png（口をあけた）・t4b.png（口を小さく）
import cv2,numpy as np
src=cv2.imread("t1b.png")
def spline(P,n=400):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n//(len(P)-1),endpoint=False):
            a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def arm(im,sm=None):
    ed=spline([(764,304),(738,332),(712,368),(692,415),(676,468),(661,520),(650,566),(646,606)]);H,W=im.shape[:2]
    xs=np.full(H,-1.);
    for x,y in ed: xs[int(round(y))]=x
    ys=np.where(xs>=0)[0];xs[ys[0]:ys[-1]+1]=np.interp(np.arange(ys[0],ys[-1]+1),ys,xs[ys])
    # 袖の色：もとの絵の、紺の所が始まる位置を行ごとに見つけ、そこの色で左をうめる
    y0,y1=ys[0],ys[-1]+1;r=np.zeros((y1-y0,3),"float32");st=np.zeros(y1-y0);navy=(src.max(axis=2)<105)&(src[...,0].astype(int)>=src[...,2].astype(int)+6)
    for i in range(y1-y0-1,-1,-1):
        y=y0+i;x=int(xs[y])
        while not navy[y,x:x+14].all() and x<xs[y]+75: x+=1
        if x>=xs[y]+75: st[i]=xs[y]+3;r[i]=r[i+1];continue
        x=max(x,int(xs[y])+2);st[i]=x+3;r[i]=np.median(src[y,x+4:x+14],axis=0)
    st=np.maximum(st,cv2.GaussianBlur(st.reshape(-1,1),(1,21),sigmaX=1,sigmaY=5).ravel());r=cv2.GaussianBlur(r.reshape(-1,1,3),(1,61),sigmaX=1,sigmaY=12).reshape(-1,3);o=im.astype("float32")
    for i,y in enumerate(range(y0,y1)):
        a=int(np.floor(xs[y]));n=6 if y<318 else 14;x=np.arange(a,int(st[i])+n);k=np.clip((st[i]+n-x)/n,0,1)[:,None];e=o[y,x];e[x>=st[i]]=src[y,x[x>=st[i]]];o[y,x]=e*(1-k)+r[i]*k
    o=np.clip(o,0,255).astype("uint8")
    # 手前の線と、顔に落ちる影
    if sm is not None: M=(np.arange(W)[None]<np.where(xs>=0,xs,0)[:,None])[...,None];o=np.where(M,sm,o).astype('uint8')
    big=cv2.resize(o,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);cv2.polylines(big,[np.int32(ed*4)],False,(30,24,22),22,cv2.LINE_AA)
    return cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
def white(im): # 髪のすき間の白い点を、まわりの色でうめる
    m=np.zeros(im.shape[:2],"uint8");cv2.fillPoly(m,[np.int32([(628,474),(641,471),(648,486),(659,496),(684,499),(684,540),(640,524),(628,500)])],255);c=np.float32([70,150,205]);k=cv2.GaussianBlur(m.astype("float32")/255,(0,0),1.5)[...,None];h=(src[...,2]>src[...,0].astype(int)+60)&(src[...,1]>120)&(np.arange(1024)[:,None]>500);k=k*(1-h[...,None]);o=(im*(1-k)+c*k).astype("uint8");return o
def wing(o): # 羽は腕より手前
    hv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV);g=((hv[...,1]<70)&(hv[...,2]>150)).astype("uint8");m=np.zeros_like(g);cv2.fillPoly(m,[np.int32([(505,520),(600,515),(650,545),(668,560),(660,600),(640,660),(590,700),(505,680)])],1);g&=m
    g=cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((11,11),"uint8")),np.ones((9,9),"uint8"));k=cv2.GaussianBlur(g.astype("float32"),(0,0),.8)[...,None];return (o*(1-k)+src*k).astype("uint8")
base=white(src);cv2.imwrite("t4a.png",wing(arm(src,base)))
m=np.zeros(src.shape[:2],"uint8");cv2.fillPoly(m,[np.int32([(652,388),(700,386),(716,410),(716,520),(664,522),(640,505),(632,470),(634,430)])],1)
sk=np.median(src[350:372,655:680].reshape(-1,3),axis=0);k=cv2.GaussianBlur(m.astype("float32"),(0,0),2.5)[...,None];hv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV)
sm=(base*(1-k)+sk*k).astype("uint8");cv2.ellipse(sm,(684,424),(15,9),0,0,360,(24,28,60),-1,cv2.LINE_AA);cv2.ellipse(sm,(684,424),(12,6),0,0,360,(38,34,120),-1,cv2.LINE_AA)
cv2.imwrite("t4b.png",wing(arm(src,sm)))
