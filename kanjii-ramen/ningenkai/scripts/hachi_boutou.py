import cv2,numpy as np,subprocess,wave
from playwright.sync_api import sync_playwright
o=cv2.imread('pov_fin.png')
# 残った青・黄のかけら：上の松の葉でうめる
hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);m=np.zeros(o.shape[:2],np.uint8)
z=(slice(926,945),slice(695,745));h=hsv[z];m[z]=(((h[...,0]>95)&(h[...,0]<135)&(h[...,1]>90))|((h[...,0]>12)&(h[...,0]<34)&(h[...,1]>95)&(h[...,2]>70)&(h[...,2]<190))).astype(np.uint8)*255
m=cv2.dilate(m,np.ones((3,3),np.uint8));o=cv2.inpaint(o,m,4,cv2.INPAINT_TELEA);cv2.imwrite('pov_fin.png',o)
cv2.imwrite('f2.png',cv2.resize(o[860:980,640:800],None,fx=5,fy=5))
html='''<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center">
<div style="position:absolute;top:276px;left:65px;right:65px"><span style="display:inline-block;background:#fff;color:#111;font-weight:700;font-size:43px;line-height:1;padding:17px 26px;border-radius:16px;white-space:nowrap">POV: your first photo with Hachiko</span></div>
<div style="position:absolute;top:362px;left:30px;right:30px;font-weight:900;font-size:88px;line-height:1.15;white-space:nowrap;color:#fff;-webkit-text-stroke:18px #111;paint-order:stroke fill"><span style="color:#FFD21F">THIS GUY</span> won’t move</div></body>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920});g.set_content(html);g.wait_for_timeout(500);g.screenshot(path='t1.png',omit_background=True);b.close()
t=cv2.imread('t1.png',-1).astype(np.float32);ta=t[:,:,3:]/255
F=30;N=60
r=np.random.default_rng(1);sr=44100;s=np.zeros(int(sr*N/F))
def ck(at):
    for d,v in((0,.6),(.07,.45)):
        i=int((at+d)*sr);n=int(.045*sr);s[i:i+n]+=v*r.normal(size=n)*np.exp(-np.arange(n)/(.008*sr))
shots=[0,.6,1.0,1.3];[ck(x) for x in shots]
w=wave.open('click.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(s*.5,-1,1)*32000).astype('<i2').tobytes());w.close()
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {F} -i - -i click.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -shortest one.mp4'.split(),stdin=subprocess.PIPE)
for i in range(N):
    u=i/F;z=1.03+.035*sum(np.exp(-(u-x)*7) for x in shots if u>=x)+.015*u
    M=cv2.getRotationMatrix2D((560,860),.5*np.sin(u*5),z);M[0,2]+=6*np.sin(u*7.3);M[1,2]+=7*np.sin(u*6.1+1)
    f=cv2.warpAffine(o,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    fl=max([.35*np.exp(-(u-x)*22) for x in shots[1:] if u>=x] or [0]);f=f*(1-fl)+255*fl
    f=f*(1-ta)+t[:,:,:3]*ta;f=np.clip(f,0,255).astype(np.uint8);ff.stdin.write(f.tobytes())
    if i==0: cv2.imwrite('one0.jpg',f,[1,93])
ff.stdin.close();ff.wait()
