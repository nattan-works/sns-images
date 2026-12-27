import cv2,numpy as np
# 5枚目：服の顔の口ひげを、4枚目から写す
A_=cv2.imread('a1.png').astype(np.float32);O=cv2.imread('r1.png').astype(np.float32);h,w=O.shape[:2]
P=[(455,2249),(475,2250),(486,2240),(500,2220),(512,2212),(523,2211),(530,2217),(538,2219),(546,2216),(552,2205),(562,2205),(573,2211),(584,2224),(597,2225),(590,2240),(579,2244),(568,2239),(553,2224),(537,2227),(521,2228),(512,2240),(500,2258),(486,2265),(472,2264)]
m=np.zeros((h,w),np.float32);cv2.fillPoly(m,[np.array(P)],1,cv2.LINE_AA)
R=cv2.getRotationMatrix2D((537,2214),-10,1.12);R[0,2]+=746-537;R[1,2]+=2174-2214
C=cv2.warpAffine(A_,R,(w,h),flags=cv2.INTER_CUBIC);m=cv2.GaussianBlur(cv2.warpAffine(m,R,(w,h)),(0,0),.7)[...,None]
n=np.zeros((h,w),np.float32);cv2.ellipse(n,(746,2160),(20,16),0,0,360,1,-1,cv2.LINE_AA);m=m*(1-cv2.GaussianBlur(n,(0,0),.7)[...,None])
sh=np.roll(m,(3,1),(0,1))*.3;O=O*(1-sh);O=O*(1-m)+C*m;cv2.imwrite('r2.png',np.clip(O,0,255).astype(np.uint8))
