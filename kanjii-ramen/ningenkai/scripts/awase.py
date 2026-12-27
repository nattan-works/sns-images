import cv2,numpy as np
from scipy import ndimage as nd
b=cv2.imread('base_hachi.png');q=cv2.resize(cv2.imread('q2.png'),(1080,1912),interpolation=cv2.INTER_AREA)
sf=cv2.SIFT_create(9000);k1,d1=sf.detectAndCompute(q,None);k2,d2=sf.detectAndCompute(b,None)
m=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,k=2) if x.distance<.72*y.distance]
A=np.float32([k1[x.queryIdx].pt for x in m]);B=np.float32([k2[x.trainIdx].pt for x in m]);H,i=cv2.findHomography(A,B,cv2.RANSAC,3);print(int(i.sum()),len(m),H.round(3).tolist())
w=cv2.warpPerspective(q,H,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# 細かいずれを直す
g=lambda a:cv2.GaussianBlur(cv2.cvtColor(a,6),(0,0),1.5);cv2.imwrite('w.png',w)
d=cv2.GaussianBlur(np.abs(cv2.GaussianBlur(w,(0,0),2).astype(int)-cv2.GaussianBlur(b,(0,0),2)).max(2).astype(np.float32),(0,0),3)
cv2.imwrite('d.jpg',np.hstack([cv2.resize(x,(540,960)) for x in (w,cv2.cvtColor(np.clip(d*4,0,255).astype(np.uint8),8),b)]))
