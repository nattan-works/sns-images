import cv2,numpy as np
from playwright.sync_api import sync_playwright
o=cv2.imread('s2.png')
br=lambda x,y,r:f'<div style="position:absolute;left:{x}px;top:{y}px;width:70px;height:70px;border:solid #fff;border-width:7px 0 0 7px;transform:rotate({r}deg);filter:drop-shadow(0 0 3px #0009)"></div>'
html='<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center">'+br(40,190,0)+br(963,190,90)+br(963,1790,180)+br(40,1790,270)+'''
<div style="position:absolute;top:272px;left:65px;right:65px"><span style="display:inline-block;background:#fff;color:#111;font-weight:700;font-size:40px;line-height:1;padding:14px 24px;border-radius:16px;white-space:nowrap">POV: your first photo with Hachiko</span></div>
<div style="position:absolute;top:350px;left:0;right:0;font-weight:900;font-size:100px;line-height:1.15;white-space:nowrap;color:#fff;-webkit-text-stroke:20px #111;paint-order:stroke fill">“<span style="color:#FFD21F">ONE MORE!</span>”</div>
<div style="position:absolute;top:560px;right:70px;transform:rotate(5deg);background:#E53935;color:#fff;border-radius:22px;padding:14px 26px;font-weight:900;font-size:62px;line-height:1.05;box-shadow:0 4px 14px #0007"><div style="font-size:32px;font-weight:700">PHOTO</div>#37</div></body>'''
with sync_playwright() as p:
    c=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=c.new_page(viewport={'width':1080,'height':1920});v.set_content(html);v.wait_for_timeout(500);v.screenshot(path='t3.png',omit_background=True);c.close()
t=cv2.imread('t3.png',-1).astype(np.float32);ta=t[:,:,3:]/255
xs=np.where((t[340:500,:,3]>50).any(0))[0];print(xs.min(),xs.max())
cv2.imwrite('hachiko_v16_1mai.jpg',(o*(1-ta)+t[:,:,:3]*ta).astype(np.uint8),[1,94])
