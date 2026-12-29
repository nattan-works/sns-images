# 架空の神社：①鳥居の左右の柱をそろえる ②1枚目のおみくじを、遠近の計算どおりに奥（鳥居の中）へ動かす
# python3 jinja_naosu.py 1枚目.png 手水舎入り.png 出力.png
import cv2,numpy as np,sys
A=cv2.imread(sys.argv[1]);B=cv2.imread(sys.argv[2]);H,W=B.shape[:2];S=W/900
# 2枚目の小さいおみくじを消す（1枚目の同じ場所にもどす）
m=np.zeros((H,W),np.float32);cv2.rectangle(m,(int(530*S),int(895*S)),(int(642*S),int(1052*S)),1,-1);m=cv2.GaussianBlur(m,(0,0),5)[...,None]
B=(A*m+B*(1-m)).astype(np.uint8)
# ① ゆがみ直し（900幅で考える）。sx,sy=動かす量
y,x=np.mgrid[0:H,0:W].astype(np.float32)/S
sm=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
band=lambda v,a,b,c,d:sm(v,a,b)*(1-sm(v,c,d))
dn=np.clip((y-620)/(1160-620),0,1)*(1-sm(y,1185,1420))      # 下へ行くほど動かす
lw=band(x,20,95,215,330);rw=band(x,520,600,735,860)
dx=12*dn*lw+(8*sm(y,430,560)+5*dn)*rw*(1-sm(y,1185,1420))
tp=band(y,380,412,520,556);dx+=tp*(-9*sm(x,2,40)*(1-sm(x,60,190)))
by=band(y,1040,1105,1185,1260);dy=by*(-6*lw+6*rw)
B=cv2.remap(B,(x-dx)*S,(y-dy)*S,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# ② おみくじの切り抜き
hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV);ox,oy=1160,1340
al=np.zeros((H,W),np.uint8)
P=lambda l:np.array([(a+ox,b+oy) for a,b in l],np.int32)
rows=[[(56,128),(150,120),(299,104),(299,184),(190,190),(56,176)],[(52,204),(180,212),(299,218),(299,300),(195,306),(100,278),(52,250)],
      [(48,280),(190,308),(299,338),(299,422),(240,414),(140,392),(48,330)],[(50,368),(180,440),(299,462),(299,554),(250,544),(180,508),(100,470),(50,428)]]
for r in rows:
    z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[P(r)],255)
    c=((hsv[...,2]>118)&(hsv[...,1]<75)&(z>0)).astype(np.uint8)
    c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(c)
    for i in range(1,n):
        if st[i,4]>260: al[l==i]=255
cv2.fillPoly(al,[P([(299,40),(318,34),(347,40),(350,888),(326,893),(301,888)])],255)
cv2.fillPoly(al,[P([(44,82),(60,75),(74,82),(76,643),(60,647),(46,643)])],255)
# 遠近：目の高さ1.55m、地平線y=1429、消える点x=679、焦点1942
hz,vx,f,eye=1429,679,1942,1.55
gy=lambda d:hz+eye*f/d
def post(X,h,d): return (vx+X*f/d,gy(d)),(vx+X*f/d,gy(d)-h*f/d)
d1,d2=3.76,5.41;move=float(sys.argv[4]) if len(sys.argv)>4 else 2.94;right=.93
src=np.float32([(1484,2230),(1482,1375),(1220,1985),(1219,1416)])
F=post(1.56+right,1.655,d1+move);K=post(1.51+right,1.585,d2+move)
dst=np.float32([F[0],F[1],K[0],K[1]]);print('奥の位置',dst.round())
M=cv2.getPerspectiveTransform(src,dst)
fa=(al/255.).astype(np.float32);fa=cv2.GaussianBlur(fa,(0,0),.9)
pre=A.astype(np.float32)*fa[...,None]
k=1.0;pre=cv2.GaussianBlur(pre,(0,0),k*.7);fa2=cv2.GaussianBlur(fa,(0,0),k*.7)
wp=cv2.warpPerspective(pre,M,(W,H),flags=cv2.INTER_LINEAR);wa=cv2.warpPerspective(fa2,M,(W,H),flags=cv2.INTER_LINEAR)[...,None]
sh=np.zeros((H,W),np.float32)
for (px,py),r in((F[0],20),(K[0],14)):
    cv2.ellipse(sh,(int(px+r*.6),int(py+1)),(int(r*1.5),int(r*.35)),0,0,360,.62,-1)
    cv2.line(sh,(int(px),int(py)),(int(px+r*4.5),int(py+r*.9)),.34,int(r*.8))
cv2.line(sh,(int(K[0][0]+20),int(K[0][1]+18)),(int(F[0][0]+30),int(F[0][1]+10)),.22,14)
sh=cv2.GaussianBlur(sh,(0,0),4)[...,None]
o=B.astype(np.float32)*(1-sh);o=o*(1-wa)+wp*.94
cv2.imwrite(sys.argv[3],np.clip(o,0,255).astype(np.uint8))
