# 部屋の中の白い粒を消す。keep=消さない所（窓・人物など）の四角
import sys,cv2,numpy as np
def yuki(src,out,keep):
    a=cv2.imread(src);g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);d=cv2.subtract(g,cv2.medianBlur(g,31));m=(d>16).astype("uint8")
    n,l,s,_=cv2.connectedComponentsWithStats(m);M=np.zeros_like(m);c=0
    for i in range(1,n):
        x,y,w,h,A=s[i]
        if 4<=A<=170 and w<17 and h<17 and .5<w/h<2 and A/(w*h)>.5 and not any(p<=x+w/2<=r and q<=y+h/2<=b for p,q,r,b in keep): M[max(0,y-3):y+h+3,max(0,x-3):x+w+3]=1;c+=1
    cv2.imwrite(out,cv2.inpaint(a,M,5,cv2.INPAINT_TELEA));print(src,c)
if __name__=="__main__":
    yuki("e1c.png","e1d.png",[(75,290,425,620),(20,560,430,1090),(345,440,740,960),(415,870,768,1290),(480,40,580,240),(60,130,450,310)])
    yuki("e2f.png","e2g.png",[(0,170,155,790),(180,220,370,750),(0,680,240,990),(255,460,720,1000),(110,950,490,1080),(510,0,640,75),(600,400,768,520)])
    yuki("g2f.png","g2g.png",[(0,170,155,790),(180,220,370,750),(0,680,250,990),(255,460,720,1000),(110,950,490,1080),(510,0,640,75)])
