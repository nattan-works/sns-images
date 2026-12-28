# 右手で書く向きに直す。えりは右前のまま残す
import cv2,numpy as np,glob,os,shutil,subprocess
def flip(o,box,d=(0,0)):
    x0,y0,x1,y1=[int(v) for v in (box[0]+d[0],box[1]+d[1],box[2]+d[0],box[3]+d[1])];W=o.shape[1];f=o[:,::-1].copy()
    p=o[y0:y1,x0:x1];m=np.zeros(p.shape[:2],"float32");m[3:-3,3:-3]=1;m=cv2.GaussianBlur(m,(0,0),1.6)[...,None];a,b=W-x1,W-x0
    f[y0:y1,a:b]=(f[y0:y1,a:b]*(1-m)+p*m).astype("uint8");return f
if __name__=="__main__":
    BX=(224,806,277,888)
    cv2.imwrite("e1m.png",flip(cv2.imread("e1e.png"),BX))
    i=cv2.imread("i1b.png");cv2.imwrite("i1m.png",flip(i,(229,812,286,890)))
    shutil.rmtree("v1",ignore_errors=True);os.mkdir("v1");subprocess.run("ffmpeg -v error -i m1.mp4 v1/%03d.png",shell=True,check=True)
    fs=sorted(glob.glob("v1/*.png"));k=724/768;b=[int(v*k) for v in BX];r=cv2.imread(fs[0]);T=r[b[1]-8:b[3]+8,b[0]-12:b[2]+12];S=16
    for f in fs:
        a=cv2.imread(f);R=a[b[1]-8-S:b[3]+8+S,b[0]-12-S:b[2]+12+S];_,_,_,l=cv2.minMaxLoc(cv2.matchTemplate(R,T,cv2.TM_CCOEFF_NORMED));cv2.imwrite(f,flip(a,b,(l[0]-S,l[1]-S)))
    subprocess.run("ffmpeg -v error -y -framerate 24 -i v1/%03d.png -c:v libx264 -crf 12 -pix_fmt yuv420p m1m.mp4",shell=True,check=True)
    fs=sorted(glob.glob("vv/*.png"))
    W=np.hstack([cv2.resize(cv2.imread(x),(400,700)) for x in ("e1m.png","i1m.png","v1/053.png","v1/072.png")]);cv2.imwrite("mi1.png",W)
    z=[cv2.resize(cv2.imread(x)[y:y+130,x0:x0+150],(450,390)) for x,y,x0 in (("e1m.png",780,440),("i1m.png",780,430),("v1/053.png",735,415),("v1/072.png",735,415))];cv2.imwrite("mi2.png",np.hstack(z))
    q=[cv2.resize(cv2.imread(f"vv/{n:03d}.png")[800:1000,340:560],(440,400)) for n in (1,30,50,72)];cv2.imwrite("mi3.png",np.hstack(q))
