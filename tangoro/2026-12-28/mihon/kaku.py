# 「言いながら書く」の素材：字の1画ごとの線、手の切りぬき、書いている1コマ
import re,cv2,numpy as np
L={"W":(150,"M0,-190 L35,0 L75,-130 L115,0 L150,-190"),"e":(92,"M8,-52 L88,-52 C88,-85 70,-102 48,-102 C20,-102 4,-78 4,-50 C4,-20 22,2 50,2 C68,2 82,-6 90,-20"),
"d":(90,"M84,-88 C74,-98 62,-102 48,-102 C20,-102 4,-78 4,-50 C4,-20 20,2 46,2 C66,2 84,-14 84,-40 M84,-200 L84,0"),"n":(86,"M6,-100 L6,0 M6,-62 C14,-90 32,-102 50,-102 C72,-102 82,-88 82,-62 L82,0"),
"s":(80,"M74,-86 C66,-97 54,-102 40,-102 C20,-102 8,-92 8,-76 C8,-58 24,-54 42,-49 C62,-44 76,-38 76,-22 C76,-6 60,2 40,2 C24,2 12,-4 4,-16"),"a":(90,"M84,-88 C74,-98 62,-102 48,-102 C20,-102 4,-78 4,-50 C4,-20 20,2 46,2 C66,2 84,-14 84,-40 M84,-100 L84,0"),
"y":(88,"M4,-100 L44,-4 M84,-100 L34,50 C28,66 18,72 2,70"),"f":(62,"M66,-186 C58,-196 48,-200 40,-198 C26,-195 22,-182 22,-165 L22,0 M0,-100 L56,-100"),"r":(58,"M6,-100 L6,0 M6,-60 C12,-88 30,-104 54,-98"),"i":(14,"M6,-100 L6,0 M6,-150 L7,-146")}
def strokes(ch):
    out=[]
    for c,a in re.findall(r"([MLC])([^MLC]*)",L[ch][1]):
        p=[tuple(map(float,q.split(","))) for q in a.split()]
        if c=="M": out.append([p[0]])
        elif c=="L":
            s=out[-1][-1];n=max(2,int(np.hypot(p[0][0]-s[0],p[0][1]-s[1])/4));out[-1]+=[(s[0]+(p[0][0]-s[0])*i/n,s[1]+(p[0][1]-s[1])*i/n) for i in range(1,n+1)]
        else:
            s=out[-1][-1]
            for i in range(1,17): t=i/16;u=1-t;out[-1].append(tuple(u**3*s[k]+3*u*u*t*p[0][k]+3*u*t*t*p[1][k]+t**3*p[2][k] for k in (0,1)))
    return out
def layout(sylls,x,y,sc,skew=0,gap=26):
    """音ごとの [ (点列, ペンを下ろしているか) ]"""
    R=[];cx=0
    for sy in sylls:
        path=[]
        for ch in sy:
            for st in strokes(ch):
                q=[(x+(cx+a-b*skew)*sc,y+b*sc) for a,b in st]
                if path: path.append(([path[-1][0][-1],q[0]],False))
                path.append((q,True))
            cx+=L[ch][0]+gap
        R.append(path)
    return R
def ease(t): return t*t*(3-2*t)*.35+t*.65
def draw(R,times,t):
    """今までに書いた線と、ペン先の位置"""
    done=[];tip=None
    for path,(a,b) in zip(R,times):
        if t<a and tip is not None:break
        P=ease(min(1,max(0,(t-a)/(b-a))));seg=[]
        for q,dn in path:
            d=sum(np.hypot(q[i+1][0]-q[i][0],q[i+1][1]-q[i][1]) for i in range(len(q)-1));seg.append((q,dn,d*(1 if dn else .45)))
        rest=P*sum(s[2] for s in seg)
        for q,dn,d in seg:
            f=min(1,rest/d) if d else 1;rest-=d;n=f*(len(q)-1);k=int(n);pts=list(q[:k+1])
            if k<len(q)-1: r=n-k;pts.append((q[k][0]+(q[k+1][0]-q[k][0])*r,q[k][1]+(q[k+1][1]-q[k][1])*r))
            if dn: done.append(pts)
            tip=pts[-1]
            if rest<=0:break
        if t<b:break
    return done,tip
