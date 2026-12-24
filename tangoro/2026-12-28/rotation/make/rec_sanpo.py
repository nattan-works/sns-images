# 「まちあるき」（たんごろうと散歩）を、時計を止めて1コマずつ録る。使い方: rec_sanpo.py たんごろうアプリの public フォルダ node_modules 日.json [場面 machi/yama/ichi]
# 出だしは町を歩いている画面に hook の言葉を乗せる（LEAD 秒。2026-12-24 本人「ゲームの画面からスタート」）
# 出力: json の game フォルダに 0000.jpg〜 と log.json（問題が出た時刻・選んだ時刻・鳴った音・読んだ声）
import sys,os,json,threading,http.server,shutil,subprocess,glob
from playwright.sync_api import sync_playwright
P,NM,DAY=sys.argv[1:4];SCN=sys.argv[4] if len(sys.argv)>4 else "machi";C=json.load(open(DAY));O=C["game"];shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        p=p.split("?")[0]; return (NM+p[3:]) if p.startswith("/nm/") else P+p
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
W=[dict(id=i+1,word=w,alt=[],audio=None,example_en=e,example_ja=j,example_seq=1,meanings=[dict(pos="",ja=m)]) for i,(w,m,e,j) in enumerate([(C["en"],C["ja"]," ".join(C["ex"]),C["exja"])]+[(a,b,"","") for a,b in C["dec"]])]
LEAD=1.75
dur=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
AUD={f"/audio/en/{C['en']}{x}.mp3":dur(f"{P}/audio/en/{C['en']}{x}.mp3") for x in ("","_e1")}
INIT="""(()=>{let sd=SEED;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};localStorage.setItem('tango-bgm-level','3');
const D=AUD;window.LOG={beep:[],audio:[]};window.T0=null;const now=()=>performance.now()/1000;
window.Audio=class{constructor(s){this.src=s;this.duration=D[s]||.1;this.t=null;this.muted=false}set currentTime(v){this.t=null}get currentTime(){return this.t==null?0:Math.min(this.duration,now()-this.t)}pause(){this.t=null;clearTimeout(this.h)}
 play(){if(!this.muted&&T0!=null)LOG.audio.push({src:this.src,t:now()-T0});this.t=now();this.h=setTimeout(()=>this.onended&&this.onended(),this.duration*1000);return Promise.resolve()}};
window.AudioContext=window.webkitAudioContext=class{constructor(){this.state='running';this.destination={}}get currentTime(){return now()}resume(){}createGain(){const g={gain:{value:1,setValueAtTime(v){g.v=v},exponentialRampToValueAtTime(){},linearRampToValueAtTime(){}},connect:x=>x};return g}
 createOscillator(){const o={frequency:{value:0,setValueAtTime(){}},connect(g){o.g=g;return g},start(t){o.t=t},stop(t){if(T0!=null)LOG.beep.push({f:o.frequency.value,t:o.t-T0,d:t-o.t,type:o.type,v:o.g.v||0})}};return o}}})();""".replace("SEED",str(C["seed"])).replace("AUD",json.dumps(AUD))
