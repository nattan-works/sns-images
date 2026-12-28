# 本物のゲームを時計を止めて1コマずつ録る。使い方: rec.py 1231|0103（site/＝アプリの公開ファイル、nm/＝npmのフォント）
# 出力: g1231/ か g0103/ に 0000.jpg〜 と log.json（問題が出た時刻 ask・選んだ時刻 pick・正解 ok・鳴った音）
import sys,os,json,threading,http.server,shutil,subprocess,datetime
from playwright.sync_api import sync_playwright
K=sys.argv[1];O="g"+K;shutil.rmtree(O,ignore_errors=True);os.makedirs(O);P=os.path.abspath("site");NM=os.path.abspath("nm")
D={"1231":dict(url="/game/index.html?selftest=1&scene=ichi&ichi=toshi",day=(2026,12,31,20),en="midnight",ja="真夜中",ex="We stayed up until midnight.",exja="ぼくたちは真夜中まで起きていた。",dec=[("tonight","今夜"),("minute","分")],seed=7),
"0103":dict(url="/ikidomari/index.html?selftest=1&ichi=hatsu",day=(2027,1,3,12),en="promise",ja="約束",ex="I always keep my promises.",exja="ぼくはいつも約束を守ります。",dec=[("surprise","驚き"),("practice","練習"),("present","贈り物")],seed=11)}[K]
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p): p=p.split("?")[0];return NM+p[3:] if p.startswith("/nm/") else P+p
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();B=f"http://127.0.0.1:{sv.server_port}"
W=[dict(id=i+1,word=w,alt=[],audio=None,example_en=e,example_ja=j,example_seq=1,meanings=[dict(pos="",ja=m)]) for i,(w,m,e,j) in enumerate([(D["en"],D["ja"],D["ex"],D["exja"])]+[(a,b,"","") for a,b in D["dec"]])]
INIT="""(()=>{let sd=SEED;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};localStorage.setItem('tango-bgm-level','0');
window.LOG={beep:[],audio:[]};window.T0=null;const now=()=>performance.now()/1000;
window.Audio=class{constructor(s){this.src=s;this.duration=.9;this.t=null;this.muted=false}set currentTime(v){this.t=null}get currentTime(){return this.t==null?0:Math.min(this.duration,now()-this.t)}pause(){this.t=null;clearTimeout(this.h)}
 play(){if(!this.muted&&T0!=null)LOG.audio.push({src:this.src,t:now()-T0});this.t=now();this.h=setTimeout(()=>this.onended&&this.onended(),this.duration*1000);return Promise.resolve()}};
window.AudioContext=window.webkitAudioContext=class{constructor(){this.state='running';this.destination={}}get currentTime(){return now()}resume(){}createGain(){const g={gain:{value:1,setValueAtTime(v){g.v=v},exponentialRampToValueAtTime(){},linearRampToValueAtTime(){}},connect:x=>x};return g}
 createOscillator(){const o={frequency:{value:0,setValueAtTime(){}},connect(g){o.g=g;return g},start(t){o.t=t},stop(t){if(T0!=null)LOG.beep.push({f:o.frequency.value,t:o.t-T0,d:t-o.t,type:o.type,v:o.g.v||0})}};return o}}})();""".replace("SEED",str(D["seed"]))