def ink(im,done,col,w,noise=0):
    m=np.zeros(im.shape[:2],"uint8")
    for p in done: cv2.polylines(m,[np.int32(np.array(p)*8)],False,255,w,cv2.LINE_AA,3)
    a=m.astype("float32")/255
    if noise: a*=1-noise*NO[:im.shape[0],:im.shape[1]]
    return (im*(1-a[...,None])+np.array(col[::-1],"float32")*a[...,None]).astype("uint8")
rng=np.random.RandomState(3);NO=cv2.GaussianBlur(rng.rand(1920,1080).astype("float32"),(0,0),1.2);NO=np.clip((NO-NO.mean())/NO.std()*.35+.3,0,1)
def cut(f,crest=False):
    a=cv2.imread(f);h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);k=((h[...,0]>155)&(h[...,0]<176)&(h[...,1]>130)&(h[...,2]>120)).astype("uint8")
    n,l,s,_=cv2.connectedComponentsWithStats(k);bg=np.isin(l,[i for i in range(1,n) if s[i][4]>400]).astype("uint8")
    if crest: # 紋（＋に見える）を消す
        z=a[600:860,900:1024];g=((z.min(axis=2)>110)).astype("uint8");z[:]=cv2.inpaint(z,cv2.dilate(g,np.ones((9,9),"uint8")),7,cv2.INPAINT_TELEA)
    fg=1-cv2.dilate(bg,np.ones((3,3),"uint8"));al=cv2.GaussianBlur(fg.astype("float32"),(0,0),.8)
    e=cv2.inpaint(a,cv2.dilate(1-fg,np.ones((3,3),"uint8"))*(cv2.dilate(fg,np.ones((9,9),"uint8"))),4,cv2.INPAINT_TELEA)
    return np.dstack([e,(al*255).astype("uint8")])
