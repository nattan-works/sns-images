import cv2,numpy as np,asyncio,base64
from playwright.sync_api import sync_playwright
im=cv2.imread('a4.png'); print(im.shape)
# 上の「3」の輪を空の色で消す（同じ行の左どなりの色）
x0,x1,y0,y1=840,1080,200,440
c=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
sky=np.median(im[190:430,740:830],axis=1).astype(np.uint8); im[190:430,870:1080]=cv2.GaussianBlur(np.repeat(sky[:,None],210,1),(1,41),0,borderType=cv2.BORDER_REPLICATE)
im[360:480,325:720]=(255,250,246); im[480:575,325:720]=im[590,500]
cv2.imwrite('bg.png',im)
hooks=[("①忘れる人へ","覚えた単語、/もう*逃げた*。"),("②単語帳が進まない人へ","単語帳、まだ/*1ページ目*。"),("③テスト前だけの人へ","テスト前だけ、/単語と*親友*。"),("④（おすすめ）どういうこと？","英単語、/*覚えるな！*")]
import re
b=base64.b64encode(open('bg.png','rb').read()).decode()
def lines(h):return ''.join(f'<div class="b" data-m="{66 if i==0 else 62}">{re.sub(r"[*](.+?)[*]",r"<b>\1</b>",l)}</div>' for i,l in enumerate(h.split('/')))
html=f'''<meta charset=utf-8><link rel=stylesheet href="nm/node_modules/@fontsource/mochiy-pop-one/index.css"><link rel=stylesheet href="nm/node_modules/@fontsource/m-plus-rounded-1c/800.css"><style>body{{margin:0;padding:16px;background:#fff;display:grid;grid-template-columns:repeat(4,360px);gap:16px;width:max-content}}h3{{font:800 22px "M PLUS Rounded 1c";text-align:center;margin:0 0 8px;color:#1d1a2c}}.s{{position:relative;width:360px;height:640px;background:url(data:image/png;base64,{b}) 0 0/360px 640px;overflow:hidden}}.k{{position:absolute;left:0;right:0;top:80px;text-align:center}}.t{{display:inline-block;background:#1d1a2c;color:#fff;border:3px solid #1d1a2c;border-radius:99px;font:800 16px/1 "M PLUS Rounded 1c";padding:5px 14px 6px;margin-bottom:2px}}.b{{font-family:"Mochiy Pop One";line-height:1.13;white-space:nowrap;color:#fff;paint-order:stroke fill;-webkit-text-stroke:15px #14121f;filter:drop-shadow(0 4px 0 #14121f)}}.b b{{font-weight:400;color:#ffe100}}</style>'''+''.join(f'<div><h3>{t}</h3><div class=s><div class=k><div class=t>中学の英単語</div>{lines(h)}</div></div></div>' for t,h in hooks)+'''<script>document.fonts.load('100px "Mochiy Pop One"','単語').then(()=>document.fonts.ready).then(()=>{for(const e of document.querySelectorAll('.b')){e.style.fontSize='100px';e.style.display='inline-block';const w=e.offsetWidth;e.style.display='';const z=Math.min(e.dataset.m,318/w*100);e.style.fontSize=z+'px';e.style.webkitTextStrokeWidth=Math.min(15,z*.25)+'px'}document.title='ok'})</script>'''
open('p.html','w').write(html)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport=dict(width=1530,height=720),device_scale_factor=1.5);pg.goto('file:///tmp/f/p.html');pg.wait_for_function("document.title=='ok'");pg.wait_for_timeout(500);pg.screenshot(path='dedashi_0104.png',full_page=True)
