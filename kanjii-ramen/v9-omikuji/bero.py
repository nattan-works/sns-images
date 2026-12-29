# ベロを消して、口をきゅっと結ぶ（本人と服の顔。12/29 本人「ベロが気持ち悪い」）
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('e/0102_musubu.png').convert('RGB');S=4
def nuri(box,rm,valid,hige,lines,sig):
    c=im.crop(box);w,h=c.width*S,c.height*S;b=c.resize((w,h),Image.LANCZOS);A=np.array(b).astype(float)
    def M(p,bl=4):
        m=Image.new('L',(w,h),0)
        for q in p:ImageDraw.Draw(m).polygon(q,fill=255)
        return np.array(m.filter(ImageFilter.GaussianBlur(bl))).astype(float)/255
    def fill(v,s):
        v=(M(v,0)>.5).astype(float);n=np.stack([cv2.GaussianBlur(A[...,i]*v,(0,0),s) for i in range(3)],2);return n/(cv2.GaussianBlur(v,(0,0),s)[...,None]+1e-6)
    g=np.random.default_rng(3).normal(0,2.2,(h//3+1,w//3+1));g=cv2.resize(g,(w,h))[...,None]
    m=M(rm)[...,None];O=A*(1-m)+(fill(valid,sig)+g)*m
    for poly,col in hige:
        m=M([poly])[...,None];O=O*(1-m)+(np.array(col)+g)*m
    o=Image.fromarray(O.clip(0,255).astype('uint8'));d=ImageDraw.Draw(o)
    for pts,wd,col in lines:
        t=np.linspace(0,1,60)[:,None];n=len(pts);P=np.array(pts,float)
        if n==3:Q=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t**2*P[2]
        else:Q=(1-t)**3*P[0]+3*t*(1-t)**2*P[1]+3*t**2*(1-t)*P[2]+t**3*P[3]
        for k,(x,y) in enumerate(Q):
            r=wd/2*(.45+.55*np.sin(np.pi*k/59));d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    im.paste(o.resize(c.size,Image.LANCZOS),box[:2])
INK=(48,24,18)
# 本人：ベロ → はだ、ひげの下の線を描きたす
nuri((740,1560,1000,1780),
 [[(408,508),(430,440),(470,405),(560,400),(612,425),(622,520),(600,610),(540,652),(470,645),(425,580)]],
 [[(290,530),(400,525),(410,600),(450,660),(520,668),(500,720),(330,680),(260,600)],[(630,470),(720,460),(730,560),(660,600),(615,610),(628,520)]],
 [([(400,500),(424,440),(470,404),(560,398),(608,418),(596,440),(560,462),(500,486),(440,502)],(242,166,42))],
 [([(396,503),(470,505),(560,470),(606,428)],7,INK),([(430,490),(500,470),(570,430)],3,(150,88,22)),([(520,452),(560,440),(596,420)],3,(150,88,22)),
  ([(598,448),(640,418),(690,415),(732,436)],8,INK)],38)
# 服の顔：開いた口 → 結んだ口
nuri((800,2000,1040,2220),
 [[(485,545),(545,498),(600,462),(638,402),(664,420),(700,446),(716,470),(716,600),(680,690),(560,704),(490,660)]],
 [[(260,570),(470,565),(480,660),(540,712),(440,730),(330,680)],[(728,480),(800,475),(800,600),(720,690),(700,690),(726,600)]],
 [],
 [([(478,540),(560,505),(606,455),(638,404)],6,INK),([(640,404),(660,425),(690,446),(724,464)],6,INK),
  ([(560,566),(610,528),(670,528),(706,560)],9,INK)],40)
im.save('e/0102_musubu.png')
