# 1/5 escape（雪合戦）。本物のゲームを1コマずつ動かし、上に画面を重ねて録る。 python3 mk0105.py [秒,秒…]（コマだけ見る）
import sys,os,json,re,glob,subprocess,threading,http.server,shutil,wave
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
W=os.path.dirname(os.path.abspath(__file__));os.chdir(W);OUT=os.environ.get('OUT','0105_escape.mp4');SD=os.environ.get('SD','7')
CH=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
dur=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
E=dict(h2=2.0,q=3.35,hit=5.68);E['ok']=E['hit']+.42;E['ex']=E['ok']+1.15;E['boss']=E['ex']+1.62;E['go']=E['boss']+1.28;E['T']=round((E['boss']+2.3)*30)/30
EV=[("p/h.wav",.06),("p/q.wav",E['q']+.05),("p/w.mp3",E['ok']+.12),("p/ex.wav",E['ex']+.05),("p/o.wav",E['boss']+.32)];e=0
for f,t in EV:
    assert t>=e,("声が重なる",f,t,e);e=t+dur(f);print(f,round(t,2),"→",round(e,2))
print(E)
w=lambda i,e,j,x="It.",y="。":dict(id=i,word=e,ja=j,ex=x,exja=y)
json.dump({"sets":[{"from":"2020-01-01T00:00:00+09:00","game":"yukigassen","label":"a","words":[w("p","escape","逃げる"),w("a","escort","付きそう"),w("b","escalator","エスカレーター")],"extra":[]}]},open("site/try/week.json","w"))
INIT="""(()=>{let sd=+(new URLSearchParams(location.search).get('sd')||7);Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
window.__w1=2.75;let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1};window.__now=1000;window.__step=()=>{const f=cb;cb=null;window.__now+=1000/30;f&&f(window.__now);
for(const a of document.getAnimations()){a.pause();a.currentTime=(a.currentTime||0)+1000/30}}})();"""
CSS="""#ask,#prize{visibility:hidden!important}#foes button:nth-child(n) span.lg{font-size:21px!important}
.key{position:absolute;border-radius:16px;box-sizing:border-box;border:4px solid #14121f;background:#2b2b3a;box-shadow:0 7px 0 #14121f}.key i{position:absolute;inset:4px 5px 10px;border-radius:11px;background:linear-gradient(#5b5c72,#45465a);color:#fff;font:800 30px/1 "M PLUS Rounded 1c";padding:12px 10px}
.key.r{background:#c9302a}.key.r i{background:#ff5a4a;font-size:38px}
.kb{position:absolute;left:120px;top:272px;width:300px;height:330px;background:#8f93a8;border:5px solid #14121f;border-radius:24px 0 0 24px;box-sizing:border-box}
.c2{position:absolute;left:14px;right:14px;top:84px;background:#fff8e6;border:4px solid #1d1a2c;border-radius:20px;box-shadow:0 0 0 4px #fff;text-align:center;color:#1d1a2c}
.tx{white-space:nowrap}"""
DRAW=r"""([t,E])=>{const o=document.getElementById('ov');let h='';const pop=u=>u<=0?0:u<.12?u/.12*1.12:u<.2?1.12-(u-.12)/.08*.12:1,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const big=(L,tag,s=1)=>`<div id=hook style="transform:scale(${s})">${tag?`<div class=t>${tag}</div>`:''}${L.map(([x,z])=>`<div class=b style="font-size:${z}px;-webkit-text-stroke-width:${Math.min(15,z*.25)}px">${x.replace(/\*(.+?)\*/g,'<b>$1</b>')}</div>`).join('')}</div>`;
const key=(x,y,w,s,r,d=0,hh=92)=>`<div class="key ${r?'r':''}" style="left:${x}px;top:${y+d}px;width:${w}px;height:${hh}px;box-shadow:0 ${7-d}px 0 #14121f"><i>${s}</i></div>`;
const hand=(x,y,sc)=>`<svg viewBox="0 0 60 72" style="position:absolute;left:${x-19}px;top:${y-6}px;width:72px;height:86px;z-index:9;transform-origin:20px 8px;transform:scale(${sc})"><path d="M14 9a6.5 6.5 0 0 1 13 0v22l3-1a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 5v11c0 11-7 18-18 18-9 0-13-4-17-11L5 43c-3-5 3-10 7-6l2 2z" fill="#fff" stroke="#1d1a2c" stroke-width="3.5" stroke-linejoin="round"/><path d="M30 33v8M37 36v7" stroke="#1d1a2c" stroke-width="2.5" stroke-linecap="round"/></svg>`;
const ring=(x,y,u)=>u<0||u>.4?'':`<div style="position:absolute;z-index:8;left:${x-46}px;top:${y-46}px;width:92px;height:92px;border-radius:50%;box-sizing:border-box;border:6px solid #ffe100;opacity:${1-u/.4};transform:scale(${.3+u*2.4})"></div>`;
const kbd=(d,dy)=>`<div style="position:absolute;inset:0;transform:translateY(${dy}px)"><div class=kb></div>${key(134,288,112,'Esc',1,d)}${key(254,288,92,'F1')}${key(134,392,80,'1')}${key(222,392,80,'2')}${key(310,392,80,'3')}${key(134,496,104,'Tab')}${key(246,496,80,'Q')}${key(334,496,80,'W')}</div>`;
if(t<E.q){const a=t<E.h2,u=t-E.h2,tp=.55,d=!a&&u>tp&&u<tp+.16?5:0,out=cl((t-E.q+.22)/.22);
 const glow=a?Math.abs(Math.sin(t*6)):0;
 h+=kbd(d,out*out*420)+(out?'':`<div style="position:absolute;left:128px;top:282px;width:124px;height:108px;border-radius:22px;box-sizing:border-box;border:6px solid #ffe100;opacity:${glow}"></div>`);
 if(a)h+=hand(222+Math.abs(Math.sin(t*7))*9,356+Math.abs(Math.sin(t*7))*11,1.05)+big([['なぜ、ここに',50],['*「逃げる」*？',52]],'今日の英単語',1+.05*Math.max(0,1-Math.abs(t-.3)/.14));
 else if(!out){h+=big([['動画の全画面から',37],['*ぬけ出す*キー！',43]],'今日の英単語',Math.min(1,.7+u*3));const k=cl(u/.45),e=k*k*(3-2*k);h+=ring(222,356,u-tp)+hand(222,356-(d?0:0)+Math.max(0,1-Math.abs(u-tp+.15)/.15)*16,d?.86:1.05)}}
else if(t<E.ok){const u=t-E.q,p=E.hit-t,n=Math.min(3,Math.ceil(p/.75));
 h+=`<div class=c2 style="padding:9px 0 13px 78px;text-align:left;transform:scale(${pop(u)})"><img src=img/hochan.webp style="position:absolute;left:4px;bottom:4px;width:76px"><div class=tx style="font-size:15px;color:#d8382f">Esc の続きは、どれだホー？</div><div class=tx style="font-size:28px;margin:5px 0 0 -6px">「逃げる」<span style="font-size:17px">は英語で？</span></div></div>`;
 if(p>0&&p<=2.25)h+=`<div id=cd style="top:54px;right:2px;--p:${(p/.75-(n-1))*360}deg"><i>${n}</i></div>`;
 const P=window.__p;if(P){const v=t-E.hit,k=cl((v+.32)/.32),e=k*k*(3-2*k);if(v>-.5)h+=ring(P.x,P.y,v)+hand(350+(P.x-350)*e,455+(P.y-455)*e,v>0&&v<.15?.84:1.05)}}
else if(t<E.ex){const u=t-E.ok;
 h+=`<div class=c2 style="height:150px;transform:scale(${pop(u)})"><div style="position:absolute;left:20px;top:17px;width:106px;height:74px">${key(0,0,106,'Esc',1,0,74)}</div><div class=tx style="position:absolute;left:134px;top:10px;font:800 64px/1.1 'M PLUS Rounded 1c'">ape</div><div class=tx style="position:absolute;left:0;right:0;top:99px;font-size:25px;color:#d8382f">逃げる・ぬけ出す</div></div>`}
else if(t<E.boss){const a=t-E.ex,ws=[['My',0],['cat',.2],['escaped',.45],['again!',.92]],x=150+a*125;
 h+=`<div class=c2 style="padding:12px 0 12px"><div class=tx style="font:800 26px/1.25 'M PLUS Rounded 1c'">${ws.map(([w,q])=>`<span style="color:${a>=q+.03?'#d8382f':'#1d1a2c'}">${w}</span>`).join(' ')}</div><div class=tx style="font-size:20px;margin-top:5px">うちのネコが、また<span style="color:#d8382f">逃げた</span>！</div></div>`;
 h+=`<img src=img/ebishi.webp style="position:absolute;width:130px;left:${x}px;top:${330-Math.abs(Math.sin(a*11))*20}px;transform:rotate(${Math.sin(a*11)*5}deg)">`}
else{const u=t-E.boss,go=E.go-E.boss,hit=u>.45?((u-.45)*6)%1:0,d=u>.45&&(u>go-.1?u<go+.12:hit<.4)?6:0,en=E.T-t;
 h+=`<div style="position:absolute;left:54px;top:${92-130*(1-Math.min(1,u/.2))}px;width:150px;height:110px"><div class="key r" style="left:0;top:${d}px;width:150px;height:110px;box-shadow:0 ${9-d}px 0 #14121f"><i style="font-size:54px;padding:16px 14px">Esc</i></div></div>`+(u>.3?hand(176,172+(d?0:-14),1):'')+(d?ring(176,172,hit*.1):'');
 if(u>.28&&u<go+.2)h+=`<div class=bub style="left:14px;top:246px;font-size:19px;transform:scale(${pop(u-.28)})">escape でござるー！</div>`;if(u<go+.1)for(const[a,b,q]of[[20,322,0],[10,345,.3],[112,318,.5]]){const k=(u*1.6+q)%1;h+=`<svg viewBox='0 0 20 28' style='position:absolute;left:${a}px;top:${b-k*16}px;width:16px;opacity:${1-k}'><path d='M10 2C16 11 18 15 18 19a8 8 0 0 1-16 0C2 15 4 11 10 2z' fill='#6fc3f2' stroke='#1d1a2c' stroke-width='2.5'/></svg>`}}
if(t>E.go+.06){const v=t-E.go-.06;for(let i=0;i<5;i++){const k=(v*2.2-i*.16);if(k>0&&k<1)h+=`<div style="position:absolute;left:${70-i*17}px;top:${452-k*16}px;width:${16+k*24}px;height:${16+k*24}px;border-radius:50%;background:#fff;border:3px solid #9fb6cc;opacity:${1-k}"></div>`}}
o.innerHTML=h}"""
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='site',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
still=[float(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=["--mute-audio"]);pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.add_init_script(INIT)
    pg.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith("data:") else r.abort())
    pg.goto(f"http://127.0.0.1:{sv.server_port}/yukigassen/?sns=1&preview=1&sd={SD}");pg.wait_for_function("!document.getElementById('startBtn').disabled")
    pg.add_style_tag(content=CSS)
    if not pg.evaluate("!!document.getElementById('ov')"): pg.evaluate("()=>{const d=document.createElement('div');d.id='ov';document.body.append(d)}")
    for t in (.5,2.6,4,6.6,7.8,9.5): pg.evaluate(DRAW,[t,E]);pg.evaluate("document.fonts.ready.then(()=>1)");pg.wait_for_timeout(200)
    pg.click("#startBtn");pg.wait_for_timeout(300)
    step=lambda:pg.evaluate("async()=>{__step();await new Promise(r=>setTimeout(r,3))}")
    O="f";shutil.rmtree(O,ignore_errors=True);os.makedirs(O);N=round(E['T']*30);done=set();bad=0;seen=0
    shutil.rmtree("t",ignore_errors=True);os.makedirs("t")
    for i in range(N):
        t=i/30;step();pg.evaluate("()=>document.querySelectorAll('#foes span').forEach(s=>s.classList.toggle('lg',s.textContent.length>8))")
        if t>=E['hit']-.6 and t<E['hit']: pg.evaluate("()=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()==='escape'),s=b&&b.querySelector('span');if(s){const r=s.getBoundingClientRect();window.__p={x:r.right-14,y:r.bottom-10}}}")
        if t>=E['hit'] and 'hit' not in done: done.add('hit');print('hit',pg.evaluate("()=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()==='escape');if(b){b.click();b.querySelector('span').style.background='#ffb39c'}return !!b}"))
        if t>=E['boss']-.45 and 'sk' not in done: done.add('sk');pg.evaluate("()=>{const s=document.getElementById('skip');s.onclick&&s.onclick()}")
        if E['q']+.75<=t<E['hit']-.05:
            n=pg.evaluate("()=>[...document.querySelectorAll('#foes button')].filter(b=>{const r=b.querySelector('span').getBoundingClientRect();return r.width>20&&r.left>=0&&r.right<=innerWidth&&+getComputedStyle(b).opacity>.9}).map(b=>b.textContent.trim())");seen+=1
            if len(set(n))!=3: bad+=1
        if t>=E['go']-.03: pg.evaluate('v=>{HERO.x=72-v*v*520-v*60}',max(0,t+1/30-E['go']))
        pg.evaluate(DRAW,[t,E])
        if still is None or any(abs(t-x)<.017 for x in still): pg.screenshot(path=(f"{O}/{i:04d}.jpg" if still is None else f"t/{i:04d}.jpg"),type="jpeg",quality=94)
    print("札3枚","NG" if bad or not seen else "OK",seen,bad);b.close()
