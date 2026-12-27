# 冒頭の1枚（文字とふきだし入り）。e1b.png＝12/31、e2f.png＝1/3
import os
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from playwright.sync_api import sync_playwright
D=os.getcwd();exec("CSS="+repr(open("mv3.py").read().split('CSS="')[1].split('"\n')[0]))
n=Image.open("e2.png").convert("RGB");s=Image.open("n2.png").convert("RGB")
c=s.crop((474,872,508,908)).resize((42,44));m=Image.new("L",(42,44),0);ImageDraw.Draw(m).ellipse((1,1,40,42),fill=255);n.paste(c,(542,914),m.filter(ImageFilter.GaussianBlur(1)));n.paste(n.crop((688,418,718,486)).resize((36,68)),(734,418));n.save("e2f.png")
os.system("python3 mk3.py e1e.png c1.jpg 165 e2g.png c2.jpg 165")
CSS+=".q{position:absolute;background:#fff;border:8px solid #14142b;border-radius:60px;display:flex;align-items:center;justify-content:center;white-space:nowrap;color:#14142b}.w{color:#ffe600;-webkit-text-stroke:26px #14142b;paint-order:stroke fill}"
def tail(p): return f"<svg width=1080 height=1920 style='position:absolute;inset:0'><path d='{p}' fill='#fff' stroke='#14142b' stroke-width=8 stroke-linejoin=round /></svg>"
def cov(x,y,w,h=14): return f"<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff'></div>"
def page(bg,g,badge,l1,s1,say,ss,tl,cv,extra): return f"<style>{CSS}</style><img class=bg src={bg}><div class=dk style='background:{g}'></div><div class=b>{badge}</div><div class=t style='top:378px;font-size:{s1}px'>{l1}</div><div class=q style='left:70px;top:525px;width:940px;height:165px;font-size:{ss}px'><span class=w>{say}</span></div>{tail(tl)}{cov(*cv)}{extra}"
P={"1231":page("c1.jpg","linear-gradient(#080c2ad0 0,#080c2a90 32%,#0000 42%)","中3の英単語","書くときだけ、",116,"ウェド・ネス・デイ",96,"M330 686 L420 686 L445 985 Z",(328,680,94),"<div class=q style='left:800px;top:1235px;width:210px;height:120px;font-size:62px;border-radius:50px'>え？</div>"),
"0103":page("c2.jpg","linear-gradient(#2a1808b8 0,#2a180870 32%,#0000 42%)","中2の英単語","口が勝手に、",122,"フリ・エンド",124,"M480 686 L570 686 L565 900 Z",(478,680,94),"<div class=e style='left:40px;top:800px;width:400px;transform:rotate(-4deg)'><b style='font-size:92px'>friend</b></div><div class=q style='left:60px;top:985px;width:230px;height:110px;font-size:58px;border-radius:50px'>えっ？</div>")}
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    # 黒板の字（板書）
    g.set_content(f"<base href='file://{D}/'>");open("bd.html","w").write(f"<!doctype html><meta charset=utf-8><style>{CSS}html,body{{background:transparent!important}}</style><div style='width:900px;height:300px;color:#f4f4ea;font-size:132px;line-height:300px;text-align:center;opacity:.95'>Wednesday</div>")
    g.goto(f"file://{D}/bd.html");g.evaluate("document.fonts.ready");g.wait_for_timeout(500);g.screenshot(path="bd.png",omit_background=True,clip=dict(x=0,y=0,width=900,height=300))
    src=Image.open("bd.png").convert("RGBA");base=Image.open("c1.jpg").convert("RGBA");k=1080/768
    q=[(x*k,y*k+165) for x,y in BQ] if (BQ:=[(366,610),(690,582),(672,712),(352,722)]) else 0
    A=[];B=[]
    for (x,y),(u,v) in zip(q,[(0,0),(900,0),(900,300),(0,300)]): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    base.alpha_composite(src.transform((1080,1920),Image.PERSPECTIVE,np.linalg.solve(np.array(A,float),np.array(B,float)),Image.BICUBIC));base.convert("RGB").save("c1.jpg",quality=94)
    for key,h in P.items():
        open("k.html","w").write("<!doctype html><meta charset=utf-8>"+h);g.goto(f"file://{D}/k.html");g.evaluate("document.fonts.ready");g.wait_for_timeout(500);g.screenshot(path=f"dedashi_{key}.png")
    b.close()
W=Image.new("RGB",(1100,980),"white")
for i,k in enumerate(P): W.paste(Image.open(f"dedashi_{k}.png").convert("RGB").resize((540,960)),(i*555,10))
W.save("prev.png")
