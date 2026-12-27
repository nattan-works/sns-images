import cv2,numpy as np
i=cv2.imread('r4.png')
def O(n,x,y): return int(x/.95)+1280*n,int(y/.95)+600
def m_(n,ps):
    m=np.zeros(i.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([O(n,*p) for p in ps])],255);return m
def inp(n,ps,r=5):
    global i
    m=m_(n,ps);x,y,w,h=cv2.boundingRect(m);p=40;s=(slice(max(0,y-p),y+h+p),slice(max(0,x-p),x+w+p));i[s]=cv2.inpaint(i[s],m[s],r,cv2.INPAINT_TELEA)
def clone(n,ps,dx,dy,k=2.5):
    global i
    a=cv2.GaussianBlur(m_(n,ps),(0,0),k)[:,:,None]/255.;s=np.roll(i,(-int(dy/.95),-int(dx/.95)),(0,1));i=(i*(1-a)+s*a).astype(np.uint8)
# 背景の白い線：左右からなめらかにつなぐ
def line(x0,x1,y1):
    g=14;a=i[:y1,x0-g-6:x0-g].mean(1,keepdims=True);b=i[:y1,x1+g:x1+g+6].mean(1,keepdims=True)
    a=cv2.GaussianBlur(a.astype(np.float32),(1,41),0).reshape(-1,1,3);b=cv2.GaussianBlur(b.astype(np.float32),(1,41),0).reshape(-1,1,3)
    t=np.linspace(0,1,x1-x0+2*g)[None,:,None];t=t*t*(3-2*t);i[:y1,x0-g:x1+g]=(a*(1-t)+b*t).astype(np.uint8)
line(1676,1708,1034);line(3386,3418,1034)
clone(0,[(444,826),(476,826),(478,864),(446,864)],-34,30,5)           # ほお
inp(0,[(664,925),(692,925),(692,975),(664,975)],4) if False else None
clone(1,[(368,925),(412,925),(412,985),(368,985)],-55,18)   # ぐるちゃんの服
clone(2,[(1028,1130),(1088,1130),(1088,1192),(1028,1192)],-70,-6)
clone(1,[(1010,945),(1050,945),(1050,1005),(990,1008)],50,20)   # 余分な指
clone(2,[(380,688),(474,684),(462,722),(446,738),(380,742)],-6,-62,3)      # 余分な手
# 3場面目：遠くの像のくずれと奥の人は、ぼかして奥行きに
b=cv2.GaussianBlur(i,(0,0),4.5);a=cv2.GaussianBlur(m_(2,[(150,310),(345,310),(345,420),(275,560),(270,720),(150,720)]),(0,0),14)[:,:,None]/255.;i=(i*(1-a)+b*a).astype(np.uint8)
b=np.roll(i,-int(372/.95),1);a=cv2.GaussianBlur(m_(2,[(150,285),(236,285),(236,398),(150,410)]),(0,0),6)[:,:,None]/255.;i=(i*(1-a)+b*a).astype(np.uint8)
# かんじいのまゆげ：こげ茶
for ps in ([(660,618),(742,618),(742,664),(660,664)],[(752,614),(812,614),(812,668),(752,668)]):
    m=m_(2,ps);h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY);k=((g<165)&(m>0)).astype(np.uint8)*255;a=cv2.GaussianBlur(k,(0,0),1.2)[:,:,None]/255.
    i=(i*(1-a)+i*np.float32([.42,.42,.48])*a).astype(np.uint8)
k=np.zeros(i.shape[:2],np.uint8);k[1497:1517,466:500]=255;k[1483:1500,460:475]=255;q=i[1440:1560,420:560];i[1440:1560,420:560]=cv2.inpaint(q,k[1440:1560,420:560],4,cv2.INPAINT_TELEA)
cv2.imwrite('ho.jpg',cv2.resize(i[1370:1650,310:590],(700,700),interpolation=cv2.INTER_CUBIC))
A=i[:,:1416];B=i[:,1446:2622];C=i[:,2650:]
for n,p in zip('ABC',(A,B,C)): print(n,p.shape);cv2.imwrite(f'L{n}.png',p)
z=lambda n,x,y,s:cv2.resize(i[O(n,x,y)[1]:O(n,x,y)[1]+s,O(n,x,y)[0]:O(n,x,y)[0]+s],(480,480),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('chk.jpg',np.vstack([np.hstack([z(0,300,740,300),z(1,300,840,300),z(1,900,860,250),z(2,960,1020,300)]),np.hstack([z(2,120,280,480),z(2,330,620,260),z(2,630,560,300),z(1,250,0,480)])]))
cv2.imwrite('LL.jpg',cv2.resize(np.hstack([A,np.full((2160,30,3),255,np.uint8),B,np.full((2160,30,3),255,np.uint8),C]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
