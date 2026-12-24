# 本物の雪合戦ゲームを1コマずつ動かして録る。使い方: rec_real.py 出力.mp4 / rec_real.py stills 0.1,2
import sys,os,json,subprocess,threading,http.server,functools
from playwright.sync_api import sync_playwright
import shutil
DAY=sys.argv.pop(1);C=json.load(open("days.json"))[DAY];BASE="/home/claude/nattan-works/sns-images/tangoro/2026-12-21/"
WORD,JA,PREV=C["en"],C["ja"],C["prev"][0]
HOOK=[C["grade"]+"の英単語"]+(os.environ["HK"].split("/") if os.environ.get("HK") else ["*英単語*で","敵を倒せ！"])+[0,C["end"]]
SITE="site_"+DAY;shutil.rmtree(SITE,ignore_errors=True);shutil.copytree("site",SITE,symlinks=True)
w=lambda i,e,j,x="It.",y="。":dict(id=i,word=e,ja=j,ex=x,exja=y)
json.dump({"sets":[{"from":"2020-01-01T00:00:00+09:00","game":"yukigassen","label":"a","words":[w("p",*C["prev"]),w("q",WORD,JA,C["ex"],C["exja"])]+[w(k,*d) for k,d in zip("abc",C["dec"])],"extra":[]}]},open(SITE+"/try/week.json","w"))
subprocess.run(["ffmpeg","-v","error","-y","-i",BASE+C["ev"],SITE+"/try/voice/q_e.mp3"],check=True)
exl=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",BASE+C["ev"]]))
sh=max(0,5.74+exl-6.95);T=dict(q=1.5,hit=4.45,got=6.95+sh,ask=8.95+sh,out=11.5+sh,dur=12.6+sh)
INIT="""(()=>{let sd=+(new URLSearchParams(location.search).get('sd')||7);Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1};window.__now=1000;window.__step=()=>{const f=cb;cb=null;window.__now+=1000/30;f&&f(window.__now);
 for(const a of document.getAnimations()){a.pause();a.currentTime=(a.currentTime||0)+1000/30}}})();"""
