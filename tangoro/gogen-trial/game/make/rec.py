# 本物の合体ゲームを1コマずつ動かして録る（v30game4/make/rec_day.py の合体ゲーム版）
# 使い方: rec.py 試作版フォルダ(game/gattai/make-demo.sh の出力) node_modules 出力.mp4 / 最後を stills 0.3,2 にすると画像だけ
import sys,os,json,subprocess,threading,http.server,functools,shutil
from playwright.sync_api import sync_playwright
C=json.load(open("day.json"));T=C["T"];SITE="/tmp/site_gattai"
shutil.rmtree(SITE,ignore_errors=True);shutil.copytree(sys.argv[1],SITE);os.symlink(os.path.abspath(sys.argv[2]),SITE+"/nm")
subprocess.run(["ffmpeg","-v","error","-y","-i",C["ev"],f"{SITE}/audio/{C['word']}_e1.mp3"],check=True)
F="".join(f'<link rel=stylesheet href="/nm/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","m-plus-rounded-1c/800","m-plus-rounded-1c/700"))
h=open(SITE+"/index.html").read()
h=h.replace("</head>",F+"</head>",1).replace("</main>",'</main><div id="ov"></div><style>'+open("ov.css").read()+"""
#box{width:100vw!important}#top,#sub,#skip,#combo,#prize,#title{display:none!important}
#ask{top:84px!important;min-height:80px!important}#ask small{font-size:16px!important;color:#d8382f!important;white-space:nowrap}
#q{font-size:32px!important;white-space:nowrap;text-wrap:nowrap!important}#ask.ok #q{font-size:24px!important}
#ex{font-size:19px!important}#ex i{font-size:15px!important}
#foes span b{font-size:26px}#foes span i{font-size:17px;color:#1d1a2c}.pc b{font-size:32px}.pc i{font-size:18px}#kin{font-size:14px;visibility:hidden}.bub.l::after{left:-23px;bottom:12px;border:9px solid transparent;border-right:14px solid #1d1a2c;border-left:0}
#cd{top:62px!important}#hook{top:86px!important}#ck{position:absolute;left:0;right:0;top:262px;display:flex;justify-content:center;--u:.92px}
</style>""",1)
open(SITE+"/index.html","w").write(h)
s=open(SITE+"/game.js").read()
for a,b in (("laneY=i=>H*(.60+.165*i), groundY=()=>H*.505, HERO={x:72,y:()=>H*.865}","laneY=i=>H*(.575+.13*i), groundY=()=>H*.435, HERO={x:72,y:()=>H*.76}"),
  ("lerp(304,190,p)+f.off","lerp(276,236,p)+f.off*.6"),("await example(item,3.6)","window.__join=S.t;await example(item,99)"),("wait(1).then(()=>{ if(!over){ vEx","wait(.9).then(()=>{ if(!over){ vEx"),
  ('["どのパーツと合体するホー？","くっつくのはどれホー？"][Math.random()*2|0]','"くっつくのは、どれホー？"')):
    assert a in s,a; s=s.replace(a,b)
open(SITE+"/game.js","w").write(s)
INIT="""(()=>{let sd=SEED;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1};window.__now=1000;window.__step=()=>{const f=cb;cb=null;window.__now+=1000/30;f&&f(window.__now);
 for(const a of document.getAnimations()){a.pause();a.currentTime=(a.currentTime||0)+1000/30}}})();""".replace("SEED",str(C["sd"]))
OV="""([t,T,C])=>{const o=document.getElementById('ov'),A=document.getElementById('ask'),D=document.getElementById('dock'),K=document.getElementById('kin');let h='';const pop=u=>u<.14?.5+.62*Math.max(0,u)/.14:u<.26?1.12-.12*(u-.14)/.12:1;
 if(t<T.q){const e=t-(T.q-.16),s=e>0?Math.max(0,1.1*(1-(e/.16)**2)):1;h+=`<div id=hook style="transform:scale(${s})"><div class=t>${C.badge}</div><div class=a>${C.hook[0]}</div><div class=b style="font-size:${C.hook[2]}px">${C.hook[1]}</div></div>`;
  const u=t-.4,open=u<0?0:1-Math.exp(-u*9)*Math.cos(u*17),shake=t>.2&&u<0?Math.sin(t*90)*3:0;
  h+=`<div id=ck style="transform:translateX(${shake}px) scale(${s})">`+C.crack.map(([a,b],i)=>`<div class=pc style="background:#ffd24a;transform:translateX(${(i?1:-1)*open*17}px) rotate(${(i?1:-1)*open*7}deg);${u<0?(i?'border-left:0;border-radius:0 12px 12px 0;padding-left:0':'border-right:0;border-radius:12px 0 0 12px;padding-right:0'):''}"><b style="font-size:46px">${a}</b><i style="font-size:20px;opacity:${u<0?0:1}">${b}</i></div>`).join('')+'</div>'}
 if(t>=T.q&&t<T.hit){const u=t-T.q,f=u%1;h+=`<div id=cd style="--p:${(1-f)*360}deg"><i>${3-Math.floor(u)}</i></div>`}
 const hand=(x,y,sc,op)=>`<svg viewBox="0 0 60 72" style="position:absolute;left:${x-19}px;top:${y-6}px;width:66px;height:79px;z-index:9;opacity:${op};transform-origin:20px 8px;transform:scale(${sc})"><path d="M14 9a6.500 6.500 0 0 1 13 0v22l3-1a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 5v11c0 11-7 18-18 18-9 0-13-4-17-11L5 43c-3-5 3-10 7-6l2 2z" fill="#fff" stroke="#1d1a2c" stroke-width="3.500" stroke-linejoin="round"/><path d="M30 33v8M37 36v7" stroke="#1d1a2c" stroke-width="2.500" stroke-linecap="round"/></svg>`;
 const p=window.__p;if(p){const u=t-T.hit;if(u>-.32&&u<.6){const k=u<0?(q=>q*q*(3-2*q))((u+.32)/.32):1,sc=u<0?1.08:u<.16?.84:1.08;h+=hand(300+(p.x-300)*k,560+(p.y-560)*k,sc,u<.4?1:Math.max(0,1-(u-.4)/.2));}}
 const b=[...document.querySelectorAll('#foes button')].find(b=>b.querySelector('b').textContent===window.__w),sp=b&&b.firstChild;if(sp&&t>=T.hit-.02&&t<T.hit+.4){sp.style.setProperty('background','#ffb39c');sp.style.setProperty('border-color','#d8382f')}
 const end=t>=T.ask;A.style.visibility=t<T.q||end?'hidden':'visible';D.style.visibility=t<T.q?'hidden':'visible';
 if(end){D.style.position='fixed';D.style.top='248px';D.style.left=D.style.right='0';K.style.visibility='visible';K.style.transform=`scale(${pop(t-T.ask)})`;
  h+=`<div class=card style="top:84px;transform:scale(${pop(t-T.ask)})"><div class=pill>友だちにも出してみて 👀</div><div class="pill g">わからなかったら保存 📌</div></div><img class=own src=img/hochan.webp style="top:auto;bottom:88px;right:30px;width:104px;transform:translateY(${-Math.abs(Math.sin((t-T.ask)*5))*9}px)">`;
  if(t>T.ask+1.2)h+=`<div class="bub l" style="left:122px;top:384px;font-size:16.5px;white-space:nowrap;transform:scale(${pop(t-T.ask-1.2)})">${C.end}</div>`}
 document.getElementById('foes').style.visibility=t<T.q-.05?'hidden':'visible';o.innerHTML=h}"""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=SITE));threading.Thread(target=sv.serve_forever,daemon=True).start()
