"""Tokyo Walk 2本：完成動画の前のかんじいたちを消し、人間界の3人を白ふちで置く。
使い方: python make.py h|f [確かめるコマ番号,...]   音・文字・写真・長さは元の動画のまま"""
import cv2,numpy as np,subprocess,sys,math
V=sys.argv[1];only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
SRC='/home/claude/sns-images/kanjii-ramen/tokyo-walk/'+{'h':'02-hachiko/TokyoWalk_02_hachiko_v8.mp4','f':'02-fuji/TokyoWalk_03_fuji_v6_jp.mp4'}[V]
OUT={'h':'TokyoWalk_02_hachiko_v9_ningenkai.mp4','f':'TokyoWalk_03_fuji_v7_ningenkai.mp4'}[V]
W,H,FPS,N=1080,1920,30,630;b=21/32
rd=lambda i:cv2.imread(f'old/{V}/{i+1:04d}.jpg')
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def A(s,x,y):return np.array([[s,0,x],[0,s,y],[0,0,1]],float)
def warp(img,M):return cv2.warpAffine(img,M[:2],(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def boxmask(bs,f=9):
    m=np.zeros((H,W),np.float32)
    for x0,y0,x1,y1 in bs:cv2.rectangle(m,(int(x0),int(y0)),(int(x1),int(y1)),1,-1)
    return cv2.GaussianBlur(m,(0,0),f/3)
def fill(img,m,src):return (img*(1-m[...,None])+src*m[...,None]).astype(np.uint8)
def hole(img,x0,y0,x1,y1,r=5):
    m=np.zeros((H,W),np.uint8);m[y0:y1,x0:x1]=255;return cv2.inpaint(img,m,r,cv2.INPAINT_TELEA)
def spr(f):
    s=cv2.imread(f,-1).astype(np.float32);s[:,:,:3]*=s[:,:,3:]/255;return s
SP={k:spr(k+'.png') for k in('g_sad','g_happy','k_sad','k_happy')}
def put(fr,name,x,top,s,t,sway=1.,clip=None,al=1.):
    """左端x・上端top・倍率s。足元を中心に、ゆっくり左右にゆれる"""
    S=SP[name];h,w=S.shape[:2];an=sway*1.1*math.sin(2*math.pi*.8*t);hop=5*sway*abs(math.sin(2*math.pi*.8*t))
    if s<.5:S=cv2.resize(S,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);s2=s*2
    else:s2=s
    h2,w2=S.shape[:2];M=cv2.getRotationMatrix2D((w2/2,h2),an,s2);M[0,2]+=x+w*s/2-w2/2;M[1,2]+=top+h*s-h2-hop
    if s2<.6:S=cv2.GaussianBlur(S,(0,0),.35/s2)
    L=cv2.warpAffine(S,M,(W,H),flags=cv2.INTER_AREA if s2<1 else cv2.INTER_LINEAR);
    if clip is not None:L=L*clip[...,None]
    L=L*al
    # 足元の影は付けない（白ふちのシールとして置く）
    return np.clip(fr*(1-L[:,:,3:]/255)+L[:,:,:3],0,255).astype(np.uint8)
if V=='h':
    T1,T2,T3,T4=9.5*b,15*b,18.5*b,25.5*b
    def view(cx,cy,w):z=1080/w;return A(z,540-z*cx,960-z*cy)
    def P1(t):
        e=ez((t-1.9)/1.5);return view(757+8*e,1008-260*e,1134-294*e),e
    def Vw(sc,t):
        if sc==1:return P1(t)[0]
        if sc==2:w=1028-10*(t-T1)/(T2-T1);return view(770,w*8/9,w)
        if sc==3:w=1000-10*(t-T2)/(T3-T2);return view(756,w*8/9,w)
        if sc==4:return view(790,1122,1000-16*(t-T3)/(T4-T3))
        return view(770,748,640-16*(t-T4)/(21-T4))
    scn=lambda t:1 if t<T1 else 2 if t<T2 else 3 if t<T3 else 4 if t<T4 else 5
    BX={2:[(105,1480,235,1690),(195,1455,400,1690),(365,1500,515,1690),(425,1425,515,1510)],3:[(0,1625,145,1830),(100,1590,295,1830),(250,1650,415,1850),(330,1585,415,1660)],4:[(118,1072,448,1272)],5:[(733,1160,945,1408)]}
    # 写真だけの板を作る（それぞれ、基準の時刻tの画面で）
    PL={}
    a=rd(76);ta=76/30;Ma,ea=P1(ta);p=Ma@[889,1008,1];g=.17+.17*ea;f=g*(1080/(1134-294*ea))/.4372
    kb=(p[0]-112*f,p[1]-215*f,p[0]+112*f,p[1]+28*f)
    o=rd(12);to=12/30;p0=P1(to)[0]@[889,1008,1];f0=.17*(1080/1134)/.4372
    q=np.zeros((H,W),np.uint8);q[int(p0[1]-205*f0):int(p0[1]+20*f0),int(p0[0]-95*f0):int(p0[0]+90*f0)]=255
    o=cv2.inpaint(o,q,5,cv2.INPAINT_TELEA)
    a=fill(a,boxmask([kb],6),warp(o,Ma@np.linalg.inv(P1(to)[0])));PL[1]=(ta,a)
    # 台の右どなりのすき間は、同じ写真の松の葉でうめる
    z=rd(130);Mz=P1(130/30)[0];c=np.zeros((H,W),np.float32);cv2.fillPoly(c,[np.array([(652,1186),(700,1178),(748,1186),(752,1230),(742,1296),(700,1293),(652,1293)])],1);c=cv2.GaussianBlur(c,(0,0),2.5)
    zz=warp(z,A(1,-168,62));K=Ma@np.linalg.inv(Mz);cm=cv2.warpAffine(c,K[:2],(W,H));a=fill(a,cm,warp(zz,K));PL[1]=(ta,a)
    CL={2:[(100,1470,222,1700,-108,0),(214,1445,368,1700,300,0),(362,1420,520,1700,152,0)],3:[],4:[(115,1072,400,1270,0,380),(392,1068,452,1270,52,0)]}
    for s_,i in ((2,240),(3,315),(4,460),(5,570)):
        im=rd(i);q=np.zeros((H,W),np.uint8)
        for x0,y0,x1,y1 in BX[s_]:q[y0:y1,x0:x1]=255
        org=im.copy();im=cv2.inpaint(im,q,5,cv2.INPAINT_TELEA)
        for x0,y0,x1,y1,dx,dy in CL.get(s_,[]):im=fill(im,boxmask([(x0,y0,x1,y1)],7)*cv2.GaussianBlur((q>0).astype(np.float32),(0,0),2),np.roll(org,(-dy,-dx),(0,1)))
        PL[s_]=(i/30,im)
    def boxes(sc,t):
        if sc!=1:return BX[sc]
        M,e=P1(t);z=1080/(1134-294*e);f=(.17+.17*e)*z/.4372;p=M@[889,1008,1];r=[(p[0]-105*f,p[1]-205*f-8,p[0]+105*f,p[1]+22*f)]
        q=min(1,max(0,(e-.5)*2))
        if q>.0:
            for px,l,rr,u in((1040,98,98,235),(500,88,88,150)):
                p=M@[px,1122,1];r.append((p[0]-l*q-4,p[1]-u*q-10,p[0]+rr*q+4,p[1]+24*q+4))
        return r
    Y,X=np.mgrid[0:H,0:W]
    def actors(fr,sc,t):
        if sc==1:
            M,e=P1(t);z=1080/(1134-294*e)
            if t<2.75:
                # 台のうしろから、ちらっと。台より下と植えこみの手すりより下は見えない
                d=ez((t-2.45)/.3);q=M@[883,1008,1];ed=M@[909,0,1];y0=M@[0,1010,1];y1=M@[0,1096,1]
                c=((Y<y0[1])|(X>ed[0]))&(Y<y1[1]);c=cv2.GaussianBlur(c.astype(np.float32),(0,0),.8)
                s=.132*z/.952;fr=put(fr,'k_happy',q[0]-10*z,q[1]-118*z+130*z*d,s,t,1.5,c)
            if t>2.55:
                u=ez((t-2.55)/.4);fr=put(fr,'g_happy',8,1322+620*(1-u),.335,t)
        elif sc==2:fr=put(fr,'g_happy',12,1398,.375,t)
        elif sc==3:fr=put(fr,'g_happy',0,1398,.375,t)
        elif sc==4:fr=put(fr,'g_happy',36,768,.272,t)
        else:
            u=t-T4;M=Vw(5,t);k=u>.75;c=((Y<1388)|(X>916)).astype(np.float32);c=cv2.GaussianBlur(c,(0,0),.8)
            sx=5*math.sin(45*t) if .75<u<1.15 else 0
            fr=put(fr,'k_sad' if k else 'k_happy',712+sx,905,.45,t,.5,c)
        return fr
else:
    af=np.load('af.npy');cut=[0,178,256,394,483,630]
    sm=af.copy()
    for a_,b_ in zip(cut[1:-1],cut[2:]):
        r=np.arange(a_,b_)
        for c in range(3):
            q=np.polyfit(r[:max(5,len(r)-22)] if b_==630 else r,af[a_:b_,c][:max(5,len(r)-22)] if b_==630 else af[a_:b_,c],1);sm[a_:b_,c]=np.polyval(q,r)
    def Vw(sc,t):
        i=min(629,max(0,int(round(t*30))));return A(*sm[i,:3])
    T=[c/30 for c in cut];scn=lambda t:1+sum(t>=c-1e-6 for c in T[1:-1])
    PL={k:(89/30,rd(89)) for k in range(1,6)}
    Z1=[(318,1295,615,1462)];ZR=lambda y:[(70,y,410,y+158)]
    BX={2:None,3:[(235,1235,662,1462)],4:[(70,1008,400,1168)],5:[(70,985,400,1168)],1:None}
    BX={2:[(235,1235,662,1462)],3:[(70,1008,400,1168)],4:[(60,985,400,1168)],5:[(235,1185,665,1462)]}
    def boxes(sc,t):
        if sc!=1:return BX[sc]
        i=int(round(t*30))
        if i<86:
            M=Vw(1,t);y=(M@[0,1448,1])[1];x0=(M@[322,0,1])[0];x1=(M@[612,0,1])[0];return [(x0,y-170,x1,y+14)]
        if i<89:return []
        M=Vw(1,t);y=(M@[0,828,1])[1];return [(60,y-175,412,y+8)]
    def actors(fr,sc,t):
        lo=(0,1312,.43);hi=(-14,1130,.5)
        if sc==1:
            u=ez((t-2.5)/.6);q=[p+(r-p)*u for p,r in zip(hi,lo)];return put(fr,'g_happy',*q,t)
        if sc==2:return put(fr,'g_happy',*hi,t)
        if sc in(3,4):return put(fr,'g_happy',*lo,t)
        u=t-T[4];sx=5*math.sin(45*t) if .75<u<1.15 else 0
        return put(fr,'g_sad' if u>.75 else 'g_happy',sx,hi[1],hi[2],t)
def plate(sc,t):
    tp,im=PL[sc];return warp(im,Vw(sc,t)@np.linalg.inv(Vw(1 if V=='f' else sc,tp)))
LP=.7
def frame(i):
    t=i/30;sc=scn(t);fr=rd(i);m=0
    if t>21-LP:m=ez((t-(21-LP))/(LP-.1))
    pa=plate(sc,t);bx=boxes(sc,t)
    if m>0:
        pb=plate(1,0)
        if V=='h':pb=fill(rd(0),boxmask(boxes(1,0)),pb)  # 重なる所の題名の文字を消さない
        pa=cv2.addWeighted(pb,m,pa,1-m,0);bx=bx+boxes(1,0)
    if bx:fr=fill(fr,boxmask(bx),pa)
    a=actors(fr,sc,t)
    if m>0:a=cv2.addWeighted(actors(fr.copy(),1,t-21),m,a,1-m,0)
    return a
if only:
    ims=[cv2.resize(frame(i),(648,1152),interpolation=cv2.INTER_AREA) for i in only]
    while len(ims)%4:ims.append(np.zeros_like(ims[0]))
    if len(sys.argv)>3:
        x0,y0,x1,y1=map(int,sys.argv[3].split(','));cv2.imwrite('crop.png',np.hstack([frame(i)[y0:y1,x0:x1] for i in only]));sys.exit()
    cv2.imwrite(f'chk_{V}.jpg',np.vstack([np.hstack(ims[k:k+4]) for k in range(0,len(ims),4)]))
else:
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {SRC} -map 0:v -map 1:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE)
    for i in range(N):ff.stdin.write(frame(i).tobytes())
    ff.stdin.close();print(OUT,ff.wait())
