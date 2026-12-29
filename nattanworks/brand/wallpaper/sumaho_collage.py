# スマホ用：掛け軸を小さくして上に残し、元の場所にコラージュを掛ける。collage.py の最後に自動で動く
import cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
b=cv2.imread(D+'wallpaper_sumaho_1290x2796.png');H,W=b.shape[:2]
BX,BY,BW,BH=32,704,420,487      # ボードの場所。時計(～y680)とボンサイ(y1190～)と髪(x460～)をよける
CX,CY,K=541,594,.45             # 小さい掛け軸：中心x・上はし・大きさ
CEN=334
# ボンサイ（前にある物）は残す
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);g=cv2.inRange(hsv,(30,90,40),(75,255,255));g[:1150]=0;g[1560:]=0;g[:,380:]=0
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));bon=cv2.dilate(g,cv2.getStructuringElement(2,(7,7)))
br=cv2.inRange(hsv,(0,90,20),(20,255,170));br[:1215]=0;br[1560:]=0;br[:,380:]=0;br[:1310,292:]=0;bon|=cv2.dilate(br,np.ones((5,5),np.uint8))
bon[1200:1219,212:226]=0;bon[1274:1304,280:304]=0   # 葉のすぐ横に残る掛け軸の線
# 掛け軸を消して壁にもどす
m=np.zeros((H,W),np.uint8)
cv2.fillPoly(m,[np.int32([(CEN,616),(CEN+22,640),(470,735),(188,735),(CEN-22,640)])],255)
cv2.rectangle(m,(178,718),(486,768),255,-1);cv2.rectangle(m,(196,755),(462,1300),255,-1);cv2.rectangle(m,(186,1252),(488,1326),255,-1)
m[bon>0]=0
# まわりの壁の色だけを使って、なめらかに埋める
kn=((hsv[...,1]<32)&(hsv[...,2]>236)).astype(np.uint8);kn[:,700:]=0
kn[cv2.dilate(m|bon,np.ones((25,25),np.uint8))>0]=0;kn=cv2.erode(kn,np.ones((9,9),np.uint8)).astype(np.float32)
s=4;G=lambda z:cv2.GaussianBlur(cv2.resize(z,(W//s,H//s),interpolation=cv2.INTER_AREA),(0,0),11)
f=G(b*kn[...,None])/(G(kn)[...,None]+1e-6);f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
f+=np.random.default_rng(1).normal(0,1.0,(H,W,1))
a=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8))&~bon,(0,0),2)[...,None]/255.;o=b*(1-a)+f*a
# 掛け軸を切り出して小さく
x0,x1,y0,y1=CEN-150,CEN+150,616,1302;c=b[y0:y1,x0:x1].astype(np.float32).copy()
lo=1193-y0;c[lo:,3:150]=c[lo:,153:][:,::-1]                 # ボンサイに隠れた左下は右側を写す
al=np.zeros(c.shape[:2],np.float32)
def rc(X0,Y0,X1,Y1): al[Y0-y0:Y1-y0,X0-x0:X1-x0]=1
rc(218,740,452,1280);rc(188,728,481,756);rc(188,1262,481,1289)
wall=np.median(b[640:700,230:260].reshape(-1,3),0);rt=np.clip(c/wall,0,1);rt[112:]=1;rt[rt.min(2)>.93]=1
sz=(round(300*K),round((y1-y0)*K));R=lambda z:cv2.resize(z,sz,interpolation=cv2.INTER_AREA)
q=R(c*al[...,None]);A=R(al)[...,None];M=R(rt.astype(np.float32));X=CX-sz[0]//2
def shadow(x,y,w,h,st,bl,dx,dy):
    global o
    z=np.zeros((H,W),np.float32);z[y+dy:y+h+dy,x+dx:x+w+dx]=1;z=cv2.GaussianBlur(z,(0,0),bl)[...,None]*st
    k=(bon>0)[...,None]|False
    o=np.where(k,o,o*(1-z*np.float32([1,.85,.6])))
shadow(X+18,CY+55,sz[0]-36,sz[1]-60,.16,6,-5,5)
r=o[CY:CY+sz[1],X:X+sz[0]];r[:]=r*M*(1-A)+q
# ボード
shadow(BX,BY,BW,BH,.24,9,-6,10)
o[BY:BY+BH,BX:BX+BW]=cv2.resize(cv2.imread(D+'collage.png'),(BW,BH),interpolation=cv2.INTER_AREA)
o=np.clip(o,0,255).astype(np.uint8);cv2.imwrite(D+'wallpaper_sumaho_collage_1290x2796.png',o)