def put(im,sp,tip,at,sc):
    M=np.float32([[sc,0,at[0]-tip[0]*sc],[0,sc,at[1]-tip[1]*sc]]);w=cv2.warpAffine(sp,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    sh=cv2.GaussianBlur(cv2.warpAffine(w[...,3],np.float32([[1,0,14],[0,1,20]]),(im.shape[1],im.shape[0])),(0,0),14).astype("float32")/255*.28
    b=im.astype("float32")*(1-sh[...,None]);a=w[...,3:].astype("float32")/255;return (b*(1-a)+w[...,:3]*a).astype("uint8")
def bgfit(f,dy=165,fl=False):
    q=cv2.imread(f);m=cv2.resize(q[:,::-1] if fl else q,(1080,1890),interpolation=cv2.INTER_CUBIC);o=np.zeros((1920,1080,3),"uint8");o[:dy]=cv2.GaussianBlur(m[:dy][::-1],(0,0),26);o[dy:]=m[:1920-dy];return o
PE=cut("p4.png",True);PE=cv2.copyMakeBorder(PE,0,900,0,500,cv2.BORDER_REPLICATE)
B1=bgfit("s2.png");B3=bgfit("p3.png")
# 12/31：黒板を向いて書く絵(t1b)、ふり向いた絵(t2)、とび上がるほーちゃん(t3)
def cut2(f):
    a=cv2.imread(f);k=(np.abs(a.astype(int)-np.median(a[5:60,5:60].reshape(-1,3),axis=0)).max(axis=2)<46).astype("uint8")
    n,l,s,_=cv2.connectedComponentsWithStats(k);bg=np.isin(l,[i for i in range(1,n) if s[i][4]>250]).astype("uint8");fg=1-cv2.dilate(bg,np.ones((3,3),"uint8"))
    n,l,s,_=cv2.connectedComponentsWithStats(fg);fg=np.isin(l,[i for i in range(1,n) if s[i][4]>300]).astype("uint8")
    e=cv2.inpaint(a,cv2.dilate(1-fg,np.ones((5,5),"uint8"))*cv2.dilate(fg,np.ones((9,9),"uint8")),4,cv2.INPAINT_TELEA);return np.dstack([e,(cv2.GaussianBlur(fg.astype("float32"),(0,0),.8)*255).astype("uint8")])
TB,TF,OW=cut2("t1b.png"),cut2("t2.png"),cut2("t3.png");PAD=300;TIP=(897,118+PAD);SC=.8;UP=104
cv2.ellipse(TB,(642,489),(14,17),20,0,360,(62,178,222,255),-1,cv2.LINE_AA)
am=np.zeros(TB.shape[:2],"uint8");cv2.fillPoly(am,[np.int32([(900,95),(850,160),(770,288),(700,390),(699,480),(674,512),(692,535),(714,546),(690,562),(655,577),(640,610),(658,690),(672,708),(745,645),(870,545),(875,400),(915,240),(925,95)])],1);bd=cv2.dilate(am,np.ones((25,25),"uint8"))-cv2.erode(am,np.ones((25,25),"uint8"));bd[:292]=0;bd[556:]=0;bd[:,740:]=0;nv=(TB[...,0].astype(int)>=TB[...,2].astype(int)-4).astype("uint8");am=np.where(bd==1,nv,am);am=cv2.medianBlur(am.astype("uint8"),5);am[:532,703:]=1;am[:640,745:]=1;am=am.astype("float32")[...,None]
TC=TB.copy();mm=np.zeros(TB.shape[:2],"uint8");cv2.fillPoly(mm,[np.int32([(640,398),(698,398),(698,470),(672,504),(638,500)])],1);kk=cv2.GaussianBlur(mm.astype("float32"),(0,0),2)[...,None];kk=kk*(TB[...,3:]/255.);TC[...,:3]=(TC[...,:3]*(1-kk)+np.median(TB[345:372,650:675,:3].reshape(-1,3),axis=0)*kk).astype("uint8");cv2.ellipse(TC,(680,434),(13,7),0,0,360,(28,30,96,255),-1,cv2.LINE_AA)
TB,TC=[cv2.copyMakeBorder(q,PAD,0,0,0,cv2.BORDER_CONSTANT,value=(60,200,235,0)) for q in (TB,TC)];am=cv2.copyMakeBorder(am,PAD,0,0,0,cv2.BORDER_CONSTANT)[...,None]
yy,xx=np.mgrid[0:1024+PAD,0:1024].astype("float32");wy=np.clip((690+PAD-yy)/420,0,1);wy=wy*wy*(3-2*wy)
# 袖の、顔にかくれていた所を描き足す
AR=(TB*am).astype("uint8");nc=[int(v) for v in np.median(TB[PAD+400:PAD+470,712:735,:3].reshape(-1,3),axis=0)];ed=np.int32([(772,290),(728,346),(690,400),(664,460),(648,520),(640,590)])+[0,PAD]
fl=np.zeros(AR.shape[:2],"uint8");cv2.fillPoly(fl,[np.vstack([ed,np.int32([(700,650),(760,520),(790,330)])+[0,PAD]])],255,cv2.LINE_AA);k=(AR[...,3:]/255.)*cv2.erode(AR[...,3],np.ones((5,5),"uint8"))[...,None]/255.;base=np.zeros_like(AR);base[...,:3]=nc;base[...,3]=fl;cv2.polylines(base,[ed],False,(38,24,20,255),5,cv2.LINE_AA)
in_=(cv2.dilate(fl,np.ones((7,7),"uint8"))>0)[...,None];AR=np.where(in_,(base*(1-k)+AR*k).astype("uint8"),AR)
def over(im,sp,x,y,sx,sy=None):
    sy=sy or sx;M=np.float32([[sx,0,x],[0,sy,y]]);p=sp.astype("float32");p[...,:3]*=p[...,3:]/255;w=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_AREA);return im*(1-w[...,3:]/255)+w[...,:3]
