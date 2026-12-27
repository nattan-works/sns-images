import cv2,numpy as np
b=cv2.imread('base_hachi.png').astype(np.float32);w=cv2.imread('w.png').astype(np.float32)
bl=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)[:,:,None]
m=np.zeros((1920,1080));m[:965]=1                                   # 上は本物の写真
m[940:1088,140:300]=1                                                # みどりの札も本物
k=np.zeros((1920,1080),np.uint8);cv2.fillPoly(k,[np.int32([[626,900],[715,900],[728,868],[790,845],[900,870],[960,985],[960,1010],[620,1010]])],1)
m[k>0]=0;a=np.clip(bl(m,5),0,1)
# 色を合わせる（下の絵を写真の色に）
r=(slice(870,960),slice(0,420));w+=(b[r].mean((0,1))-w[r].mean((0,1)))*.5
o=b*a+w*(1-a)
# 「忠犬ハチ公」の札は本物を貼る
P=cv2.resize(b[1050:1270,492:564],(72,228),interpolation=cv2.INTER_CUBIC);z=np.zeros((1920,1080,3),np.float32);z[1054:1282,493:565]=P
mm=np.zeros((1920,1080));mm[1057:1279,496:562]=1;c=bl(mm,1.5);o=o*(1-c)+z*c
for n in 'D':
    v=np.roll(cv2.imread(f'ov/{n}.png',-1),135,axis=1).astype(np.float32);q=v[:,:,3:]/255.;o=o*(1-q)+v[:,:,:3]*q
o=np.clip(o,0,255).astype(np.uint8);cv2.imwrite('hachi_1mai.png',o);cv2.imwrite('hachi_1mai.jpg',o,[1,93]);cv2.imwrite('z1.jpg',cv2.resize(o[820:1320],None,fx=1.4,fy=1.4))
