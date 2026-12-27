"""富士山編 v9：描き下ろし5枚を1本に。 python doga.py [コマ番号,...]"""
import sys;args=sys.argv[1:];sys.argv=['make.py','f','0'];exec(open('make.py').read().split("LP=.7")[0])
N=630;F0=cut  # 場面の切れ目 0,178,256,394,483,630
def load(n):
    s=cv2.imread(n+'.png',-1).astype(np.float32)
    if n=='kao_q':
        z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[(np.array([(604,2500),(608,2550),(619,2596),(617,2616),(595,2616),(594,2565),(603,2540)])*1080/1536).astype(np.int32)],255);cv2.fillPoly(z,[np.array([(416,1835),(440,1835),(440,1851),(416,1851)])],255);s[...,3]*=1-cv2.GaussianBlur(z,(0,0),.8)/255.
    s[...,:3]*=s[...,3:]/255.;return s
# 服の器の中心と半径
A_={1:('kao3',(617,1571),205),2:('kao_m',(650,1593),190),3:('kao_q',(235,1579),170),4:('kao_a',(340,1603),180),5:('kao_r',(527,1500),220)}
SPR={k:load(v[0]) for k,v in A_.items()}
Dt=cv2.imread('dec.png',-1).astype(np.float32);Pn=cv2.imread('ov_ochi.png',-1).astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def over(fr,s,al=1.):
    a=s[...,3:]/255.*al;return fr*(1-a)+s[...,:3]*(a if s is Dt or s is Pn else al)
def boyon(u):
    """服の顔が、びよーんとふくらんでもどる"""
    return 0 if u<0 else .30*math.exp(-3.2*u)*math.sin(2*math.pi*1.7*u) if u<1.6 else 0
def actor(sc,t,u,dy=0,sm=1.):
    s=SPR[sc];(cx,cy),r=A_[sc][1:];b=boyon(u-.55)+(boyon(u-2.0)+boyon(u-3.35) if sc==5 else 0)
    # 出てくる動き：下から、ぴょこっと
    pop=0 if u>=.6 else (1-math.exp(-7*u)*math.cos(11*u))
    off=0;st=1
    if 0<=u<.6:
        if pop<1:off=(1-pop)*420
        else:st=1+(pop-1)*.35
    st*=1+.006*math.sin(2*math.pi*.75*t);sh=.006*math.sin(2*math.pi*.42*t+sc)
    y0=H;k=sm;ax=W if sc in(1,2) else W/2;kx=k*1.008
    # 出力の点→元の点
    sy=y0-(y0-(YY-off-dy))/(k*st);sx=(XX-ax-sh*(YY-y0))/kx+ax
    if abs(b)>.002:
        dx,dY=sx-cx,sy-cy;d=np.sqrt(dx*dx+dY*dY)/r;w=np.clip(1-d*d,0,1)**2;f=1-b*w;sx=cx+dx*f;sy=cy+dY*f
    sx=np.where((sx<0)&(sx>-12),0,sx);sx=np.where((sx>W-1)&(sx<W+12),W-1,sx)
    return cv2.remap(s,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR if k>.9 else cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT)
P84,P10=rd(84),rd(10);V84,V10=Vw(1,84/30),Vw(1,10/30);SK=cv2.imread('sky.png');V52=Vw(5,520/30)
DB=[(674,1300,932,1382)]
def base(i):
    """写真と文字だけ（前のかんじい・古い日付なし）"""
    t=i/30;sc=scn(t);V=Vw(sc,t);fr=rd(i)
    src,Vs=(P84,V84) if V[0,0]<1.13 else (P10,V10)
    if sc==1 and 60<i<105 and V[0,0]>=1.13:src,Vs=P10,V10
    bx=boxes(sc,t)
    if bx:fr=fill(fr,boxmask(bx),plate(sc,t))
    fr=fill(fr,boxmask(DB,7),warp(src,V@np.linalg.inv(Vs)))
    if sc==5:fr=fill(fr,boxmask([(130,328,945,680)],9),warp(SK,V@np.linalg.inv(V52)))
    return fr.astype(np.float32)
def scene(i,t=None):
    t=i/30 if t is None else t;sc=scn(max(0,t));u=t-F0[sc-1]/30;fr=base(max(0,i))
    if sc==1:
        z=ez((t-2.3)/.8);s=actor(1,t,u+9,0,1-.27*z)   # 最初のコマから全員いる
        if .5<t<2.2:s=actor(1,t,t,0,1-.27*z) if t>.62 else s
    else:s=actor(sc,t,u)
    if sc==5:fr=over(fr,Pn,min(1,max(0,u*8+.2)))
    return over(over(fr,s),Dt)
F608=None
def frame(i):
    global F608
    t=i/30
    if t<=21-LP_:return np.clip(scene(i),0,255).astype(np.uint8)
    m=ez((t-(21-LP_))/(LP_-.1));q=int((21-LP_)*30)-1
    a=over(over(over(base(q),Pn),actor(5,t,t-F0[4]/30)),Dt);b=over(over(base(0),actor(1,t-21,9)),Dt)
    return np.clip(a*(1-m)+b*m,0,255).astype(np.uint8)
LP_=.6
if args:
    ims=[cv2.resize(frame(int(k)),(486,864),interpolation=cv2.INTER_AREA) for k in args[0].split(',')]
    while len(ims)%5:ims.append(np.zeros_like(ims[0]))
    cv2.imwrite('chk9.jpg',np.vstack([np.hstack(ims[k:k+5]) for k in range(0,len(ims),5)]))
else:
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i mix9.wav -t 21 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart TokyoWalk_03_fuji_v9.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(N):ff.stdin.write(frame(i).tobytes())
    ff.stdin.close();print(ff.wait())
