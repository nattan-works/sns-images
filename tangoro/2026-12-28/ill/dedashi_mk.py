from playwright.sync_api import sync_playwright
import os
D=os.getcwd()
css="@import url('package/index.css');*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Mochiy Pop One'}.bg{position:absolute;inset:0;width:1080px;height:1920px}.dk{position:absolute;inset:0}.t{position:absolute;left:0;width:1080px;text-align:center;color:#fff;-webkit-text-stroke:34px #14142b;paint-order:stroke fill;white-space:nowrap;line-height:1.1}.y{color:#ffe600}.b{position:absolute;top:282px;left:50%;transform:translateX(-50%);background:#14142b;color:#fff;border-radius:40px;padding:12px 40px;font-size:44px;white-space:nowrap}.c{position:absolute;filter:drop-shadow(0 10px 14px #0006)}.p{position:absolute;background:#fffdf4;border-radius:14px;box-shadow:0 14px 28px #0007;color:#2b2b3a;font-family:'Mochiy Pop One';text-align:center;background-image:linear-gradient(transparent 94%,#b9d2ea 94%);background-size:100% 90px}"
def page(bg,dk,badge,l1,s1,l2,s2,paper,chara): return f"<style>{css}</style><img class=bg src={bg}><div class=dk style='{dk}'></div>{paper}{chara}<div class=b>{badge}</div><div class=t style='top:385px;font-size:{s1}px'>{l1}</div><div class='t y' style='top:{385+int(s1*1.18)}px;font-size:{s2}px'>{l2}</div>"
P={"1231":page("home.jpg","background:linear-gradient(#0a1240b8,#0a124066 60%,#0a124030)","中3の英単語","心の中では、",142,"ウェドネスデイ！？",102,"<div class=p style='left:150px;top:745px;width:780px;height:200px;font-size:112px;line-height:190px;transform:rotate(-3deg)'>Wednesday</div>","<img class=c src=think.png style='left:165px;top:960px;width:750px'>"),
"0103":page("tera.jpg","background:linear-gradient(#ffffff30,#ffffff10)","中2の英単語","テスト中の私、",134,"「フリエンド」",142,"<div class=p style='left:215px;top:735px;width:650px;height:200px;font-size:128px;line-height:190px;transform:rotate(3deg)'>friend</div>","<img class=c src=write.png style='left:120px;top:965px;width:840px'>")}
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    for k,h in P.items():
        open(k+".html","w").write("<!doctype html><meta charset=utf-8>"+h);g.goto(f"file://{D}/{k}.html");g.evaluate("document.fonts.ready");g.wait_for_timeout(500);g.screenshot(path=f"dedashi_{k}.png")
    b.close()
from PIL import Image
W=Image.new("RGB",(1100,980),"white")
for i,k in enumerate(P): W.paste(Image.open(f"dedashi_{k}.png").convert("RGB").resize((540,960)),(i*555,10))
W.save("prev.png")
