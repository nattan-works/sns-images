# 壁の3つの額に、リアルかんじいたち（人間界の姿）の写真を飾る。クレジット不要
import cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
S=4
b=cv2.imread(D+'wallpaper_hitotema_2560x1440.png').astype(np.float32)
X0,Y0,X1,Y1=930,140,1710,460
def rd(n): return cv2.imread(D+'work/'+n)
def warp(im,quad):
    """imをquadの形に置き、絵とマスク（4倍で描いて縮める）を返す"""
    h,w=im.shape[:2];q=np.float32([[(x-X0)*S,(y-Y0)*S] for x,y in quad])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);sz=((X1-X0)*S,(Y1-Y0)*S)
    a=cv2.warpPerspective(im,M,sz,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,sz)
    f=lambda z:cv2.resize(z,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA).astype(np.float32)
    return f(a),f(m)[...,None]/255
def put(im,quad):
    a,m=warp(im,quad);r=b[Y0:Y1,X0:X1];r[:]=r*(1-m)+a*m
def card(photo,w,h,l,t,r,bt):
    """台紙つき写真。台紙の内側に薄い影"""
    k=6;c=np.full((h*k,w*k,3),(244,249,253),np.uint8)
    pw,ph=(w-l-r)*k,(h-t-bt)*k;H,WW=photo.shape[:2]
    s=max(pw/WW,ph/H);p=cv2.resize(photo,(round(WW*s),round(H*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    x=(p.shape[1]-pw)//2;y=(p.shape[0]-ph)//2;p=p[y:y+ph,x:x+pw].astype(np.float32)
    p=p*.93+np.float32([225,238,255])*.07   # 部屋の明るさに少しなじませる
    c[t*k:t*k+ph,l*k:l*k+pw]=np.clip(p,0,255)
    cv2.rectangle(c,(l*k,t*k),(l*k+pw,t*k+ph),(120,150,180),4)
    g=np.ones((h*k,w*k),np.float32);g[:4*k]*=np.linspace(.86,1,4*k)[:,None];g[:,:4*k]*=np.linspace(.88,1,4*k)[None]
    return (c*g[...,None]).astype(np.uint8)
# 大：ハチ公
put(card(rd('shashin_hachiko.png'),183,243,7,8,7,14),[(1476,181),(1658,181),(1665,424),(1482,424)])
# 小：自撮り
put(card(rd('shashin_jidori.png'),113,122,5,7,5,20),[(1306,245.5),(1418,245.5),(1421.5,368.5),(1308,368.5)])
# 横長：富士山（青海波のパネルを、ほかと同じ木の額に替える）
Q=[(955,149),(1253,150),(1256,347),(957,346)]  # 3人の顔が入るように上へ広げた
sh=np.zeros(b.shape[:2],np.float32);cv2.fillPoly(sh,[np.int32([(x-7,y+6) for x,y in Q])],1)
sh=cv2.GaussianBlur(sh,(0,0),5)[...,None]*.16
sh[358:]=0
b=b*(1-sh*np.float32([.75,.75,.45]))
k=6;w,h,fr=299,197,11
wd=np.zeros((h*k,w*k,3),np.float32)+np.float32([98,155,216])
rng=np.random.default_rng(3)
n=cv2.GaussianBlur(rng.normal(0,1,(h*k,w*k)).astype(np.float32),(0,0),sigmaX=60,sigmaY=3);wd+=(n/n.std()*5)[...,None]
F=fr*k
for i in range(F):  # 額の丸み
    v=1.07-.20*abs(i/F-.35)
    for s in (np.s_[i,i:w*k-i],np.s_[h*k-1-i,i:w*k-i],np.s_[i:h*k-i,i],np.s_[i:h*k-i,w*k-1-i]): wd[s]*=v
wd=np.clip(wd,0,255).astype(np.uint8);L=(48,82,128)
cv2.rectangle(wd,(0,0),(w*k-1,h*k-1),L,14)
for x,y,u,v in((0,0,F,F),(w*k,0,w*k-F,F),(0,h*k,F,h*k-F),(w*k,h*k,w*k-F,h*k-F)): cv2.line(wd,(x,y),(u,v),L,5)
f=rd('shashin_fuji_moto.png')[1480:2430]
c=card(f,w-2*fr,h-2*fr,5,5,5,5);wd[F:h*k-F,F:w*k-F]=c
cv2.rectangle(wd,(F,F),(w*k-F,h*k-F),L,7)
put(wd,Q)
o=np.clip(b,0,255).astype(np.uint8)
cv2.imwrite(D+'wallpaper_shashin_2560x1440.png',o)
cv2.imwrite(D+'wallpaper_shashin_1920x1080.png',cv2.resize(o,(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/z2.png',cv2.resize(o[130:470,900:1900],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC))
