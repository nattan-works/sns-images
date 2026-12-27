import cv2,numpy as np,pickle
# 富士山：1枚目(t=0.5)を基準に、各コマの位置と大きさを測る
R=cv2.imread('old/f/0016.jpg',0);sift=cv2.SIFT_create(4000)
def mask(img):
    m=np.zeros((1920,1080),np.uint8);m[700:]=255;m[1080:1300,300:900]=0;m[1310:1380,680:930]=0;return m
k0,d0=sift.detectAndCompute(R,mask(R));bf=cv2.BFMatcher()
A=[]
for i in range(1,631):
    g=cv2.imread(f'old/f/{i:04d}.jpg',0);k,d=sift.detectAndCompute(g,mask(g))
    q=[a for a,b in bf.knnMatch(d0,d,k=2) if a.distance<.75*b.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k0[a.queryIdx].pt for a in q]),np.float32([k[a.trainIdx].pt for a in q]),ransacReprojThreshold=2)
    A.append([np.hypot(M[0,0],M[1,0]),M[0,2],M[1,2],M[1,0],int(inl.sum())])
A=np.array(A);np.save('af.npy',A)
for i in list(range(0,630,15))+[176,177,178,255,256,257,392,393,394,395,481,482,483,484]:print(i,round(i/30,2),A[i].round(3).tolist())