still=[float(x) for x in sys.argv[4].split(",")] if sys.argv[3]=="stills" else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--autoplay-policy=no-user-gesture-required","--mute-audio"])
    pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.add_init_script(INIT);pg.route("**/*googleapis*/**",lambda r:r.abort())
    pg.goto(f"http://127.0.0.1:{sv.server_port}/?first="+C["word"]);pg.wait_for_function("!document.getElementById('startBtn').disabled")
    pg.evaluate("t=>Promise.all([document.fonts.load('20px \"Mochiy Pop One\"',t),document.fonts.load('800 20px \"M PLUS Rounded 1c\"',t),document.fonts.load('700 20px \"M PLUS Rounded 1c\"',t),document.fonts.load('30px \"Noto Color Emoji\"','👀📌')])",json.dumps(C,ensure_ascii=False)+"友だちにも出してみてわからなかったら保存を作ろうくっつくのは、どれホー？合体せいこうだ！望遠鏡遠見音運電話3210"+open(SITE+"/parts.js").read())
    pg.evaluate("document.getElementById('startBtn').click()");pg.wait_for_timeout(400)
    step=lambda:pg.evaluate("async()=>{__step();await new Promise(r=>setTimeout(r,4))}")
    for i in range(20): step()
    ANS=pg.evaluate("w=>{const x=GATTAI.find(x=>x.w===w);return window.__w=x.parts[x.q][0]}",C["word"])
    if not still: f=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",sys.argv[3]],stdin=subprocess.PIPE)
    k=0;hit=False;join=None;bad=0;seen=0
    for i in range(round(T["dur"]*30)):
        t=i/30
        if T["hit"]-1<t<T["hit"]: pg.evaluate("()=>{const s=[...document.querySelectorAll('#foes button')].find(b=>b.querySelector('b').textContent===__w).firstChild.getBoundingClientRect();window.__p={x:s.right-16,y:s.bottom-12}}")
        if t>=T["hit"] and not hit: hit=True;print("hit",round(t,2),pg.evaluate("()=>{const f=GAME.S.foes.find(f=>f.o.ok);GAME.pick(f);return !GAME.S.answer}"))
        step();pg.evaluate(OV,[t,T,C])
        if join is None and pg.evaluate("!!window.__join"): join=round(t,2);print("JOIN",join)
        if T["q"]+.1<=t<T["hit"]-.05: # 札が3枚とも画面の中に見えていて、答えが入っているか
            n=pg.evaluate("()=>[...document.querySelectorAll('#foes button span')].filter(s=>{const r=s.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&getComputedStyle(s).visibility==='visible'&&+getComputedStyle(s).opacity>.9}).map(s=>s.firstChild.textContent)");seen+=1
            if len(set(n))!=3 or ANS not in n: bad+=1;print("ERR 札",round(t,2),n)
        if still:
            if k<len(still) and t>=still[k]-1e-6: pg.screenshot(path=f"/tmp/r{k:02d}.jpg",type="jpeg",quality=90);k+=1
        else: f.stdin.write(pg.screenshot(type="jpeg",quality=92))
    if not still: f.stdin.close();print("ffmpeg",f.wait())
    b.close();print("札の確認","NG" if bad or not seen else "OK",seen)
    json.dump({"join":join},open("/tmp/gattai_join.json","w"))
sys.exit(1 if bad else 0)
