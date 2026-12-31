# 冒頭の言葉くらべ2（2026-12-31 本人の案：〜なんてことありませんでしたか？）
from playwright.sync_api import sync_playwright
import os
P={'a':(272,112,'推しのチケット、<br><b>昨日までだった。</b>','申し込み、終わってた…'),
'b':(205,88,'推しのチケット、<br><b style="font-size:112px">昨日までだった</b><br><span style="font-size:62px">なんてこと、ありませんでしたか？</span>','' ),
'c':(272,112,'推しのチケット、<br><b>昨日までだった。</b>','…ってこと、なかった？'),
'd':(232,92,'推しのチケット、<br><b style="font-size:104px">「昨日までだった」</b><br>ってこと、ない？','')}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('reel.html'));g.wait_for_timeout(600)
    for k,(top,fs,h,chip) in P.items():
        g.evaluate('render(0.35)')
        g.evaluate('''([t,f,h,c])=>{const e=document.getElementById('k2');e.style.top=t+'px';e.style.fontSize=f+'px';e.innerHTML=h;const q=document.getElementById('chip');q.style.display=c?'block':'none';q.firstChild.textContent=c}''',[top,fs,h,chip])
        g.screenshot(path=f'bouto-kurabe/2/{k}.jpg',type='jpeg',quality=88)
    b.close()
