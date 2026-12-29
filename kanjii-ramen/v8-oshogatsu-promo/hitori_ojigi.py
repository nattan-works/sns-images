# おち：みんなはもう立っているのに、かんじいだけまだ深くおじぎ。立つ絵とおじぎの絵を合わせる（クレジットなし）
import cv2,numpy as np,re
t=cv2.imread('e/0101_tatsu.png');r=cv2.imread('e/0101_rei.png');mt=cv2.imread('e/0101_tatsu_mask.png',0);mr=cv2.imread('e/0101_rei_mask.png',0);H,W=mt.shape
def polys(f,scale):
    s=open(f).read();i=s.index('P=[[');j=s.index(']]',i)+2;P=eval(s[i+2:j]);return [[(x*1.52,y*1.52+1100) for x,y in p] if scale else p for p in P] 
s=open('kirinuki_rei.py').read();Pr=eval(s[s.index('P=[[')+2:s.index(']]',s.index('P=[['))+2],{'B':2436});Pt=polys('tatsu_naosu.py',True)
def one(m,p,d=9): a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.int32(p)],255);return cv2.bitwise_and(m,cv2.dilate(a,np.ones((d,d))))
Kt=cv2.dilate(one(mt,Pt[2]),np.ones((13,13)));Kr=one(mr,Pr[2]);G=cv2.bitwise_or(one(mt,Pt[1]),one(mt,Pt[3]))
f=lambda m,b=3:cv2.GaussianBlur(m,(b,b),0).astype(float)[...,None]/255
gr=cv2.bitwise_and(cv2.dilate(cv2.subtract(mr,Kr),np.ones((13,13))),cv2.dilate(Kt,np.ones((9,9))))      # おじぎの絵のぐる・れんげのはみ出しを消す
gr[Kr>0]=0;r2=r.copy()
for y in range(1700,2436):                             # 横のとなりの色でうめる（かんじいの外がわの背景）
    xs=np.nonzero(gr[y])[0]
    for x in xs:
        d=1
        while d<90:
            c=x+d if x<760 else x-d
            if gr[y,c]==0 and Kr[y,c]==0: r2[y,x]=r[y,c];break
            d+=1
        else: r2[y,x]=(38,36,40)
b2=cv2.GaussianBlur(r2,(9,9),0);r2[gr>0]=b2[gr>0]
o=t*(1-f(Kt,5))+r2*f(Kt,5);o=o*(1-f(Kr))+r*f(Kr);o=o*(1-f(G))+t*f(G);o=o.astype(np.uint8);o[2430:]=t[2430:]
cv2.imwrite('e/0101_hitori.png',o);cv2.imwrite('/home/claude/work/q.png',cv2.resize(o[1100:2688],(1100,1149)))
