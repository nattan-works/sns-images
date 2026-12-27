from PIL import Image
from playwright.sync_api import sync_playwright
import os,json,subprocess,shutil
D=os.getcwd();S=D+"/../sns-images/scripts/"
C={"1231":dict(i1="a1.jpg",i2="b1.jpg",ys=90,g1="linear-gradient(#080c2ad0 0,#080c2aa0 34%,#0000 46%)",bg="home.jpg",dk="linear-gradient(#0a1240b8,#0a124066 60%,#0a124030)",badge="中3の英単語",l1="書くときだけ、",l2="ウェドネスデイ。",s1=124,s2=112,seg=["Wed","nes","day"],ch="think.png",cw=750,q1="じゃあ、",q2="今夜の0時は？",en=["mid","nig","ht"],ja="真夜中（夜中の0時）",yo="ミドニグヒト！",ok="ミッドナイト",bgm="bgm_tangoro.wav",g="street.jpg",gd="linear-gradient(#0a1240cc,#0a124080)",cards=["tonight","midnight","minute","mountain"],a=1,ex=["We","stayed","up","until","midnight."],exja="ぼくたちは真夜中まで起きていた。",e1="ミドニグヒトで、",e2="覚えられた！"),
"0103":dict(i1="a2.jpg",i2="b2.jpg",ys=104,g1="linear-gradient(#2a1808b8 0,#2a180880 34%,#0000 46%)",bg="tera.jpg",dk="linear-gradient(#ffffff30,#ffffff10)",badge="中2の英単語",l1="口が勝手に、",l2="フリ・エンド。",s1=130,s2=124,seg=["fri","end"],ch="write.png",cw=840,q1="じゃあ、",q2="今年の約束は？",en=["pro","mi","se"],ja="約束",yo="プロミセ！",ok="プロミス",bgm="bgm_tangoro_02.wav",g="jinja.jpg",gd="linear-gradient(#ffffff20,#ffffff00)",cards=["surprise","practice","promise","present"],a=2,ex=["I","always","keep","my","promises."],exja="ぼくはいつも約束を守ります。",e1="プロミセで、",e2="覚えられた！")}
CSS="@import url('package/index.css');*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Mochiy Pop One'}.bg,.dk{position:absolute;inset:0;width:1080px;height:1920px}.t{position:absolute;left:0;width:1080px;text-align:center;color:#fff;-webkit-text-stroke:34px #14142b;paint-order:stroke fill;white-space:nowrap;line-height:1.1}.y{color:#ffe600}.b{position:absolute;top:282px;left:50%;transform:translateX(-50%);background:#14142b;color:#fff;border-radius:40px;padding:12px 40px;font-size:44px;white-space:nowrap}.p{position:absolute;left:150px;width:780px;height:200px;background:#fffdf4;border-radius:14px;box-shadow:0 14px 28px #0007;color:#2b2b3a;text-align:center;font-size:118px;line-height:190px}.p span{display:inline-block}.r{color:#ff5a4d}.k{position:absolute;width:450px;height:150px;line-height:146px;border-radius:26px;background:#fffdf4;border:6px solid #14142b;color:#14142b;font-size:70px;text-align:center;box-shadow:0 8px 0 #14142b}.e{position:absolute;left:0;width:1080px;text-align:center}.e b{display:inline-block;background:#fffdf4;color:#2b2b3a;font-weight:400;border-radius:14px;padding:2px 44px 8px;line-height:1.25;box-shadow:0 8px 16px #0006}.c{position:absolute;filter:drop-shadow(0 10px 14px #0006)}"
JS="""window.draw=(C,t)=>{const A=1.8,B=5.2,B2=5.75,X=8,E=10.7;const seg=(L,t0,st)=>L.map((s,i)=>`<span style="color:${t-t0-i*st>=0?'#d8382f':'#2b2b3a'}">${s}</span>`).join('');
const pop=u=>u<0?0:u<.12?u/.12*1.1:u<.2?1.1-(u-.12)/.08*.1:1,z=(u,d)=>1+.06*Math.min(1,u/d);
const bg=(b,d,k,hop)=>`<img class=bg src=${b} style="transform-origin:50% 62%;transform:scale(${k||1}) translateY(${hop||0}px)"><div class=dk style="background:${d}"></div>`,bd=`<div class=b>${C.badge}</div>`,T=(x,y,s,c,k)=>`<div class="t ${c||''}" style="top:${y}px;font-size:${s}px;transform:scale(${k??1})">${x}</div>`,S=(x,y,s,k)=>`<div class=e style="top:${y}px;transform:scale(${k??1})"><b style="font-size:${s}px">${x}</b></div>`;let h;
if(t<A)h=bg(C.i1,C.g1,z(t,A),Math.sin(t*14)*3)+bd+T(C.l1,385,C.s1)+T(C.l2,385+C.s1*1.18,C.s2,'y')+S(seg(C.seg,0,1.35/C.seg.length),680,78);
else if(t<B2){const u=t-A,n=Math.max(1,Math.min(3,Math.ceil(3-(u-.4)))),ok=t>=B;h=bg(C.g,C.gd)+bd+T(C.q1,378,88,'',pop(u))+T(C.q2,472,128,'y',pop(u-.08))+(u>.4&&!ok?T(n,640,190,'',1.25-.25*Math.min(1,((u-.4)%1)/.2)):'')+(ok?T('○',610,260,'r',pop(t-B)):'')+C.cards.map((w,i)=>{const r=ok&&i==C.a;return `<div class=k style="left:${i%2?552:78}px;top:${895+(i>>1)*175}px;transform:scale(${pop(u-.15-i*.05)*(r?1.08:1)});${r?'background:#ffe600;z-index:2':ok?'opacity:.45':''}">${w}</div>`}).join('')}
else if(t<X){const u=t-B2;h=bg(C.i2,C.g1,z(u,2.3),-Math.abs(Math.sin(u*7))*12*Math.max(0,1-u/1.4))+bd+T(C.ja,374,58)+S(seg(C.en,B2+.3,.3),446,92,pop(u+.1))+T('書く：<span class=y>'+C.yo+'</span>',592,C.ys,'',pop(u-.35))+(u>1.25?T('読む：'+C.ok,712,58,'',pop(u-1.25)):'')}
else if(t<E){const u=t-X;h=bg(C.i2,C.g1,1.06)+bd+`<div class=e style="top:392px"><b style="font-size:76px;line-height:116px;padding:12px 40px 20px;max-width:930px">${C.ex.map((w,i)=>`<span style="display:inline-block;margin:0 10px;color:${u>=.25+i*.36?'#d8382f':'#2b2b3a'}">${w}</span>`).join(' ')}</b></div>`+T(C.exja,680,54)}
else{const u=t-E;h=bg(C.i2,C.g1,1.06+.03*Math.min(1,u),-Math.abs(Math.sin(u*7))*10*Math.max(0,1-u/1.2))+bd+T(C.e1,385,108,'',pop(u+.1))+T(C.e2,512,130,'y',pop(u))+S('わからなかったら保存',682,54,pop(u-.6))}
document.body.innerHTML=h}"""
T=13.0
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    for k,c in C.items():
        open("mv.html","w").write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body></body><script>{JS}</script>");g.goto(f"file://{D}/mv.html")
        for t in (.5,3,7.5,9,12): g.evaluate("([c,t])=>draw(c,t)",[c,t]);g.evaluate("document.fonts.ready");g.wait_for_timeout(500)
        O=f"f{k}";shutil.rmtree(O,ignore_errors=True);os.mkdir(O);n=int(T*30)
        for i in range(n):
            g.evaluate("async([c,t])=>{draw(c,t);await Promise.all([...document.images].map(x=>x.decode()))}",[c,i/30]);g.screenshot(path=f"{O}/{i:04d}.jpg",type="jpeg",quality=92)
        for i in range(12):
            m=n-12+i;Image.blend(Image.open(f"{O}/{m:04d}.jpg"),Image.open(f"{O}/0000.jpg"),(i+1)/12).save(f"{O}/{m:04d}.jpg",quality=92)
        tk=S+"sfx/tick.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{O}/%04d.jpg","-stream_loop","-1","-i",S+"bgm/"+c["bgm"],"-i",tk,"-i","ping.wav","-filter_complex","[1]volume=0.45,atrim=0:%s,afade=t=out:st=%s:d=0.4[b];[2]asplit=3[x][y][z];[x]adelay=2200:all=1[p];[y]adelay=3200:all=1[q];[z]adelay=4200:all=1[r];[3]adelay=5200:all=1[g];[b][p][q][r][g]amix=inputs=5:duration=first:normalize=0[a]"%(T,T-.4),"-map","0:v","-map","[a]","-t",str(T),"-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac",f"toshi_{k}.mp4"],check=True)
    b.close()
from PIL import Image
W=Image.new("RGB",(8*250,2*445),"white")
for r,k in enumerate(C):
    for i,t in enumerate((0,2.8,4.9,5.5,7.5,9.4,12,12.9)): W.paste(Image.open(f"f{k}/{int(t*30):04d}.jpg").resize((248,441)),(i*250,r*445))
W.save("mv.png")
