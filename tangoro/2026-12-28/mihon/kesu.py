# 1/3：左手の鉛筆を消した絵(r2.png)を、動きに合わせて重ねる
import cv2,numpy as np,glob,subprocess,os,shutil
r2=cv2.imread("r2.png");M=np.zeros(r2.shape[:2],"float32");cv2.fillPoly(M,[np.int32([(362,862),(402,874),(470,872),(505,905),(520,930),(530,972),(500,1006),(462,1034),(402,1022),(392,975),(372,955),(362,950)])],1);M=cv2.GaussianBlur(M,(0,0),3)
def lay(a,d=(0,0)):
    W,H=a.shape[1],a.shape[0];A=np.float32([[W/768,0,d[0]],[0,H/1344,d[1]]]);p=cv2.warpAffine(r2,A,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(M,A,(W,H))[...,None];return (a*(1-m)+p*m).astype("uint8")
if __name__=="__main__":
    shutil.rmtree("v2",ignore_errors=True);os.mkdir("v2");fs=sorted(glob.glob("vv/*.png"));T=cv2.imread(fs[0])[905:965,500:572];D=[]
    for f in fs:
        a=cv2.imread(f);S=22;_,_,_,l=cv2.minMaxLoc(cv2.matchTemplate(a[905-S:965+S,500-S:572+S],T,cv2.TM_CCOEFF_NORMED));D.append((l[0]-S,l[1]-S))
    D=np.array(D,float);D=np.stack([np.convolve(np.pad(D[:,k],2,"edge"),np.ones(5)/5,"valid") for k in (0,1)],1);print(D[::12])
    for f,d in zip(fs,D): cv2.imwrite(f.replace("vv","v2"),lay(cv2.imread(f),d))
    subprocess.run("ffmpeg -v error -y -framerate 24 -i v2/%03d.png -c:v libx264 -crf 12 -pix_fmt yuv420p m2g.mp4",shell=True,check=True);cv2.imwrite("e2h.png",lay(cv2.imread("e2g.png")))
    import migi
    subprocess.run("python3 migi.py",shell=True,check=True)
    q=[cv2.resize(cv2.imread(f"v2/{n:03d}.png")[720:1010,300:600],(450,435)) for n in (28,42,58,72)];cv2.imwrite("a_.png",np.hstack(q));q=[cv2.resize(cv2.imread(f"v1/{n:03d}.png")[560:1000,150:600],(450,440)) for n in (51,56,62,72)];cv2.imwrite("mi3.png",np.vstack([cv2.imread("a_.png"),np.hstack(q)]))
