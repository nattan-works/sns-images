# 本物の合体かるたを1コマずつ動かして録る
# どの日の分かは環境変数 DAY（例 DAY=days/transport.json。なければ day.json＝telescope）
# 使い方: rec.py 試作版フォルダ(game/karuta/make-demo.sh の出力) node_modules 出力.mp4 / stills 0.3,2 にすると画像だけ
import sys,os,json,subprocess,threading,http.server,functools,shutil
from playwright.sync_api import sync_playwright
C=json.load(open(os.environ.get("DAY","day.json")));T=C["T"];SITE="/tmp/site_karuta"
shutil.rmtree(SITE,ignore_errors=True);shutil.copytree(sys.argv[1],SITE);os.symlink(os.path.abspath(sys.argv[2]),SITE+"/nm");sh=C.get("shift",0);subprocess.run(["ffmpeg","-v","error","-y","-i",C["scene"],"-vf",f"split[a][b];[a]crop=iw:300:0:0,scale=iw:{300+sh}[t];[b]crop=iw:ih-300-{sh}:0:300[u];[t][u]vstack" if sh else "null","-q:v","2",SITE+"/scene.jpg"],check=True) # shift＝絵を下げる（上の空を引きのばす。顔や見せたい物が札にかくれないように）
import base64;J=json.load(open(SITE+"/audio.json"));J[C["word"]+"_e1"]=base64.b64encode(open(C["ev"],"rb").read()).decode();json.dump(J,open(SITE+"/audio.json","w"))
F="".join(f'<link rel=stylesheet href="/nm/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","m-plus-rounded-1c/800","m-plus-rounded-1c/700"))
CSS=open("ov.css").read()+"""
#box{width:100vw!important}#top,#skip,#combo,#prize,#title{display:none!important}#hud{z-index:7}
#scene{position:fixed;inset:0;z-index:3;background:url(scene.jpg) center bottom/cover;clip-path:circle(0)}
#ask{top:84px!important;min-height:80px!important}#ask small{font-size:16px!important;color:#d8382f!important;white-space:nowrap}
#q{font-size:32px!important;white-space:nowrap;text-wrap:nowrap!important}#ask.ok #q{font-size:24px!important}#ex{font-size:19px!important}#ex i{font-size:15px!important}
#cards b{font-size:27px!important}#cards.show b{font-size:25px!important}#cards i{font-size:17px!important;color:#1d1a2c!important}.pc b{font-size:32px}.pc i{font-size:18px}#dock.one .pc i{font-size:15px!important}
#mean{display:none!important}#kin p{font-size:14px}#kin .k{visibility:hidden}#cards i{animation:none}.bub.up::after{top:-17px;bottom:auto;left:70px;border-top:0;border-bottom:14px solid #1d1a2c}
#cd{top:62px!important}#hook{top:80px!important}#ck{position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center;--u:.92px}#ck b{font-size:54px}#ck i{font-size:24px;color:#1d1a2c}"""+C.get("css","")
h=open(SITE+"/index.html").read().replace("</head>",F+"</head>",1).replace("</main>",f'</main><div id="scene"></div><div id="ov"></div><style>{CSS}</style>',1);open(SITE+"/index.html","w").write(h)
s=open(SITE+"/game.js").read()
for a,b in (("top0=()=>252","top0=()=>276"),("y:top0()+(H-78-top0())*((i/3|0)+.5)/(S.rows||3)","y:top0()+112*((i/3|0)+.5)"),
  ("await example(item,3.6)","window.__join=1;await example(item,99)"),("wait(1).then(()=>{ if(!over){ vEx","wait(.9).then(()=>{ if(!over){ vEx"),
  ("読むホー！どの${n}枚が合体するホー？","どの2枚が合体ホー？")):
    assert a in s,a; s=s.replace(a,b)
open(SITE+"/game.js","w").write(s)
# つながりの一言・仲間の単語を、動画だけ変えたいとき（day の note・kin）
wj=open(SITE+"/words.js").read()
for k in("note","kin"):
    if k in C:
        import re;wj,n=re.subn(r'(\{"w":"%s".*?"%s":)("[^"]*"|\[[^\]]*\]|null)'%(C["word"],k),lambda m:m.group(1)+json.dumps(C[k],ensure_ascii=False),wj,count=1);assert n
open(SITE+"/words.js","w").write(wj)
INIT="window.FIXED="+json.dumps([{"words":[C["word"]],"extra":C["others"],"place":C["place"]}],ensure_ascii=False)+";"+"""(()=>{let sd=SEED;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1};window.__now=1000;window.__step=()=>{const f=cb;cb=null;window.__now+=1000/30;f&&f(window.__now);
 for(const a of document.getAnimations()){a.pause();a.currentTime=(a.currentTime||0)+1000/30}}})();""".replace("SEED",str(C["sd"]))
OV=r"""([t,T,C])=>{const PW=ls=>ls.map((x,i)=>{const c=window.__mc||(window.__mc=document.createElement('canvas').getContext('2d'));c.font='100px "Mochiy Pop One"';const z=Math.min(i?62:66,318/c.measureText(x.replace(/\*/g,'')).width*100);return `<div class=b style="font-size:${z}px;-webkit-text-stroke-width:${Math.min(15,z*.25)}px">${x.replace(/\*(.+?)\*/g,'<b>$1</b>')}</div>`}).join('');const E=i=>document.getElementById(i),A=E('ask'),D=E('dock'),K=document.querySelector('#kin .k'),N=document.querySelector('#kin p:not(.k)'),vis=(e,v)=>e.style.visibility=v?'visible':'hidden';let h='';const pop=u=>u<.14?.5+.62*Math.max(0,u)/.14:u<.26?1.12-.12*(u-.14)/.12:1, hook=t<T.q, end=t>=T.ask;
 if(hook){const e=t-(T.q-.16),s=e>0?Math.max(0,1.1*(1-(e/.16)**2)):1,u=t-.4,o=u<0?0:1-Math.exp(-u*9)*Math.cos(u*17);
  h+=`<div id=hook style="transform:scale(${s})"><div class=t>${C.badge}</div>${PW(C.hook.slice(0,2))}</div><div id=ck style="transform:scale(${s*(u>0&&u<.08?.93:1)})">`+C.crack.map(([a,b],i)=>`<div class=pc style="background:#ffd24a;transform:translateX(${(i?1:-1)*o*17}px) rotate(${(i?1:-1)*o*8}deg);${u<0?(i?'border-left:0;border-radius:0 12px 12px 0;padding-left:0':'border-right:0;border-radius:12px 0 0 12px;padding-right:0'):''}"><b>${a}</b><i style="opacity:${u<0?0:1}">${b}</i></div>`).join('')+'</div>';
  if(u>-.2&&u<.55){const k=u<0?((u+.2)/.2)**2:1,z=u>.1?((u-.1)/.45)**2:0;h+=`<svg viewBox="0 0 120 210" style="position:absolute;width:150px;left:${135+(1-k)*60+z*90}px;top:${352+(1-k)*330+z*340}px;transform:rotate(${-8+(1-k)*22+z*26}deg)">${E('hand').innerHTML}</svg>`}}
 if(window.__join&&!window.__jt)window.__jt=t;const jt=window.__jt?t-window.__jt:-1,R=Math.min(1,Math.max(0,(jt-.12)/.4));
 E('scene').style.clipPath=`circle(${R*R*(3-2*R)*760}px at 50% 215px)`;vis(E('ft'),!hook&&R<.3);vis(E('fc'),!hook&&R<.3);vis(E('cards'),!hook);vis(A,!hook&&!end);vis(D,!hook);E('cards').classList.toggle('show',t>=T.hint);if(t>=T.hint&&t<T.hint+.3)E('cards').querySelectorAll('i').forEach(e=>e.style.transform=`scale(${pop(t-T.hint)})`);
 if(!hook&&t<T.hit){const u=t-T.q;h+=`<div id=cd style="--p:${(1-u%1)*360}deg"><i>${3-Math.floor(u)}</i></div>`}
 if(end){const s=pop(t-T.ask);Object.assign(D.style,{position:'fixed',top:'240px',left:'0',right:'0'});if(N)N.style.display='none';vis(K,1);K.style.transform=`scale(${s})`;
  if(C.ho===false)h+=`<div class=card style="top:84px;transform:scale(${s})"><div class=pill>${C.ask||'友だちにも出してみて 👀'}</div><div class="pill g">わからなかったら保存 📌</div></div>`;
  else{const v=t-T.ask-.1,m=v>0&&v<2.5,y=m?Math.abs(Math.sin(v*7)):0; // 保存の声はほーちゃんなので、札の左に出て、しゃべる間ぴょこぴょこ動く（2026-12-23 本人OK、12/30 の分から）
   h+=`<div class=card style="top:84px;transform:scale(${s});padding-left:88px"><img src="img/hochan.webp" style="position:absolute;left:-7px;bottom:-5px;width:100px;transform-origin:50% 100%;transform:translateY(${-7*y}px) rotate(${m?4*Math.sin(v*7):0}deg)"><div class=pill style="font-size:15.5px;white-space:nowrap;padding:10px 0">${C.ask||'友だちにも出してみて 👀'}</div><div class="pill g" style="font-size:16.5px;white-space:nowrap;padding:10px 0">わからなかったら保存 📌</div></div>`}
  if(t>T.ask+1)h+=`<div class="bub up" style="left:${C.bub[0]}px;top:${C.bub[1]}px;font-size:16.5px;white-space:nowrap;transform:scale(${pop(t-T.ask-1)})">${C.end}</div>`}
 E('ov').innerHTML=h}"""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=SITE));threading.Thread(target=sv.serve_forever,daemon=True).start()
