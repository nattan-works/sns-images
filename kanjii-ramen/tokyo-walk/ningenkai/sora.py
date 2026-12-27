import sys,re
sys.argv=['make.py','f','0'];src=open('make.py').read().split("LP=.7")[0];exec(src)
# 5枚目の文字の板を、2行だけに作り直す（文字のない時間の空を使う）
i=520;t=i/30;o=cv2.imread('z_o.png');s=84;print(Vw(1,s/30)[0,0])
sky=warp(rd(s),Vw(5,t)@np.linalg.inv(Vw(1,s/30)))
q=sky.astype(float);n=np.random.default_rng(1)
for y in range(318,376):q[y,270:800]=cv2.blur(sky[376:380,270:800].astype(np.uint8),(41,1)).mean(0)+(sky[y-2:y+3,215:255].reshape(-1,3).mean(0)-sky[374:380,215:255].reshape(-1,3).mean(0))+n.normal(0,1.2,(530,1))
sky=np.clip(q,0,255).astype(np.uint8);cv2.imwrite('sky.png',sky)
fr=fill(o,boxmask([(130,328,945,680),(676,1306,930,1376)],9),sky)
from playwright.sync_api import sync_playwright
h='''<style>*{margin:0;box-sizing:border-box}body{width:1080px;background:transparent;font-family:Poppins,"Noto Sans CJK JP";font-weight:700}</style><div style="position:absolute;top:335px;width:1080px;text-align:center"><div style="display:inline-block;background:rgba(16,24,44,.28);border-radius:28px;padding:22px 44px 24px;color:#fff;-webkit-text-stroke:9px rgba(24,34,58,.92);paint-order:stroke fill;font-size:62px;line-height:1.35">The view is <span style="font-family:'Noto Sans CJK JP';font-weight:900;color:#FFD43B">むりょう</span>...<br>but ramen is NOT! 🍜💸</div></div>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});g.set_content(h);g.wait_for_timeout(300);g.screenshot(path='ov_ochi.png',omit_background=True)
D=cv2.imread('ov_ochi.png',-1).astype(float);a=D[...,3:]/255;cv2.imwrite('z_o2.png',np.clip(fr*(1-a)+D[...,:3]*a,0,255).astype(np.uint8))
