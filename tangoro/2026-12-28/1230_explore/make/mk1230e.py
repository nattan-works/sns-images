# 12/30 explore（事件でござる！）。snack 版の単語だけを変えた。本物のゲームの絵（/jiken/ の scene）を時刻ごとに描いて録る。 python3 mk1230.py [test]
import os,sys,json,subprocess,shutil,wave,http.server,threading,functools
import numpy as np
from playwright.sync_api import sync_playwright
W=os.path.dirname(os.path.abspath(__file__));os.chdir(W)
s=open("p/jiken.html").read()
a="boot();\n}</script>";assert s.count(a)==1
s=s.replace(a,"window.__scene=(x,G,t)=>{c=x;scene(G,t)};\n}</script>")
# オチ用：洞くつの目の正体（ゲームの絵のほーちゃん）が飛び出して、2人がおどろく
for a,b,n in (("if(GYO)m='shock'","if(GYO||window.__od)m='shock'",3),(" else if(d){el(180,250,"," else if(window.__pop!=null){const k=window.__pop,o=window.__od;window.__od=0;ho(196,292+k*34,.5+1.4*k,'happy',t);window.__od=o}else if(d){el(180,250,",1)):
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
fonts="".join(f'<link rel=stylesheet href="/node_modules/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","dela-gothic-one/index","m-plus-rounded-1c/700","m-plus-rounded-1c/900","m-plus-rounded-1c/japanese-900"))
s=s.replace("<main>","<main style='display:none'>",1).replace('<script src="/game/nokori.js"></script>','')
css="""<style>body{margin:0;background:#d9c08c;overflow:hidden}#F{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden;font-family:"Mochiy Pop One";color:#1d1a33}
#F canvas{position:absolute;inset:0;width:1080px;height:1920px;aspect-ratio:auto}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:30px #14142b;paint-order:stroke fill;line-height:1.15;white-space:nowrap}.y{color:#ffe600}
.bd{position:absolute;left:50%;translate:-50% 0;top:278px;background:#14142b;color:#fff;font-size:42px;border-radius:40px;padding:8px 38px;white-space:nowrap}
.ask{position:absolute;left:150px;width:780px;top:618px;height:112px;line-height:100px;background:#fffaf0;border:5px solid #1d1a33;border-radius:26px;text-align:center;font-size:62px}
.ch{position:absolute;top:746px;width:304px;height:136px;background:#fffaf0;border:7px solid #1d1a33;border-radius:26px;text-align:center;line-height:120px;font:900 54px/120px "M PLUS Rounded 1c";white-space:nowrap}.ch i{font:normal 46px "Mochiy Pop One";color:#d8342c;margin-right:10px}
.on{background:#ffe45c;border-color:#d8342c;border-width:12px;line-height:110px}.ng{background:#cfc6b2;color:#6b6577}.ng::after{content:"";position:absolute;left:10px;right:10px;top:56px;height:14px;border-radius:9px;background:#d8342c;rotate:-10deg}
.inc{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 45%,#e2453a 0 10deg,#b91f1f 10deg 20deg)}
.card{position:absolute;left:50%;translate:-50% 0;background:#fffaf0;border:7px solid #1d1a33;border-radius:30px;padding:12px 40px;text-align:center;white-space:nowrap;font:900 74px/1.25 "M PLUS Rounded 1c"}
.bb{position:absolute;background:#fffaf0;border:7px solid #1d1a33;border-radius:40px;padding:16px 30px;font-size:48px;line-height:1.3;text-align:center;white-space:nowrap}
</style><div id=F><canvas id=K width=1080 height=1920></canvas><div id=O></div></div>
<script>
const HAND=(x,y)=>`<svg viewBox="0 0 60 70" style="position:absolute;width:150px;left:${x}px;top:${y}px;filter:drop-shadow(0 6px 4px #0006)"><path d="M22 34V11a6 6 0 0 1 12 0v18l14 3q8 2 7 11l-2 14q-1 9-10 9H29q-6 0-9-5L8 43q-3-5 1-8t8 1z" fill="#f8d13a" stroke="#1d1a2c" stroke-width="3.5" stroke-linejoin="round"/></svg>`;
const pop=u=>u<0?0:u<.12?u/.12*1.14:u<.2?1.14-(u-.12)/.08*.14:1,cl=(x,a,b)=>Math.min(b,Math.max(a,x));
const T=(x,y,z,c='',k=1)=>`<div class="t ${c}" style="top:${y}px;font-size:${z}px;scale:${k}">${x}</div>`,X=[64,388,712],CH=(i,w,c='')=>`<div class="ch ${c}" style="left:${X[i]}px"><i>${'アイウ'[i]}</i>${w}</div>`,BD='<div class=bd>高校の英単語</div>';
window.draw=(t,E,yt)=>{const x=document.getElementById('K').getContext('2d');let g,h='',off=330;window.__pop=null;window.__od=0;
 const G=(phase,bad,gt,n=0)=>({phase,q:'explore',bad,t:gt,n});
 if(t<E.walk){g=G('ask',0,0);const k=cl(t/1.9,0,1),e=k*k*(3-2*k),on=t>=1.98;
  h=BD+T('知らない単語、',352,116)+T('とりあえず<span class=y>ウ</span>。',480,116)+`<div class=ask>「探検する」は英語で？</div>`+CH(0,'export')+CH(1,'explore')+CH(2,'explode',on?'on':'')+HAND(820+(1-e)*90,856+(1-e)*470+(on&&t<2.08?-10:0))}
 else if(t<E.inc){const u=(t-E.walk)*1.75;g=G('walk',1,u);h=BD+T('explode を、',360,120,'',pop(t-E.walk))+T('お届け！',510,150,'y',pop(t-E.walk))}
 else if(t<E.bad){const u=t-E.inc,k=u<.14?4-3*u/.14:1;g=null;h=`<div class=inc></div><div class=t style="font-family:'Dela Gothic One';font-size:200px;top:620px;scale:${k};rotate:${u<.14?-20*(1-u/.14):-4}deg">事件で<br>ござる！</div>`}
 else if(t<E.ask){const u=t-E.bad;g=G('out',1,u*1.3,0);h=BD+T('explode は、',345,120)+T('爆発する！',485,165,'y',pop(u))}
 else if(t<E.ok){const u=t-E.ask,p=E.ok-t,n=Math.min(3,Math.ceil(p/.75)),k=cl((.42-p)/.36,0,1),e=k*k*(3-2*k);g=G('ask',0,0);
  h=BD+T('じゃあ、',362,88,'',pop(u))+T('「探検する」は？',470,112,'y',pop(u-.08))+CH(0,'export')+CH(1,'explore')+CH(2,'explode','ng');
  const fr=(p/.75)-(n-1);h+=`<div style="position:absolute;left:800px;top:292px;width:150px;height:150px;border-radius:50%;background:conic-gradient(#ffe600 ${cl(fr,0,1)*360}deg,#0003 0);border:6px solid #14142b"><div style="position:absolute;inset:14px;border-radius:50%;background:#fff;text-align:center;font-size:78px;line-height:106px;color:#d8342c">${n}</div></div>`;
  }
 else{const u=t-E.ok;g=G('out',0,u);
  if(t<E.ex)h=BD+T('explo<span class=y>r</span>e',340,170,'',pop(u))+T('探検する',535,110,'',pop(u-.1))+`<div class=bb style="left:50%;translate:-50% 0;top:694px;font-size:58px;padding:8px 28px;border-width:5px">explo<span style="color:#d8342c">d</span>e は、爆発する</div>`;
  else{const ws=["Let's","explore","the","cave!"],ts=E.ws;h=BD+`<div class=card style="top:365px;font-size:72px;width:960px;padding:14px 10px;line-height:1.3">${ws.map((w,i)=>`<span style="color:${t>=E.ex+ts[i]?'#d8342c':'#1d1a33'}">${w}</span>`).join(' ')}</div>`+T('洞くつを、探検しよう！',560,60).replace('class="t','style2="" class="t');
   const a=t-(E.ho-.12);if(a>=0){const k=cl(a/.3,0,1);window.__pop=1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2)-.03*Math.abs(Math.sin(a*8));window.__od=1;
    h+=`<div class=bb style="left:${yt?250:150}px;top:664px;font-size:56px;padding:6px 28px;background:#ffe45c;scale:${pop(a-.1)}">${yt?'もう1回見てね！':'保存して、見返すホー！'}</div>`}
  }}
 x.setTransform(1,0,0,1,0,0);x.fillStyle='#d9c08c';x.fillRect(0,0,1080,1920);x.fillStyle='#b97a45';x.fillRect(0,1230,1080,690);
 x.setTransform(3,0,0,3,0,off);x.strokeStyle='#0000001c';x.lineWidth=2.5;for(let i=0;i<5;i++){x.beginPath();x.moveTo(i*90,-120);x.lineTo(i*90,0);x.stroke()}
 if(g)window.__scene(x,g,t+1);document.getElementById('O').innerHTML=h};
</script>"""
open("c.html","w").write(s.replace("</head>",fonts+"</head>",1).replace("</body>",css+"</body>",1))
dur=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def times(yt):
    E=dict(walk=2.3,inc=2.3);E["bad"]=2.3;E["ask"]=E["bad"]+2.05;E["ok"]=E["ask"]+2.3;E["ex"]=E["ok"]+.95;E["ws"]=[0,.2,.5,.66];E["ho"]=E["ex"]+1.62;ho="p/ho_yt.wav" if yt else "p/ho_save.wav";E["T"]=round((E["ho"]+dur(ho)+.3)*30)/30
    EV=[("p/h.ogg",0),("p/explode.mp3",2.32),("p/n.ogg",3.25),("p/q.ogg",E["ask"]+.03),("p/explore.mp3",E["ok"]+.12),("p/cave.ogg",E["ex"]),(ho,E["ho"])];e=0
    for f,t in EV:
        assert t>=e-.02,("声が重なる",f,t,e);e=t+dur(f);print(f,round(t,2),"→",round(e,2))
    return E,EV
if __name__=="__main__":
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=W);h.log_message=lambda *a:None
    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k):super().__init__(*a,directory=W,**k)
        def log_message(s,*a):pass
    sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport=dict(width=1080,height=1920));g.on("pageerror",lambda e:print("ERR",e));g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith("data:") else r.abort())
        g.goto(f"http://127.0.0.1:{sv.server_port}/c.html");E,EV=times(False);print(E)
        for t in [0,2,3,4,6,7,9,11]: g.evaluate("([t,E])=>draw(t,E,0)",[t,E]);g.evaluate("document.fonts.ready.then(()=>1)");g.wait_for_timeout(200)
        g.evaluate("""async()=>{for(const f of['900 40px "M PLUS Rounded 1c"','40px "Mochiy Pop One"','40px "Dela Gothic One"'])await document.fonts.load(f,'知らない単語、とりあえずウ。事件でござる！探検する爆発輸出洞くつをしよう保存して見返すホー中学の英')}""");g.wait_for_timeout(300)
        if len(sys.argv)>1:
            os.makedirs("t",exist_ok=True)
            for i,t in enumerate(map(float,sys.argv[1].split(","))): g.evaluate("([t,E])=>draw(t,E,0)",[t,E]);g.screenshot(path=f"t/{i:02d}.jpg",type="jpeg",quality=85)
            sys.exit()
        for yt in(False,True):
            E,EV=times(yt);N=round(E["T"]*30);O=f"f{int(yt)}";shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
            for i in range(N): g.evaluate("([t,E,y])=>draw(t,E,y)",[i/30,E,yt]);g.screenshot(path=f"{O}/{i:04d}.jpg",type="jpeg",quality=94)
            from PIL import Image
            z=Image.open(f"{O}/0000.jpg").convert("RGB")
            for i in range(8): f=f"{O}/{N-8+i:04d}.jpg";Image.blend(Image.open(f).convert("RGB"),z,(i+1)/9).save(f,quality=94)
            SR=44100;M=int(SR*N/30);vo=np.zeros(M);fx=np.zeros(M)
            rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
            norm=lambda a,l=.12:a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
            def add(B,a,t,v=1): i=int(t*SR);n=min(len(a),M-i);B[i:i+n]+=a[:n]*v
            def tone(f,to,d,ty="square"): n=int(SR*d);ph=2*np.pi*np.cumsum(np.geomspace(f,to,n))/SR;w={"square":np.sign(np.sin(ph)),"sawtooth":2*((ph/2/np.pi)%1)-1,"triangle":2/np.pi*np.arcsin(np.sin(ph)),"sine":np.sin(ph)}[ty];return w*np.geomspace(1,.002,n)
            for f,t in EV: add(vo,norm(rd(f)),t)
            add(fx,tone(700,900,.09),1.98,.07)
            add(fx,tone(160,35,.6,"sawtooth"),E["bad"],.1);add(fx,tone(900,120,.4),E["bad"]+.05,.04)
            for i in range(3): add(fx,tone(1050,1050,.08,"sine"),E["ok"]-2.25+i*.75,.12)
            add(fx,tone(1300,1290,.9,"sine"),E["ok"],.08);add(fx,tone(300,1100,.22,"triangle"),E["ho"]-.14,.12)
            for i,f in enumerate((523,659,784,1047)): add(fx,tone(f,f,.18,"triangle"),E["ok"]+.03+i*.07,.08)
            bg=norm(rd("p/bgm_tangoro_02.wav"));bg=np.tile(bg,M//len(bg)+1)[:M];duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
            for name,v in([("yt",.28)] if yt else [("bgm",.28),("ig",0)]):
                x=np.tanh((vo+fx+bg*v*duck)*1.5)*.62;w=wave.open("x.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
                subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{O}/%04d.jpg","-i","x.wav","-af",f"loudnorm=I=-16:TP=-1.5,afade=t=out:st={N/30-.2}:d=0.2","-ar","44100","-t",str(N/30),"-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",f"1230_{name}.mp4"],check=True)
            print(yt,N/30)
