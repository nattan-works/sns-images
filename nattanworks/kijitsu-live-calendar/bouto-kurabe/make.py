# 冒頭の言葉くらべ（2026-12-31）：最初の画面だけ差しかえて撮る
from playwright.sync_api import sync_playwright
import os
P={'a':(272,112,'推しのライブ、<br><b>詳細きた！！</b>',''),
'i':(262,82,'推しのライブの手続き、<br><b>忘れそうになったことない？</b>',''),
'u':(330,108,'推しのライブ、<br><b>詳細きた！！</b>','手続き、忘れそうになったことない？'),
'e':(272,112,'推しの先行、<br><b>昨日までだった。</b>',''),
'o':(262,78,'詳細きた！！って喜んで、<br><b>申し込み、忘れたことない？</b>','')}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('reel.html'));g.wait_for_timeout(600)
    for k,(top,fs,h,tag) in P.items():
        g.evaluate('render(0.2)')
        g.evaluate('''([t,f,h,tag])=>{const e=document.getElementById('k0');e.style.top=t+'px';e.style.fontSize=f+'px';e.innerHTML=h;let q=document.getElementById('tagx');if(q)q.remove();if(tag){q=document.createElement('div');q.id='tagx';q.style.cssText='position:absolute;left:0;width:1080px;top:236px;text-align:center';q.innerHTML='<span style="background:#ffe14d;color:#141c38;font-weight:900;font-size:50px;border-radius:18px;padding:8px 26px;letter-spacing:-2px">'+tag+'</span>';document.body.appendChild(q)}}''',[top,fs,h,tag])
        g.screenshot(path=f'bouto-kurabe/{k}.jpg',type='jpeg',quality=88)
    b.close()
