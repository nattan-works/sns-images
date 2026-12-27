from playwright.sync_api import sync_playwright
import os,json,subprocess,shutil
D=os.getcwd();S=D+"/../sns-images/scripts/"
C={"1231":dict(bg="home.jpg",dk="linear-gradient(#0a1240b8,#0a124066 60%,#0a124030)",badge="中3の英単語",l1="心の中では、",l2="ウェドネスデイ！？",s1=142,s2=102,seg=["Wed","nes","day"],ch="think.png",cw=750,q1="じゃあ、",q2="今夜の0時は？",en=["mid","nig","ht"],ja="真夜中（夜中の0時）",yo="ミドニグヒト！",ok="読むときは、ミッドナイト",bgm="bgm_tangoro.wav"),
"0103":dict(bg="tera.jpg",dk="linear-gradient(#ffffff30,#ffffff10)",badge="中2の英単語",l1="テスト中の私、",l2="「フリエンド」",s1=134,s2=142,seg=["fri","end"],ch="write.png",cw=840,q1="じゃあ、",q2="今年の約束は？",en=["pro","mi","se"],ja="約束",yo="プロミセ！",ok="読むときは、プロミス",bgm="bgm_tangoro_02.wav")}
CSS="@import url('package/index.css');*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Mochiy Pop One'}.bg,.dk{position:absolute;inset:0;width:1080px;height:1920px}.t{position:absolute;left:0;width:1080px;text-align:center;color:#fff;-webkit-text-stroke:34px #14142b;paint-order:stroke fill;white-space:nowrap;line-height:1.1}.y{color:#ffe600}.b{position:absolute;top:282px;left:50%;transform:translateX(-50%);background:#14142b;color:#fff;border-radius:40px;padding:12px 40px;font-size:44px;white-space:nowrap}.p{position:absolute;left:150px;width:780px;height:200px;background:#fffdf4;border-radius:14px;box-shadow:0 14px 28px #0007;color:#2b2b3a;text-align:center;font-size:118px;line-height:190px}.p span{display:inline-block}.c{position:absolute;filter:drop-shadow(0 10px 14px #0006)}"
JS="""window.draw=(C,t)=>{const A=1.8,B=5.2,W=C.wid;const seg=(L,t0,st)=>L.map((s,i)=>{const u=t-t0-i*st,on=u>=0&&u<st;const k=on?1+.1*Math.sin(Math.PI*Math.min(1,u/st)):1;return `<span style="transform:scale(${k});color:${u>=0?'#d8382f':'#2b2b3a'}">${s}</span>`}).join('');
const bob=Math.sin(t*9)*8,pop=u=>u<0?0:u<.12?u/.12*1.12:u<.2?1.12-(u-.12)/.08*.12:1;
let h=`<img class=bg src=${C.bg}><div class=dk style="background:${C.dk}"></div>`;const ch=(s,w,top)=>`<img class=c src=${s} style="left:${540-w/2}px;top:${top+bob}px;width:${w}px;transform:rotate(${Math.sin(t*4.5)*1.6}deg)">`;
if(t<A)h+=`<div class=p style="top:745px;transform:rotate(-3deg)">${seg(C.seg,0,1.35/C.seg.length)}</div>`+ch(C.ch,C.cw,965)+`<div class=b>${C.badge}</div><div class=t style="top:385px;font-size:${C.s1}px">${C.l1}</div><div class="t y" style="top:${385+C.s1*1.18}px;font-size:${C.s2}px">${C.l2}</div>`;
else if(t<B){const u=t-A,r=3-(u-.4);const n=Math.max(1,Math.min(3,Math.ceil(r)));h+=ch(C.ch,C.cw*.8,1010)+`<div class=b>${C.badge}</div><div class=t style="top:385px;font-size:110px;transform:scale(${pop(u)})">${C.q1}</div><div class="t y" style="top:515px;font-size:132px;transform:scale(${pop(u-.08)})">${C.q2}</div>`+(u>.4?`<div class=t style="top:730px;font-size:210px;transform:scale(${1.25-.25*Math.min(1,((u-.4)%1)/.2)})">${n}</div>`:'')}
else{const u=t-B;h+=`<div class=b>${C.badge}</div><div class=t style="top:385px;font-size:78px">${C.ja}</div><div class=p style="top:500px;transform:scale(${pop(u)})">${seg(C.en,.25,.3)}</div><div class=t style="top:740px;font-size:62px">書くときは、</div><div class="t y" style="top:825px;font-size:120px;transform:scale(${pop(u-.3)})">${C.yo}</div>`+(u>1.3?`<div class=t style="top:985px;font-size:66px;transform:scale(${pop(u-1.3)})">${C.ok}</div>`:'')+ch('happy.png',620,1120)}
document.body.innerHTML=h}"""
T=7.9
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    for k,c in C.items():
        open("mv.html","w").write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body></body><script>{JS}</script>");g.goto(f"file://{D}/mv.html")
        for t in (.5,3,7.5): g.evaluate("([c,t])=>draw(c,t)",[c,t]);g.evaluate("document.fonts.ready");g.wait_for_timeout(500)
        O=f"f{k}";shutil.rmtree(O,ignore_errors=True);os.mkdir(O);n=int(T*30)
        for i in range(n):
            g.evaluate("async([c,t])=>{draw(c,t);await Promise.all([...document.images].map(x=>x.decode()))}",[c,i/30]);g.screenshot(path=f"{O}/{i:04d}.jpg",type="jpeg",quality=92)
        tk=S+"sfx/tick.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{O}/%04d.jpg","-stream_loop","-1","-i",S+"bgm/"+c["bgm"],"-i",tk,"-filter_complex","[1]volume=0.45,atrim=0:%s,afade=t=out:st=%s:d=0.4[b];[2]asplit=3[x][y][z];[x]adelay=2200:all=1[p];[y]adelay=3200:all=1[q];[z]adelay=4200:all=1[r];[b][p][q][r]amix=inputs=4:duration=first:normalize=0[a]"%(T,T-.4),"-map","0:v","-map","[a]","-t",str(T),"-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac",f"mihon_{k}.mp4"],check=True)
    b.close()
from PIL import Image
W=Image.new("RGB",(8*250,2*445),"white")
for r,k in enumerate(C):
    for i,t in enumerate((0,.7,1.6,2,3.4,5,5.8,7.6)): W.paste(Image.open(f"f{k}/{int(t*30):04d}.jpg").resize((248,441)),(i*250,r*445))
W.save("mv.png")