if still: sys.exit()
z=Image.open("f/0000.jpg").convert("RGB")
for i in range(6): f=f"f/{N-7+i:04d}.jpg";Image.blend(Image.open(f).convert("RGB"),z,(i+1)/7).save(f,quality=94)
z.save(f"f/{N-1:04d}.jpg",quality=94)
SR=44100;M=int(SR*N/30);vo=np.zeros(M);fx=np.zeros(M)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
norm=lambda a,l=.12:a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def add(B,a,t,v=1):
    i=int(t*SR);n=min(len(a),M-i)
    if n>0:B[i:i+n]+=a[:n]*v
def tone(f,d,f2=None): n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-5*np.arange(n)/n)
def puff(d=.22): n=int(SR*d);x=np.random.default_rng(1).uniform(-1,1,n)*(1-np.arange(n)/n)**2;return np.convolve(x,np.ones(14)/14,"same")
click=lambda t,v=.5:(add(fx,puff(.05),t,v*1.5),add(fx,tone(1900,.04,900),t,v*.25),add(fx,tone(1300,.03,700),t+.09,v*.12))
for f,t in EV: add(vo,norm(rd(f)),t)
click(E['h2']+.55,.9)
for i in range(3): add(fx,tone(1050,.07),E['hit']-2.25+i*.75,.16)
add(fx,tone(420,.16,900),E['hit']+.05,.13);add(fx,puff(),E['ok'],.8)
for k,f in enumerate((660,880,1175)): add(fx,tone(f,.09 if k<2 else .25),E['ok']+.05+.08*k,.1)
for i in range(3): add(fx,tone(620,.1,900),E['ex']+.2+i*.5,.05)
for i,f in enumerate((147,139,131)): add(fx,tone(f*2,.25),E['boss']+i*.13,.12)
for i in range(5): click(E['boss']+.45+i/6,.45)
add(fx,tone(300,.35,1300),E['go'],.16);add(fx,puff(.3),E['go']+.05,.5)
bg=norm(rd("/home/claude/sns-images/scripts/bgm/"+os.environ.get("BGM","bgm_tangoro.wav")));bg=np.tile(bg,int(np.ceil(M/len(bg))))[:M]
duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
x=np.tanh((vo+fx+bg*.28*duck)*1.5)*.62;q=wave.open("x.wav","wb");q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((x*32767).astype("<i2").tobytes());q.close()
subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i","f/%04d.jpg","-i","x.wav","-af",f"loudnorm=I=-16:TP=-1.5,afade=t=out:st={N/30-.12}:d=0.12","-ar","44100","-t",str(N/30),"-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT],check=True);print(OUT,N/30)