R1=layout(["Wed","nes","day"],405,1112,.465,.10);T1=[(0,.46),(.54,.97),(1.05,1.5)];OWL,TURN=1.5,1.86
R3=layout(["fri","end"],215,1206,1.22,.06);T3=[(0,.68),(.8,1.45)]
def bx(t): return X0+(X1-X0)*min(1,t/T1[-1][1])
# 腕はのばさない。体を少しうしろへかたむけて手を上げ、高い字は背のびで届かせる（体が上下に動く）
ROT=np.deg2rad(10);RC,RS=np.cos(ROT),np.sin(ROT);DROP=16
TB,TC,AR=[cv2.copyMakeBorder(q,0,420,0,0,cv2.BORDER_REPLICATE) for q in (TB,TC,AR)];am=cv2.copyMakeBorder(am[...,0],0,420,0,0,cv2.BORDER_CONSTANT)[...,None]
AR[1024+PAD:]=0;yy,xx=np.mgrid[0:TB.shape[0],0:1024].astype("float32");wy=np.clip((690+PAD-yy)/420,0,1);wy=wy*wy*(3-2*wy)
def ovm(im,sp,M):
    p=sp.astype("float32");p[...,:3]*=p[...,3:]/255;w=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_AREA);return im*(1-w[...,3:]/255)+w[...,:3]
def tipy(t): return draw(R1,T1,min(max(t,0),T1[-1][1]))[1][1]
def by(t):
    k=np.linspace(-.2,.2,17);g=np.exp(-(k/.09)**2/2);return min(float(sum(a*tipy(t+b) for a,b in zip(g,k))/g.sum())+DROP,tipy(t)+26) # うでがのびるのは最大26px
def koku(t):
    d,tip=draw(R1,T1,t);im=ink(B1,d,(246,246,236),12,.5).astype("float32");x=bx(t)
    if t<TURN:
        y=by(t);sp=TB if any(a<=t<a+.32 for a,_ in T1) else TC;ux,uy=(tip[0]-x)/SC,(tip[1]-y)/SC;dx,dy=RC*ux-RS*uy,RS*ux+RC*uy
        A=SC*np.float32([[RC,RS],[-RS,RC]]);o=np.array([x,y])-A@np.array(TIP);M=np.float32(np.hstack([A,o[:,None]]))
        arm=cv2.remap(AR,(xx-wy*dx).astype("float32"),np.minimum(yy-wy*dy,1023+PAD).astype("float32"),cv2.INTER_LINEAR);lo=(TB*am).astype("uint8");lo[:470+PAD]=0;lo[:,722:]=0
        for q in (lo,arm,(sp*(1-am)).astype("uint8")): im=ovm(im,q,M)
    else:
        u=t-TURN;q=1+.07*np.exp(-u*9)*np.cos(u*26);sy=.8*q;sx=.8/q;im=over(im,TF,725-540*sx,1934-1024*sy,sx,sy)
    if t>=OWL:
        u=t-OWL;y=1512+420*max(0,1-u/.13)-70*np.sin(np.pi*min(1,max(0,(u-.1)/.38)));im=over(im,OW,-6,y,.43)
    return np.clip(im,0,255).astype("uint8")
X0=draw(R1,T1,0)[1][0]+6;X1=draw(R1,T1,9)[1][0]+28
def kao(t): return bx(t)-215 if t<TURN else 640 # ふきだしの先（頭の上）
def kami(t):
    d,tip=draw(R3,T3,t);return put(ink(B3,d,(52,52,62),15,.25),PE,(318,735),tip,1.3)
if __name__=="__main__":
    cv2.imwrite("kk.png",np.hstack([cv2.resize(x,(480,853)) for x in (koku(0),koku(.42),koku(.8),koku(1.48),koku(1.7),koku(2.3))]))