OV="""([t,T,H])=>{const o=document.getElementById('ov');let h='';const pop=u=>u<.14?.5+.62*u/.14:u<.26?1.12-.12*(u-.14)/.12:1;
 if(t<T.q){const e=t-(T.q-.16),s=e>0?Math.max(0,1.1*(1-(e/.16)**2)):1+.06*Math.max(0,1-Math.abs(t-.36)/.14);h+=`<div id=hook style="transform:scale(${s})"><div class=t>${H[0]}</div>${[H[1],H[2]].map((x,i)=>{const c=window.__mc||(window.__mc=document.createElement('canvas').getContext('2d'));c.font='100px "Mochiy Pop One"';const w=c.measureText(x.replace(/\*/g,'')).width,z=Math.min(i?62:66,318/w*100);return `<div class=b style="font-size:${z}px;-webkit-text-stroke-width:${Math.min(15,z*.25)}px">${x.replace(/\*(.+?)\*/g,'<b>$1</b>')}</div>`}).join('')}</div>`}
 const cdr=(z,n)=>{if(t>=z-n&&t<z){const u=t-z+n,f=u%1;h+=`<div id=cd style="--p:${(1-f)*360}deg"><i>${n-Math.floor(u)}</i></div>`}};cdr(T.hit,3);
 if(t>=T.got&&t<T.ask)h+=`<div class="bub" style="top:254px;transform:scale(${pop(t-T.got)})">あれ？覚えちゃった<br>でござる！</div>`;
 if(t>=T.ask&&t<T.out)h+=`<div class=card style="top:92px;transform:scale(${pop(t-T.ask)})"><div class=pill>友だちにも出してみて 👀</div><div class="pill g">わからなかったら保存 📌</div></div><img class=own src=img/hochan.webp style="transform:translateY(${-Math.abs(Math.sin((t-T.ask)*5))*9}px)"><div class=bub style="left:auto;right:112px;top:252px;font-size:18px;transform:scale(${pop(t-T.ask-.1)})">見返すホー！</div>`;
 const hand=(x,y,sc,op)=>`<svg viewBox="0 0 60 72" style="position:absolute;left:${x-19}px;top:${y-6}px;width:66px;height:79px;z-index:9;opacity:${op};transform-origin:20px 8px;transform:scale(${sc})"><path d="M14 9a6.500 6.500 0 0 1 13 0v22l3-1a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 5v11c0 11-7 18-18 18-9 0-13-4-17-11L5 43c-3-5 3-10 7-6l2 2z" fill="#fff" stroke="#1d1a2c" stroke-width="3.500" stroke-linejoin="round"/><path d="M30 33v8M37 36v7" stroke="#1d1a2c" stroke-width="2.500" stroke-linecap="round"/></svg>`;
 const ring=(x,y,u)=>u<0||u>.45?'':[0,.1].map(d=>{const v=Math.max(0,u-d)/.35;return v>1?'':`<div style="position:absolute;z-index:8;left:${x-46}px;top:${y-46}px;width:92px;height:92px;border-radius:50%;border:6px solid #ff5a3c;opacity:${1-v};transform:scale(${.25+v*.95})"></div>`}).join('');
 const tapAt=(p,t0,from)=>{if(!p)return;const u=t-t0,e=k=>k*k*(3-2*k);let q=p,sc=1.08,op=1;if(u<0){if(u<-.95)return;const k=e(Math.min(1,Math.max(0,(u+.32)/.32)));q={x:from.x+(p.x-from.x)*k,y:from.y+(p.y-from.y)*k};op=Math.min(1,(u+.95)/.15);sc=1.08-.0*k}else{sc=u<.16?.84:u<.3?.84+.24*(u-.16)/.14:1.08;op=u>.55?Math.max(0,1-(u-.55)/.2):1;if(!op)return}h+=ring(p.x,p.y,u)+hand(q.x,q.y,sc,op)};
 tapAt(window.__p0,-.1,{x:0,y:0});tapAt(window.__p1,T.hit,{x:300,y:560});
 const press=(w,a)=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()===w),s=b&&(b.querySelector('span')||b);if(!s)return;s.style.setProperty('background',a?'#ffb39c':'','important');s.style.setProperty('border-color',a?'#d8382f':'','important');s.style.setProperty('color',a?'#1d1a2c':'','important');s.style.setProperty('opacity',a?'1':'','important')};
 for(const b of document.querySelectorAll('#foes button')){const x=b.textContent.trim();if((x===window.__w1&&t>=T.hit+1.15&&t<T.out+.5))b.style.setProperty('visibility','hidden','important')}
 if(window.__w0)press(window.__w0,t<.7);if(t>=T.hit&&t<T.hit+.6)press(window.__w1,true);
 if(t>=T.out+.12)h+=`<div class=bub style="left:18px;right:auto;top:232px;font-size:19px;transform:scale(${pop(t-T.out-.12)})">${H[4]}</div>`;
 o.innerHTML=h;document.getElementById('ask').style.visibility=(t<T.q||(t>=T.ask&&t<T.out))?'hidden':'visible';
 document.querySelector('#prize').style.visibility='hidden';}"""
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=s.serve_forever,daemon=True).start()
still=[float(x) for x in sys.argv[2].split(",")] if sys.argv[1]=="stills" else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--autoplay-policy=no-user-gesture-required","--mute-audio"])
    pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.add_init_script(INIT)
    pg.goto(f"http://127.0.0.1:{s.server_port}/yukigassen/?sns=1&preview=1&sd="+os.environ.get("SD",str(C["sd"])))
    pg.wait_for_function("!document.getElementById('startBtn').disabled")
    pg.evaluate("Promise.all([document.fonts.load('20px \"Mochiy Pop One\"','あれ？覚えちゃったでござる見返すホー英単語ゲームで、敵を倒せ！'+'分かる？忘れる人へすぐ秒言えるこの中1「かんたんな」単語昨日もう'+document.body.textContent),document.fonts.load('800 20px \"M PLUS Rounded 1c\"','今日の英単語中2の分かる忘れた人へすぐこれ1秒で言える友だちにも出してみてわからなかったら保存'+document.body.textContent),document.fonts.load('30px \"Noto Color Emoji\"','👀📌')])")
    pg.click("#startBtn");pg.wait_for_timeout(300)
    step=lambda:pg.evaluate("async()=>{__step();await new Promise(r=>setTimeout(r,3))}")
    pos=lambda v,w:pg.evaluate("([v,w])=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()===w),s=b&&(b.querySelector('span')||b),o=document.getElementById('ov').getBoundingClientRect();if(s){const r=s.getBoundingClientRect();window[v.replace('p','w')]=w;window[v]={x:r.right-o.left-14,y:r.bottom-o.top-10}}}",[v,w])
    click=lambda w:pg.evaluate("w=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()===w);if(b)b.click();return !!b}",w)
    skip=lambda:pg.evaluate("document.getElementById('skip').onclick&&document.getElementById('skip').onclick()")
    for i in range(130): step()
    mis=pg.evaluate("p=>[...document.querySelectorAll('#foes button')].map(b=>b.textContent.trim()).find(x=>x!==p)",PREV)
    pos("__p0",mis if C["open"]=="miss" else PREV)
    print("open",C["open"],click(mis if C["open"]=="miss" else PREV))
    for i in range(8 if C["open"]=="miss" else 4): step()
    if not still: f=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",sys.argv[1]],stdin=subprocess.PIPE)
    done=set();last=None;k=0;seen3=0;bad=0
    def once(n,t0,fn):
        if t>=t0 and n not in done: done.add(n);r=fn();print(round(t,2),n,r)
    for i in range(int(T["dur"]*30)):
        t=i/30
        if T["hit"]-1.2<t<T["hit"]: pos("__p1",WORD)
        once("skip1",.72 if C["open"]=="miss" else 1.17,skip);once("hit",T["hit"],lambda:click(WORD));once("skip3",T["out"]-.07,skip)
        step()
        pg.evaluate("""([ja,en])=>{const a=document.getElementById('ask'),q=document.getElementById('q'),x=document.getElementById('ex'),f=(e,v)=>e.style.setProperty('font-size',v+'px','important');
          if(!a.className&&q.textContent===ja)q.innerHTML='「'+ja+'」<u>は英語で？</u>';
          if(q.querySelector('u'))f(q,Math.min(32,238/(ja.length+5.3)));else if(a.className==='ok'&&q.textContent.includes(en))f(q,Math.min(31,236/(en.length*.62+.4+ja.length)));else f(q,Math.min(30,236/q.textContent.length));
          const n=x.textContent?x.querySelector('span')?.textContent.length||1:1;f(x,Math.max(15,Math.min(23,238/(n*.55))));}""",[JA,WORD])
        pg.evaluate(OV,[t,T,HOOK])
        st=pg.evaluate("[document.getElementById('lead').textContent,document.getElementById('q').textContent,[...document.querySelectorAll('#foes span')].map(x=>x.textContent).join('/'),document.querySelectorAll('#ex b.on').length?1:0]")
        if T["hit"]-2.5<=t<T["hit"]-.05: # 問題の場面で、札が3枚とも見えているか（2026-12-22 本人「選択肢が足りないよ」）
            n=pg.evaluate("""()=>[...document.querySelectorAll('#foes button')].filter(b=>{const s=b.querySelector('span'),c=getComputedStyle(s),r=s.getBoundingClientRect();return c.visibility==='visible'&&+c.opacity>.9&&+getComputedStyle(b).opacity>.9&&s.textContent.trim()&&r.width>20&&r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight}).map(b=>b.textContent.trim())""")
            seen3+=1
            if len(set(n))!=3 or WORD not in n: print("ERR 札が3枚見えていない",round(t,2),n);bad=1;break
        if st!=last: last=st;print("  ",round(t,2),st)
        if still:
            if k<len(still) and t>=still[k]-1e-6: pg.screenshot(path=f"r{k:02d}.jpg",type="jpeg",quality=92);k+=1
        else: f.stdin.write(pg.screenshot(type="jpeg",quality=92))
    if not still: f.stdin.close();print("ffmpeg",f.wait())
    b.close()
    print("札の確認","NG" if bad or not seen3 else "OK",seen3)
if bad or not seen3:
    if not still and os.path.exists(sys.argv[1]): os.remove(sys.argv[1]) # NGの動画は残さない
    sys.exit(1)