still=[float(x) for x in sys.argv[4].split(",")] if sys.argv[3]=="stills" else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--autoplay-policy=no-user-gesture-required","--mute-audio"])
    pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.add_init_script(INIT);pg.route("**/*googleapis*/**",lambda r:r.abort())
    pg.goto(f"http://127.0.0.1:{sv.server_port}/");pg.wait_for_function("!document.getElementById('startBtn').disabled")
    pg.evaluate("t=>Promise.all([document.fonts.load('20px \"Mochiy Pop One\"',t),document.fonts.load('800 20px \"M PLUS Rounded 1c\"',t),document.fonts.load('700 20px \"M PLUS Rounded 1c\"',t)])",json.dumps(C,ensure_ascii=False)+"友だちにも出してみてわからなかったら保存合体せいこうどの2枚が合体ホー？だ！3210"+open(SITE+"/words.js").read())
    pg.evaluate("document.getElementById('startBtn').click()");pg.wait_for_timeout(400)
    step=lambda:pg.evaluate("async()=>{__step();await new Promise(r=>setTimeout(r,4))}")
    while pg.evaluate("document.getElementById('dock').hidden"): step()
    ANS=pg.evaluate("w=>KARUTA.find(x=>x.w===w).parts.map(p=>p[0])",C["word"])
    if not still: f=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",sys.argv[3]],stdin=subprocess.PIPE)
    k=0;done=set();join=None;bad=0;seen=0
    for i in range(round(T["dur"]*30)):
        t=i/30
        for tt,a in ((T["hit"],ANS[0]),(T["hit2"],ANS[1])):
            if t>=tt and a not in done:
                done.add(a);ok=pg.evaluate("a=>{const c=GAME.S.cards.find(c=>c.t===a),y=!!(c&&GAME.S.answer);if(y)GAME.pick(c);return y}",a);print("取る",a,round(t,2),ok);bad+=not ok
        step();pg.evaluate(OV,[t,T,C])
        if join is None and pg.evaluate("!!window.__join"): join=round(t,2);print("合体",join)
        if T["q"]+.05<=t<T["hit"]-.05: # 札が6枚とも画面の中に見えていて、答えの2枚が入っているか
            n=pg.evaluate("()=>[...document.querySelectorAll('#cards button span')].filter(s=>{const r=s.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&getComputedStyle(s).visibility==='visible'}).map(s=>s.firstChild.textContent)");seen+=1
            if len(set(n))!=6 or not set(ANS)<=set(n): bad+=1;print("ERR 札",round(t,2),n)
        if still:
            if k<len(still) and t>=still[k]-1e-6: pg.screenshot(path=f"/tmp/r{k:02d}.jpg",type="jpeg",quality=90);k+=1
        else: f.stdin.write(pg.screenshot(type="jpeg",quality=92))
    if not still: f.stdin.close();print("ffmpeg",f.wait())
    b.close();bad+=join is None;print("札の確認","NG" if bad or not seen else "OK",seen)
    json.dump({"join":join},open("/tmp/karuta_join.json","w"))
sys.exit(1 if bad else 0)