CSS={"1231":"""#quitBtn,#lineBtn,#bgmBtn,#pad,#tip,#status,#place{display:none!important}#msg{min-height:0!important;height:112px;bottom:70px!important;font-size:22px!important;line-height:1.5!important}#msg .next{display:none!important}#msgText .en{font-size:1.2em}
#menu{bottom:206px!important;min-width:62%!important}#menu button{font-size:26px!important;min-height:42px!important;padding:3px 6px 3px 34px!important}""",
"0103":"""#bgmBtn,#quit,#line,#pad,#status,#ask,#card{display:none!important}.tag{font-size:21px!important;padding:5px 9px!important}"""}[K]
HAND="""<svg id=vh viewBox="0 0 60 70" style="position:absolute;width:58px;z-index:30;display:none;filter:drop-shadow(0 3px 2px rgba(0,0,0,.4))"><path d="M22 34V11a6 6 0 0 1 12 0v18l14 3q8 2 7 11l-2 14q-1 9-10 9H29q-6 0-9-5L8 43q-3-5 1-8t8 1z" fill="#ffe3c7" stroke="#1d1a2c" stroke-width="3.5" stroke-linejoin="round"/></svg>"""
POINT="""([r,w,sel])=>{const b=[...document.querySelectorAll(sel)].find(x=>x.textContent===w);if(!b){document.getElementById('vh').style.display='none';return}const B=document.getElementById('box').getBoundingClientRect(),q=b.getBoundingClientRect(),h=document.getElementById('vh'),k=Math.min(1,Math.max(0,(.4-r)/.3)),e=k*k*(3-2*k);h.style.display=r<.4&&r>-.12?'block':'none';h.style.left=q.left-B.left+q.width*.55+(1-e)*50+'px';h.style.top=q.top-B.top+q.height*.5+(1-e)*110+'px'}"""
def api(r):
    u=r.request.url
    if "try-words" in u: r.fulfill(json=dict(words=W))
    elif "try-ranges" in u: r.fulfill(json=dict(ranges=[]))
    else: r.fulfill(status=401,json={})
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_context(viewport=dict(width=360,height=640),device_scale_factor=3).new_page();pg.on("pageerror",lambda e:print("ERR",e));pg.route("**/api/**",api)
    pg.route("**/fonts.googleapis.com/**",lambda r:r.fulfill(content_type="text/css",body=f"@import url({B}/nm/@fontsource/dotgothic16/index.css);@import url({B}/nm/@fontsource/dotgothic16/japanese-400.css);"))
    t0=datetime.datetime(*D["day"]);pg.clock.install(time=t0);pg.add_init_script(INIT);pg.goto(B+D["url"]);pg.clock.pause_at(t0+datetime.timedelta(minutes=1))
    def run(ms,w=15): pg.clock.run_for(ms);pg.wait_for_timeout(w)
    for _ in range(20): run(50,20)
    pg.add_style_tag(content=CSS);pg.evaluate("h=>document.getElementById('box').insertAdjacentHTML('beforeend',h)",HAND)
    pg.evaluate("t=>document.fonts.load('20px \"DotGothic16\"',t)",open(P+D["url"].split("?")[0]).read()+json.dumps(W,ensure_ascii=False));pg.wait_for_timeout(1500)
    n=0;L=dict(ask=None,pick=None,ok=None)
    def snap():
        global n;open(f"{O}/{n:04d}.jpg","wb").write(pg.screenshot(type="jpeg",quality=93));n+=1;pg.clock.run_for(33 if n%3 else 34)
    if K=="1231":
        pg.click("#startBtn");[run(33) for _ in range(12)]
        print(pg.evaluate("""w=>{const t=__t,S=t.S,N=t.NPCS,i=Math.max(0,N.findIndex(n=>n.x>50&&n.x<112)),n=N[i],k=S.assign.findIndex(a=>a&&a.w===w);[S.assign[i],S.assign[k]]=[S.assign[k],S.assign[i]];S.ebi=-1;window.__n=n;S.y=n.y+34;S.x=n.x;S.dir='u';S.trail=[];S.steps=[];S.cam=null;return [n.kind,n.x,n.y,N.map(n=>[n.kind,n.x|0,n.y|0])]}""",D["en"]))
        pg.evaluate("T0=performance.now()/1000");st="walk"
        while n<400:
            t=n/30;s=pg.evaluate("({talk:__t.S.talking,menu:document.getElementById('menu').classList.contains('on'),msg:document.getElementById('msgText').textContent,excl:__t.S.excl})")
            if st=="walk":
                if s["talk"]: st="excl"
                else: pg.evaluate("()=>{const S=__t.S,n=__n;S.keys.clear();const dx=n.x-S.x;S.keys.add(Math.abs(dx)>3?(dx<0?'l':'r'):'u')}")
            if st=="excl" and not s["excl"] and s["msg"]: pg.evaluate("document.getElementById('msg').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))")
            if s["menu"] and L["ask"] is None: L["ask"]=t;L["pick"]=max(t,2.0)+3.05;st="ask"
            if L["pick"]:
                pg.evaluate(POINT,[L["pick"]-t,D["en"],"#menu button"])
                if st=="ask" and t>=L["pick"]: pg.evaluate("w=>[...document.querySelectorAll('#menu button')].find(x=>x.textContent===w).click()",D["en"]);st="ok";L["ok"]=t
                if L["ok"] and (a:=pg.evaluate("LOG.audio.length?LOG.audio[0].t:0")) and t>a+.85: break
            snap()
    else:
        pg.click("#go");[run(33) for _ in range(6)]
        print(pg.evaluate("""w=>{const t=__t,S=t.S;let k=-1,c=0;for(;c<4000;c++){t.theme(2);k=t.SEG.findIndex((s,i)=>i>0&&s.q.w===w&&s.ways.length===3&&Math.abs(s.ways.find(x=>x.ok).x-s.cx)<30);if(k>0&&t.SEG[k].ways.every(x=>x.word.w!=='present'))break}
          const s=t.SEG[k];S.k=k;S.x=s.cx;S.y=s.J+66;S.trail=[];S.steps=[];S.cam=null;S.fog=s.fog;t.OBS.length=0;window.__i=s.ways.findIndex(x=>x.ok);return [k,c,s.ways.map(x=>[x.word.w,x.x,x.ok])]}""",D["en"]))
        run(33);run(33);pg.evaluate("T0=performance.now()/1000");L["ask"]=.9;L["pick"]=2.0+3.05;went=False
        while n<400:
            t=n/30;s=pg.evaluate("({x:__t.S.x,y:__t.S.y,k:__t.S.k})");k0=s["k"] if n==0 else k0
            if t<.6: pg.evaluate("t=>{const S=__t.S;S.keys.clear();if(S.y>__t.SEG[S.k].J+26)S.keys.add('u')}",t)
            elif not went: pg.evaluate("__t.S.keys.clear()")
            pg.evaluate(POINT,[L["pick"]-t,D["en"],".tag"])
            if t>=L["pick"] and not went: went=True;pg.evaluate("()=>{__t.goto(__i);__t.S.auto.sp=135}")
            if s["k"]!=k0 and L["ok"] is None: L["ok"]=t
            if L["ok"] and (a:=pg.evaluate("LOG.audio.length?LOG.audio[0].t:0")) and t>a+.85: break
            snap()
    L.update(n=n,**pg.evaluate("LOG"));json.dump(L,open(O+"/log.json","w"));print({k:v for k,v in L.items() if k!="beep"},len(L["beep"]));b.close()
