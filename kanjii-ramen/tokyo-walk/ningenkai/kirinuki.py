import cv2,numpy as np
im=cv2.imread('/home/claude/sns-images/kanjii-ramen/ningenkai/ningenkai_v5_densha.png');h,w=im.shape[:2]
def P(pts):return np.array(pts,np.float32)
def poly(pts,s=2):
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[(P(pts)*s).astype(np.int32)],255);return m
# ---- 服の顔：にこにこ版
hp=im.copy();ox,oy=560,1450;f=hp[oy:oy+350,ox:ox+400]
m=np.zeros(f.shape[:2],np.uint8)
for a in ([(70,172),(98,172),(98,222),(70,222)],[(300,172),(326,172),(326,214),(300,214)],[(104,158),(180,158),(180,226),(122,226),(104,196)],[(205,158),(290,158),(290,196),(272,224),(222,224),(205,196)]):cv2.fillPoly(m,[np.array(a)],255)
m2=np.zeros_like(m);cv2.fillPoly(m2,[np.array([(150,262),(172,250),(200,246),(230,250),(244,262),(240,288),(158,288)])],255)
hs=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);red=((hs[...,0]<7)|(hs[...,0]>172))&(hs[...,1]>165)&(hs[...,2]>120)&(hs[...,2]<225)
F=f.astype(np.float32);wt=cv2.erode(red.astype(np.uint8),np.ones((3,3))).astype(np.float32);wt[:166]=0
num=cv2.GaussianBlur(F*wt[...,None],(0,0),16);den=cv2.GaussianBlur(wt,(0,0),16)[...,None]+1e-4;base=num/den
src=F[287:301,165:235];src=src-cv2.GaussianBlur(src,(0,0),6);src=np.block([[[src],[src[:,::-1]]],[[src[::-1]],[src[::-1,::-1]]]]) if 0 else np.vstack([np.hstack([src,src[:,::-1]]),np.hstack([src[::-1],src[::-1,::-1]])])
tex=np.tile(src,(14,4,1))[:350,:400]
fill=np.clip(base+tex,0,255)
allm=cv2.GaussianBlur(cv2.bitwise_or(m,m2),(0,0),1.5)[...,None]/255.
f2=(F*(1-allm)+fill*allm).astype(np.uint8)
# 歯→笑った口
S=4;big=cv2.resize(f2,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
def arc(c,ax,a0,a1,col,t):cv2.ellipse(big,(int(c[0]*S),int(c[1]*S)),(int(ax[0]*S),int(ax[1]*S)),0,a0,a1,col,int(t*S),cv2.LINE_AA)
dk=(22,34,66)
big=big;
arc((199,254),(24,20),15,165,dk,4)
arc((152,216),(18,17),200,340,dk,6);arc((248,216),(18,17),200,340,dk,6)
arc((146,186),(30,15),205,325,dk,12);arc((254,186),(30,15),215,335,dk,12)
f2=cv2.resize(big,(400,350),interpolation=cv2.INTER_AREA)
# ひげは元のまま上に
must=np.zeros_like(m);cv2.fillPoly(must,[np.array([(186,212),(200,206),(214,212),(212,234),(290,262),(262,284),(236,272),(224,256),(200,250),(176,256),(162,272),(138,286),(104,264),(188,234)])],255)
hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);yel=((hsv[...,0]>9)&(hsv[...,0]<32)&(hsv[...,2]>120)|((np.indices(m.shape)[0]<238)&(must>0)&(np.indices(m.shape)[1]>184)&(np.indices(m.shape)[1]<216))).astype(np.uint8)*255
k=cv2.dilate(cv2.bitwise_and(yel,must),np.ones((3,3)));k=cv2.GaussianBlur(k,(0,0),.8)[...,None]/255.
f[:]=(f2*(1-k)+f*k).astype(np.uint8)
cv2.imwrite('happy.png',cv2.resize(f,None,fx=2,fy=2))
# ---- 切り抜き
mn=im.min(2).astype(int);mx=im.max(2).astype(int)
wh=((mn>228)&(mx-mn<16)).astype(np.uint8)*255
l=cv2.connectedComponents(((mn>238)&(mx-mn<12)).astype(np.uint8),connectivity=4)[1]
main=(l==l[623*1+0:623+60,1140:1200].max()).astype(np.uint8)*255 if 0 else None
n,l,st,_=cv2.connectedComponentsWithStats(((mn>238)&(mx-mn<12)).astype(np.uint8),connectivity=4)
b=(l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
# 白ふちが切れている所（スーツケースの下）をつなぐ
cv2.polylines(b,[np.array([(404,2330),(406,2430),(424,2464),(450,2474),(478,2466),(500,2492),(514,2494),(532,2518),(570,2534),(620,2534),(665,2514),(700,2480),(728,2468),(738,2440),(735,2320)])],False,255,13)
for q in ([(1036,1562),(1062,1540),(1082,1585),(1074,1610),(1090,1692),(1048,1678)],[(440,2100),(446,2030),(480,2016),(528,2034),(530,2075),(510,2070),(480,2080)],[(1225,1330),(1262,1335),(1250,1372),(1228,1366)],[(1046,1660),(1088,1670),(1094,1690),(1122,1718),(1102,1746),(1080,1772)],[(285,2325),(301,2325),(300,2440),(308,2500),(286,2480)]):
    for z in (im,hp):cv2.fillPoly(z,[np.array(q)],(250,250,250))
ff=b.copy();cv2.floodFill(ff,None,(5,5),128);cv2.floodFill(ff,None,(w-5,5),128);cv2.floodFill(ff,None,(770,2500),128);cv2.floodFill(ff,None,(1215,2560),128)
g=np.where(ff==128,0,255).astype(np.uint8)
g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
# つり革を消す：手のひらの上は、こぶしの形だけ残す
box=(1040,600,1300,1075);fist=np.zeros((h,w),np.uint8)
fp=np.array([(66,340),(70,318),(88,308),(106,316),(120,315),(140,322),(162,332),(182,340),(190,356),(188,374),(181,392),(190,402),(188,425),(178,450),(168,476),(76,476),(58,440),(44,408),(42,380),(48,362)])+[1040,600]
cv2.fillPoly(fist,[fp],255)
g[600:1075,1040:1300]=0;g=cv2.bitwise_or(g,fist)
def sticker(img,m,name,r=15,core=None):
    """m=絵の形。白ふちを付ける"""
    o=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
    c=img.astype(np.float32);a=cv2.GaussianBlur(m,(0,0),1.1)[...,None]/255.
    c=c*a+255*(1-a);al=cv2.GaussianBlur(o,(0,0),1.2)
    out=np.dstack([np.clip(c,0,255).astype(np.uint8),al]);ys,xs=np.where(al>8);out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    cv2.imwrite(name,out);print(name,out.shape,xs.min(),ys.min())
# 全体は元の白ふちを使い、こぶしだけ新しく白ふち
def group(img,name):
    r=15;d=cv2.dilate(fist,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
    c=img.copy();ring=(d>0)&(fist==0)&(np.indices((h,w))[0]<1076);
    c[ring]=255;m=cv2.bitwise_or(g,np.where(np.indices((h,w))[0]<1076,d,0).astype(np.uint8))
    al=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.2)
    out=np.dstack([c,al]);ys,xs=np.where(al>8);out=out[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite(name,out);print(name,out.shape,xs.min(),ys.min())
group(im,'g_sad.png');group(hp,'g_happy.png')
# かんじいだけ
gi=cv2.erode(g,np.ones((25,25),np.uint8));gi=cv2.bitwise_or(gi,fist);gi=cv2.bitwise_or(gi,cv2.bitwise_and(g,poly([(546,528),(612,528),(612,560),(546,560)])))
kp=poly([(200,200),(700,200),(700,600),(622,672),(590,676),(552,694),(538,732),(522,768),(516,840),(513,920),(507,975),(500,1130),(515,1300),(262,1300),(262,1215),(291,1200),(289,1100),(277,985),(256,975),(246,900),(245,800),(238,738)])
km=cv2.bitwise_and(gi,kp)
def solo(img,name):
    c=img.copy()
    # スマホで隠れた右のわき腹を、左から写す
    y0,y1=1660,1985;
    rg=np.random.default_rng(2);nz=cv2.GaussianBlur(rg.normal(0,1,(y1-y0,100)).astype(np.float32),(0,0),2)*10
    for yy in range(y0,y1):
        bc=np.median(c[yy,505:550].reshape(-1,3),0);d=np.linspace(1,.9,88)[:,None];c[yy,960:1048]=np.clip(bc*d+nz[yy-y0,:88,None],0,255)
    c[1652:1662,955:1048]=cv2.GaussianBlur(c[1645:1670,955:1048],(0,0),3)[7:17]
    cv2.polylines(c,[np.array([(1028,1655),(1027,1760),(1022,1860),(1010,1950)])],False,(35,55,95),7,cv2.LINE_AA)
    m=cv2.bitwise_or(km,cv2.bitwise_and(kp,poly([(470,830),(516,830),(513,920),(507,975),(470,985)])))
    sticker(c,m,name)
solo(im,'k_sad.png');solo(hp,'k_happy.png')
o=np.full((1500,2700,3),(150,170,120),np.uint8);x=10
for n in ('g_sad.png','g_happy.png','k_happy.png','k_sad.png'):
    s=cv2.imread(n,-1);q=.75;s=cv2.resize(s,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);a=s[:,:,3:]/255.;hh,ww=s.shape[:2];R=o[10:10+hh,x:x+ww];R[:]=(R*(1-a[:R.shape[0],:R.shape[1]])+s[:R.shape[0],:R.shape[1],:3]*a[:R.shape[0],:R.shape[1]]).astype(np.uint8);x+=ww-(150 if n[0]=='g' else 0)
cv2.imwrite('st.png',o)
