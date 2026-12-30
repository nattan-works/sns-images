"""e/ の写真を、めくる4コマ（a1〜a4）・机（a5）・スマホ（a6）にそろえる"""
import cv2,numpy as np
L=lambda f:cv2.resize(cv2.imread('e/'+f+'.jpg'),(1080,1920),interpolation=cv2.INTER_AREA)
D=np.float32([(85,780),(1011,798),(995,1388),(72,1363)]);f1=L('1-taira')
S={'2-tsumamu':[(91,804),(1006,822),(995,1451),(71,1425)],'3-tatsu':[(109,799),(991,815),(980,1441),(90,1415)],'4-taoreru':[(90,740),(1007,761),(996,1302),(78,1270)]}
ref=f1[850:1330,120:500].reshape(-1,3).mean(0);cv2.imwrite('e/a1.jpg',f1,[1,93])
for k,(n,s) in enumerate(S.items(),2):
    w=cv2.warpPerspective(L(n),cv2.getPerspectiveTransform(np.float32(s),D),(1080,1920),borderMode=cv2.BORDER_REFLECT_101).astype('float32')
    w*=ref/np.median(w[900:1300,130:480].reshape(-1,3),0);w=np.clip(w,0,255);m=np.zeros((1920,1080),'float32')
    if k==4:m[640:1400,60:552]=1
    else:m[640:1470,60:]=1;m[1470:,690:]=1
    m=cv2.GaussianBlur(m,(0,0),9)[...,None];cv2.imwrite(f'e/a{k}.jpg',(w*m+f1*(1-m)).astype('uint8'),[1,93])
cv2.imwrite('e/a5.jpg',L('5-table'),[1,93]);cv2.imwrite('e/a6.jpg',L('6-sumaho'),[1,93])
# 紙が倒れるコマに、手を足す（手のない紙だけが立って見えないように）
a3=cv2.imread('e/a3.jpg');a4=cv2.imread('e/a4.jpg');mk=np.full((1920,1080),cv2.GC_BGD,'uint8')
P=np.array([(618,1190),(690,1140),(860,1140),(985,1290),(960,1500),(1079,1640),(1079,1919),(770,1919),(790,1660),(700,1440)]);cv2.fillPoly(mk,[P],cv2.GC_PR_FGD)
h=cv2.cvtColor(a3,cv2.COLOR_BGR2HSV);cv2.imwrite('/tmp/p.png',mk*80)
cv2.grabCut(a3,mk,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
m=((mk==1)|(mk==3)).astype('uint8');m[1640:,790:]=cv2.fillPoly(np.zeros((1920,1080),'uint8'),[P],1)[1640:,790:]
m[:1600]&=(cv2.GaussianBlur(h[...,1],(0,0),2)[:1600]>45).astype('uint8');m[1290:1600,:]&=(h[1290:1600,:,0]<14).astype('uint8')|(np.arange(1080)<930).astype('uint8')
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((13,13)))
n,lb,st,_=cv2.connectedComponentsWithStats(m);m=(lb==1+st[1:,4].argmax()).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.erode(m,np.ones((3,3)))
M=np.float32([[1,0,-30],[0,1,40]]);mm=cv2.GaussianBlur(cv2.warpAffine(m,M,(1080,1920)).astype('float32'),(0,0),1.6)[...,None];w=cv2.warpAffine(a3,M,(1080,1920),borderMode=cv2.BORDER_REFLECT_101)
cv2.imwrite('e/a4.jpg',(w*mm+a4*(1-mm)).astype('uint8'),[1,93])
