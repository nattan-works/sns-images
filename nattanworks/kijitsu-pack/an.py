import pathlib
from playwright.sync_api import sync_playwright
d=pathlib.Path(__file__).parent.resolve()
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:"Noto Sans CJK JP";font-weight:900;background:#222}
img{position:absolute}.t{position:absolute;top:262px;left:0;right:0;text-align:center}.t span{display:inline-block;background:#141c3c;color:#ffd93b;font-size:52px;padding:8px 32px 12px;border-radius:16px}
.b{position:absolute;left:70px;top:372px;background:#fff;color:#1b2340;font-size:58px;line-height:1.35;padding:24px 40px 30px;border-radius:38px;white-space:nowrap}.b small{display:block;font-size:34px;color:#e0457b}.b:after{content:"";position:absolute;left:90px;bottom:-34px;border:18px solid transparent;border-top:20px solid #fff;border-left:18px solid #fff}
.h{position:absolute;left:0;right:0;text-align:center;white-space:nowrap;line-height:1.22;color:#fff;-webkit-text-stroke:26px #141c3c;paint-order:stroke fill;stroke-linejoin:round}.h b{color:#ffd93b}'''
haha='<img src="e/haha.png" style="height:1920px;left:50%;transform:translateX(-50%) scale(1.12);transform-origin:50% 60%">'
def men(h,y=1290,s=150):return f'{haha}<div class="t"><span>夜9時</span></div><div class="b"><small>小2の子</small>明日、牛乳パックいる。</div><div class="h" style="top:{y}px;font-size:{s}px">{h}</div>'
A='<img src="e/gyunyu.png" style="height:1920px;left:50%;transform:translateX(-50%)"><div class="t"><span>夜9時、小学生が言い出した</span></div><div class="h" style="top:390px;font-size:150px">明日いるの、<br><b>パックのほう。</b></div>'
P={'A':A,'B':men('え、<b>今言う？</b>'),'C':men('中身、<b>まだたっぷり。</b>',1310,112),'D':men('明日いるの、<br><b>パックのほう。</b>',1250,132)}
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});t=d/'_t.html'
    for n,h in P.items():
        t.write_text(f'<meta charset=utf-8><style>{CSS}</style>{h}');g.goto(t.as_uri());g.wait_for_timeout(300);g.screenshot(path=str(d/f'an/{n}.png'))
    t.unlink()
