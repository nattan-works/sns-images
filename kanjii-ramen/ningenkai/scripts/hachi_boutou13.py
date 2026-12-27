import cv2,numpy as np
from playwright.sync_api import sync_playwright
q=cv2.resize(cv2.imread('s1.png'),(1080,1910),interpolation=cv2.INTER_AREA);b=cv2.imread('pov_base.png')
g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
sf=cv2.SIFT_create(9000);mk=np.zeros(b.shape[:2],np.uint8);mk[:1080]=255;mk[850:,640:]=0
k1,d1=sf.detectAndCompute(q,None);k2,d2=sf.detectAndCompute(b,mk)
m=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,k=2) if x.distance<.72*y.distance]
H,i=cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),cv2.RANSAC,2);print(int(i.sum()),len(m),H)
w=cv2.warpPerspective(q,H,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
k=np.zeros((1920,1080),np.uint8);k[:850]=255;k[850:1085,:385]=255
a=cv2.GaussianBlur(k,(0,0),4)[:,:,None]/255.
o=(b*a+w*(1-a)).astype(np.uint8);cv2.imwrite('s2.png',o)
br=lambda x,y,r:f'<div style="position:absolute;left:{x}px;top:{y}px;width:70px;height:70px;border:solid #fff;border-width:7px 0 0 7px;transform:rotate({r}deg);filter:drop-shadow(0 0 3px #0009)"></div>'
html='''<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center">'''+br(40,190,0)+br(963,190,90)+br(963,1790,180)+br(40,1790,270)+'''
<div style="position:absolute;left:385px;top:880px;width:380px;height:380px;border:5px solid #FFD21F;box-sizing:border-box;filter:drop-shadow(0 0 2px #000a)"></div>
<div style="position:absolute;top:276px;left:65px;right:65px"><span style="display:inline-block;background:#fff;color:#111;font-weight:700;font-size:43px;line-height:1;padding:17px 26px;border-radius:16px;white-space:nowrap">POV: your first photo with Hachiko</span></div>
<div style="position:absolute;top:362px;left:30px;right:30px;font-weight:900;font-size:88px;line-height:1.15;white-space:nowrap;color:#fff;-webkit-text-stroke:18px #111;paint-order:stroke fill"><span style="color:#FFD21F">THIS GUY</span> won’t move</div></body>'''
with sync_playwright() as p:
    c=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=c.new_page(viewport={'width':1080,'height':1920});v.set_content(html);v.wait_for_timeout(500);v.screenshot(path='t2.png',omit_background=True);c.close()
t=cv2.imread('t2.png',-1).astype(np.float32);ta=t[:,:,3:]/255
f=(o*(1-ta)+t[:,:,:3]*ta).astype(np.uint8);cv2.imwrite('hachiko_v13_1mai.jpg',f,[1,94])
z=lambda y,x,h,w_:cv2.resize(o[y:y+h,x:x+w_],(700,700))
cv2.imwrite('z2.jpg',np.vstack([np.hstack([z(1080,0,360,360),z(1000,380,360,360)]),np.hstack([z(1260,460,400,400),z(980,720,360,360)])]))