CSS="""#quitBtn,#lineBtn,#bgmBtn,#pad,#tip,#status,#place{display:none!important}#msg{min-height:0!important;height:148px;bottom:44px!important;font-size:24px!important;line-height:1.5!important}#msgText .dim{font-size:20px}#msgText .en{font-size:1.12em}#msgText .kara{font-size:23px;white-space:nowrap}#menu{bottom:206px!important;min-width:60%!important}#menu button{font-size:27px!important;min-height:50px!important;padding:6px 6px 6px 34px!important}
#vb{position:absolute;left:0;right:0;top:30px;text-align:center;z-index:20}#vb b{display:inline-block;background:#1d1a2c;color:#fff;font:800 14px/1 "M PLUS Rounded 1c";padding:6px 16px;border-radius:99px}
#vcd{position:absolute;right:14px;top:58px;width:52px;height:52px;border-radius:50%;border:3px solid #1d1a2c;display:none;place-items:center;z-index:20}#vcd i{font:400 24px/1 "Mochiy Pop One";width:36px;height:36px;border-radius:50%;background:#fff;color:#d8382f;display:grid;place-items:center}
#hk{position:absolute;left:0;right:0;top:50px;text-align:center;z-index:25;font-family:'Mochiy Pop One'}#hk img{filter:drop-shadow(0 4px 0 rgba(29,26,44,.25))}#hk div{line-height:1.13;white-space:nowrap;color:#fff;-webkit-text-stroke:15px #14121f;paint-order:stroke fill;filter:drop-shadow(0 4px 0 #14121f)}#hk b{font-weight:400;color:#ffe100}
#vh{position:absolute;width:58px;z-index:30;display:none;filter:drop-shadow(0 3px 2px rgba(0,0,0,.4))}"""
def api(r):
    u=r.request.url
    if "try-words" in u: r.fulfill(json=dict(words=W))
    elif "try-ranges" in u: r.fulfill(json=dict(ranges=[]))
    else: r.fulfill(status=401,json={})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");x=b.new_context(viewport=dict(width=360,height=640),device_scale_factor=3);pg=x.new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.route("**/api/**",api)
    pg.route("**/fonts.googleapis.com/**",lambda r:r.fulfill(content_type="text/css",body="".join(f"@import url(/nm/@fontsource/{f});" for f in ("dotgothic16/index.css","mochiy-pop-one/index.css","m-plus-rounded-1c/800.css")).replace("url(/","url(http://127.0.0.1:%d/"%sv.server_port)))
    pg.route("**/fonts.gstatic.com/**",lambda r:r.abort())
    import datetime;pg.clock.install(time=datetime.datetime(2026,12,26,12));pg.add_init_script(INIT)
    pg.goto(f"http://127.0.0.1:{sv.server_port}/game/index.html?selftest=1&scene={SCN}")
    pg.clock.pause_at(datetime.datetime(2026,12,26,12,1))
    for _ in range(20): pg.clock.run_for(50);pg.wait_for_timeout(20)
    pg.add_style_tag(content=CSS)
    pg.evaluate("""([t,s])=>{const b=document.getElementById('box');b.insertAdjacentHTML('beforeend',`<div id=vb><b>${t}</b></div><div id=vcd><i></i></div><svg id=vh viewBox="0 0 60 70"><path d="M22 34V11a6 6 0 0 1 12 0v18l14 3q8 2 7 11l-2 14q-1 9-10 9H29q-6 0-9-5L8 43q-3-5 1-8t8 1z" fill="#ffe3c7" stroke="#1d1a2c" stroke-width="3.5" stroke-linejoin="round"/></svg>`);
      return Promise.all(['20px "DotGothic16"','20px "Mochiy Pop One"','800 20px "M PLUS Rounded 1c"'].map(f=>document.fonts.load(f,s)))}""",[C["badge"],json.dumps(C,ensure_ascii=False)+open(P+"/game/index.html").read()])
    pg.wait_for_timeout(1500);pg.click("#startBtn")
    for _ in range(12): pg.clock.run_for(33);pg.wait_for_timeout(15)
    # 今日の単語を、町の「？」の1つに置き、たんごろうをその少し手前から歩かせる
    info=pg.evaluate("""async([w,lead,H,FACE])=>{const t=__t,S=t.S,N=t.NPCS,c=N.map((n,i)=>[n,i]).filter(([n])=>n.x>50&&n.x<112&&n.y<t.H-74-46*(lead+.1)-8).sort((a,b)=>b[0].y-a[0].y)[0]||[N[0],0],[n,i]=c,k=S.assign.findIndex(a=>a.w===w);[S.assign[i],S.assign[k]]=[S.assign[k],S.assign[i]];S.ebi=-1;
      window.__n=n;const d=46*(lead+.35);S.y=Math.min(t.H-74,n.y+d);S.x=n.x<80?n.x+15:n.x-15;S.dir='u';S.trail=[];S.steps=[];S.cam=null;
      const m=document.createElement('canvas').getContext('2d');m.font='100px "Mochiy Pop One"';document.getElementById('box').insertAdjacentHTML('beforeend','<div id=hk>'+H.map((x,i)=>{const z=Math.min(i?62:66,318/m.measureText(x.replace(/\\*/g,'')).width*100);return `<div style="font-size:${z}px;-webkit-text-stroke-width:${Math.min(15,z*.25)}px">${x.replace(/\\*(.+?)\\*/g,'<b>$1</b>')}</div>`}).join('')+'<img src="/emoji/'+(FACE)+'.webp" style="position:fixed;left:10px;bottom:-6px;width:150px"></div>');await document.querySelector('#hk img').decode();
      return [i,n.kind,n.x,n.y,S.x,S.y,t.H,N.map(n=>[n.kind,n.x,n.y])]}""",[C["en"],LEAD,C["hook"],C.get("face","smile")]);print(info)
    pg.evaluate("T0=performance.now()/1000;window.__off=T0");st="walk";ask=pick=None;done=None;n=0
    while n<600:
        t=n/30
        s=pg.evaluate("({talk:__t.S.talking,menu:document.getElementById('menu').classList.contains('on'),msg:document.getElementById('msgText').textContent,excl:__t.S.excl,done:__t.S.done.size,sung:document.querySelectorAll('.kara .sung').length,ks:document.querySelectorAll('.kara span').length})")
        if t>=LEAD: pg.evaluate("document.getElementById('hk').style.display='none'")
        if st=="walk":
            if s["talk"]: st="excl"
            else: pg.evaluate("()=>{const S=__t.S,n=__n;S.keys.clear();const dx=n.x-S.x,dy=n.y-S.y;if(Math.abs(dy)>2)S.keys.add(dy<0?'u':'d');else S.keys.add(dx<0?'l':'r')}")
        if st=="excl" and not s["excl"] and s["msg"]: pg.evaluate("document.getElementById('msg').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))")
        if s["menu"] and ask is None: ask=t;pick=t+3.05;st="ask"
        if st=="ask":
            pg.evaluate("""([r,w,go])=>{const c=document.getElementById('vcd');c.style.display=r>0&&r<=3?'grid':'none';c.style.background=`conic-gradient(#d8382f ${(r%1)*360}deg,#fff 0)`;c.firstChild.textContent=Math.ceil(r);
              const b=[...document.querySelectorAll('#menu button')].find(x=>x.textContent===w),B=document.getElementById('box').getBoundingClientRect(),q=b.getBoundingClientRect(),h=document.getElementById('vh'),k=Math.min(1,Math.max(0,(.4-r)/.3)),e=k*k*(3-2*k);h.style.display=r<.4?'block':'none';h.style.left=q.left-B.left+90+(1-e)*50+'px';h.style.top=q.top-B.top+16+(1-e)*120+'px';if(go)b.click()}""",[pick-t,C["en"],t>=pick]);
            if t>=pick: st="ok"
        if st=="ok" and t>pick+.3: pg.evaluate("document.getElementById('vh').style.display='none'")
        if s["ks"] and s["sung"]==s["ks"] and done is None: done=t
        if done is not None and t>done+.3: break
        open(f"{O}/{n:04d}.jpg","wb").write(pg.screenshot(type="jpeg",quality=92));n+=1
        pg.clock.run_for(33 if n%3 else 34)
    L=pg.evaluate("LOG");json.dump(dict(n=n,ask=ask,pick=pick,**L),open(O+"/log.json","w"));print("frames",n,"ask",ask,"pick",pick,"audio",L["audio"],"beeps",len(L["beep"]));b.close()
