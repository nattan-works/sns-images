# 1/4 suit（化けたでござる！）。アプリの /bakeru/ の絵を描く部分を読みこみ、時刻ごとに録る。 python3 mk0104.py [秒,秒…]（コマだけ見る）
import os,sys,re,subprocess,shutil,wave,http.server,threading
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
W=os.path.dirname(os.path.abspath(__file__));os.chdir(W)
SRC=os.environ.get('BAKERU','/home/claude/tangorou-web/app/public/bakeru/index.html')
HO=os.environ.get('HO','p/ho_luna.wav');OUT=os.environ.get('OUT','0104_suit.mp4')
s=open(SRC).read();i=s.rindex('}</script>')
s=s[:i]+"window.Z={set:x=>{c=x},town,tan,ho,at,box,txt,ln,el,sh,kemuri,put,hidden,S3,legs,kasa,twinkle,I};\n"+s[i:]
s=s.replace('requestAnimationFrame(loop)}requestAnimationFrame(loop)','}0').replace("'#59607c','#4d5470'","'#5fa88f','#47866f'")
s=re.sub(r'<link[^>]*fonts.g[^>]*>','',s).replace('<script src="/oheya/mini.js"></script><script src="/game/nokori.js"></script>','<script>window.MINI={};window.Nokori={};</script>')
fonts="".join(f'<link rel=stylesheet href="/node_modules/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","dela-gothic-one/index","m-plus-rounded-1c/700","m-plus-rounded-1c/900","m-plus-rounded-1c/japanese-900"))
css=r"""<style>body{margin:0;overflow:hidden}body>main{display:none!important}#F{position:fixed;inset:0;width:1080px;height:1920px;z-index:99;overflow:hidden;font-family:"Mochiy Pop One";color:#1d1a33;background:#a9d8f0}
#K{position:absolute;inset:0;width:1080px;height:1920px;aspect-ratio:auto;max-width:none}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:32px #14142b;paint-order:stroke fill;line-height:1.15;white-space:nowrap}.y{color:#ffe600}
.bd{position:absolute;left:50%;translate:-50% 0;top:262px;background:#14142b;color:#fff;font-size:54px;border-radius:40px;padding:8px 36px;white-space:nowrap}
.en{position:absolute;left:50%;translate:-50% 0;background:#fffaf0;border:7px solid #1d1a33;border-radius:26px;padding:10px 32px;white-space:nowrap;font:900 60px/1.3 "M PLUS Rounded 1c"}.en b{color:#d8342c}
.card{position:absolute;left:80px;width:906px;box-sizing:border-box;background:#fffaf0;border:7px solid #1d1a33;border-radius:34px;text-align:center;font:900 96px/1.25 "M PLUS Rounded 1c";padding:16px 10px}
.bb{position:absolute;background:#ffe45c;border:7px solid #1d1a33;border-radius:40px;padding:14px 34px;font-size:60px;line-height:1.32;text-align:center;white-space:nowrap}
.wd{position:absolute;translate:-50% -50%;font:900 84px/1 "M PLUS Rounded 1c";color:#fff;-webkit-text-stroke:22px #1d1a33;paint-order:stroke fill;white-space:nowrap}
</style><div id=F><canvas id=K width=1080 height=1920></canvas><div id=O></div></div>
<script>
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),pop=u=>u<=0?0:u<.12?u/.12*1.14:u<.2?1.14-(u-.12)/.08*.14:1;
const T=(x,y,z,c='',k=1)=>`<div class="t ${c}" style="top:${y}px;font-size:${z}px;scale:${k}">${x}</div>`;
const suito=(x,y,s,t,r=0)=>Z.at(x,y,s,()=>{const N='#3c4257',q=Math.sin(t*9)*6;Z.legs(0,50,40,36,t,11);
 Z.sh([[-46,-58],[46,-58],[54,54],[-54,54]],N);Z.sh([[-46,-58],[-66,-44],[-88,2+q],[-66,14+q],[-48,-14]],N);Z.sh([[46,-58],[66,-44],[88,2-q],[66,14-q],[48,-14]],N);
 Z.sh([[-20,-60],[20,-60],[0,10]],'#fff');Z.sh([[-6,-54],[6,-54],[9,-10],[0,4],[-9,-10]],'#d8342c',3);
 Z.sh([[-20,-62],[-38,-52],[-26,-30],[-32,-24],[0,12]],'#525a75',3);Z.sh([[20,-62],[38,-52],[26,-30],[32,-24],[0,12]],'#525a75',3);
 Z.ln([[0,12],[0,54]],3);for(const y of[24,40])Z.el(8,y,3.4,3.4,'#f8d13a',2);
 for(const d of[-1,1]){Z.el(d*17,-78,13,15,'#fff',3);Z.el(d*17+3,-77,5,6,Z.I,0)}Z.kasa(0,-98,.8)},r);
// たんごろうが体に当てている赤い布（「その色」）
const nuno=(x,y,s,t)=>Z.at(x,y,s,()=>{const w=Math.sin(t*4)*2;for(const d of[-1,1])Z.el(d*44,-53,17,12,'#2b3a75',3.4,d*-.4);Z.sh([[-42,-62],[42,-62],[60+w,-15],[40,-9],[20,-14],[0,-9],[-20,-14],[-40,-9],[-60+w,-15]],'#e23b34');for(const[a,b]of[[-24,-48],[0,-50],[24,-48],[-13,-34],[13,-34],[-26,-23],[1,-23],[27,-23]])Z.el(a,b,3.6,3.6,'#ffe6dc',0);for(const d of[-1,1])Z.el(d*40,-60,8,8,'#f8d13a')});
// 字の入らない煙（答えの言葉と重ならないように）
const kem=(x,y,k)=>{if(k>=1)return;const c=document.getElementById('K').getContext('2d');for(const z of[3.4,0])for(let i=0;i<9;i++){const q=i/9*6.283+.3,r=16+k*52;c.globalAlpha=1-k*k;Z.el(x+Math.cos(q)*r,y+Math.sin(q)*r*.72,26-k*10+(i%3)*4,22-k*8+(i%2)*4,'#fffaf0',z)}c.globalAlpha=1};
const KOT=[['似合う',348,990],['目立つ',842,1040],['着せる',352,778]];
window.draw=(t,E)=>{const x=document.getElementById('K').getContext('2d');Z.set(x);let h='';
 x.setTransform(1,0,0,1,0,0);x.fillStyle='#a9d8f0';x.fillRect(0,0,1080,1920);x.fillStyle='#4f93c4';x.fillRect(0,1700,1080,300);
 x.setTransform(3,0,0,3,0,420);x.lineJoin='round';Z.town(t);x.fillStyle='#a9d8f0';x.fillRect(0,-140,360,266);x.save();x.beginPath();x.rect(0,121,360,300);x.clip();Z.town(t);x.restore();
 const fuku=()=>{Z.box(4,186,46,60,'#fffaf0',3.4);Z.txt('服',27,217,36)},hop=(w,a)=>-Math.abs(Math.sin(t*w))*a;
 if(t<E.ba){fuku();suito(124,268+hop(5,4),1.1,t);Z.tan(282,362+hop(7,3),1.06,'shock',t);
  h=`<div class=bd>英単語、やりたくない。</div>`+T('あなたを、',352,132)+T('スーツする',506,150,'y')+`<div class=en style="top:726px">That color really <b>suits</b> you.</div>`}
 else if(t<E.q){const u=t-E.ba;fuku();if(u<.3)suito(124,268,1.1,t);Z.tan(282,362,1.06,'shock',t);
  for(const q of[0,.22])if(u>q)Z.kemuri({x:124,y:255},(u-q)*.8);
  h=T('知ってる単語が、',300,104,'',pop(u))+T('化けた！',440,190,'y',pop(u-.12))}
 else if(t<E.ok){const u=t-E.q,p=E.ok-t,n=Math.min(3,Math.ceil(p/.9));fuku();
  // 雲（着せる の場所）
  Z.at(117,120,1.15,()=>{for(const w of[3.4,0]){Z.el(-30,4,24,15,'#fff',w);Z.el(30,4,24,15,'#fff',w);Z.el(0,-5,34,19,'#fff',w);Z.el(0,8,30,13,'#fff',w)}Z.box(-30,-2,60,14,'#fff',0)});
  Z.ho(304,362+hop(8,5),.72,'happy',t,{fl:12});Z.tan(184,362,.94,'ok',t);nuno(184,362,.94,t);for(let i=0;i<3;i++)Z.twinkle([136,232,222][i],[286,300,236][i],8,t,i);
  h=T('スーツじゃない！',280,104,'',pop(u))+T('どんな意味？',405,132,'y',pop(u-.1))+`<div class=en style="top:574px">That color really <b>suits</b> you.</div>`;
  KOT.forEach(([w,a,b],i)=>{h+=`<div class=wd style="left:${a}px;top:${b}px;scale:${pop(u-.15-i*.08)};rotate:${Math.sin(t*3+i*2)*2.5}deg">${w}</div>`});
  if(p<=2.7){const fr=p/.9-(n-1);h+=`<div style="position:absolute;left:760px;top:700px;width:150px;height:150px;border-radius:50%;background:conic-gradient(#ffe600 ${cl(fr)*360}deg,#fff8 0);border:7px solid #14142b"><div style="position:absolute;inset:15px;border-radius:50%;background:#fff;text-align:center;font-size:80px;line-height:110px;color:#d8342c">${n}</div></div>`}}
 else if(t<E.ex){const u=t-E.ok,k=cl(u/.28),e=k*k*(3-2*k);fuku();
  Z.ho(304,362+hop(10,12),.72,'happy',t,{fl:26});const y=362+hop(8,12);Z.tan(184,y,.94,'happy',t);nuno(184,y,.94,t);for(let i=0;i<6;i++)Z.twinkle([130,238,120,246,150,218][i],[290,300,236,226,196,190][i],11,t,i);
  kem(116,190,u/.55);
  h=T('suit は、',290,118,'',pop(u-.2))+`<div class="t y" style="left:0;right:auto;translate:-50% -50%;left:${348+(540-348)*e}px;top:${990+(545-990)*e}px;font-size:${84+(200-84)*e}px">似合う</div>`+(u>.5?`<div class=en style="top:690px;font-size:50px;padding:6px 30px;scale:${pop(u-.5)}">服の「スーツ」も suit</div>`:'')}
 else{const a=t-E.ex,g=t-E.ho;fuku();const y=362+hop(6.4,9);Z.tan(150,y,1.02,'happy',t,{wk:12});nuno(150,y,1.02,t);for(let i=0;i<4;i++)Z.twinkle([92,210,100,206][i],[290,296,216,210][i],10,t,i);
  const G=g>0?pop(g):0;Z.ho(290,362+(g>0?hop(11,13):hop(6.4,7)),.78+.3*cl(g/.18),'happy',t,{fl:g>0?24:12});
  const ws=[['That',0],['color',.24],['<br>really',.6],['suits',.84],['you.',1.12]];
  h=`<div class=card style="top:280px">${ws.map(([w,q])=>`<span style="color:${a>=.05+q?'#d8342c':'#1d1a33'}">${w}</span>`).join(' ')}</div>`+T('その色、とても<span class=y>似合う</span>ね。',586,66).replace('font-size','-webkit-text-stroke-width:22px;font-size');
  if(g>0)h+=`<div class=bb style="left:50%;translate:-50% 0;top:708px;scale:${G}">やりたくなくても、<br>1個覚えちゃったホー！<svg viewBox="0 0 60 50" style="position:absolute;right:70px;bottom:-46px;width:60px"><path d="M4 0L44 44L42 0" fill="#ffe45c" stroke="#1d1a33" stroke-width="7" stroke-linejoin="round"/><path d="M8 -6h30v9H8z" fill="#ffe45c"/></svg></div>`}
 document.getElementById('O').innerHTML=h};
</script>"""
open('v.html','w').write(s.replace('</head>',fonts+'</head>',1)+css)
dur=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
E=dict(ba=1.7,q=2.95);E['ok']=E['q']+3.6;E['ex']=E['ok']+1.75;E['ho']=E['ex']+1.95;E['T']=round((E['ho']+dur(HO)+.55)*30)/30
EV=[("p/h.wav",.1),("p/q.wav",E['q']+.05),("p/suit.mp3",E['ok']+.35),("p/suit_e1.mp3",E['ex']+.05),(HO,E['ho']+.05)];e=0
for f,t in EV:
    assert t>=e,("声が重なる",f,t,e);e=t+dur(f);print(f,round(t,2),"→",round(e,2))
print(E)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page(viewport=dict(width=1080,height=1920));g.on("pageerror",lambda e:print("ERR",e))
    g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith("data:") else r.abort())
    g.goto(f"http://127.0.0.1:{sv.server_port}/v.html")
    for _ in range(2):
        for t in(.5,2.2,4,7,8.5,11.5): g.evaluate("([t,E])=>draw(t,E)",[t,E]);g.evaluate("document.fonts.ready.then(()=>1)");g.wait_for_timeout(150)
    if len(sys.argv)>1:
        os.makedirs("t",exist_ok=True)
        for i,t in enumerate(map(float,sys.argv[1].split(","))): g.evaluate("([t,E])=>draw(t,E)",[t,E]);g.screenshot(path=f"t/{i:02d}.jpg",type="jpeg",quality=85)
        sys.exit()
    N=round(E["T"]*30);O="f";shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
    for i in range(N): g.evaluate("([t,E])=>draw(t,E)",[i/30,E]);g.screenshot(path=f"{O}/{i:04d}.jpg",type="jpeg",quality=94)
z=Image.open("f/0000.jpg").convert("RGB")
for i in range(8): f=f"f/{N-9+i:04d}.jpg";Image.blend(Image.open(f).convert("RGB"),z,(i+1)/9).save(f,quality=94)
z.save(f"f/{N-1:04d}.jpg",quality=94)
SR=44100;M=int(SR*N/30);vo=np.zeros(M);fx=np.zeros(M);bg=np.zeros(M)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
norm=lambda a,l=.12:a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def add(B,a,t,v=1):
    i=int(t*SR);n=min(len(a),M-i)
    if n>0:B[i:i+n]+=a[:n]*v
def tone(f,to,d,ty="square"): n=int(SR*d);ph=2*np.pi*np.cumsum(np.geomspace(f,to,n))/SR;w={"square":np.sign(np.sin(ph)),"triangle":2/np.pi*np.arcsin(np.sin(ph)),"sine":np.sin(ph)}[ty];return w*np.geomspace(1,.002,n)
for f,t in EV: add(vo,norm(rd(f)),t)
rng=np.random.default_rng(4);n=int(SR*.5);nz=np.convolve(rng.standard_normal(n),np.ones(24)/24,"same")*np.geomspace(1,.01,n)
add(fx,nz,E['ba'],.5);add(fx,tone(500,110,.35,"triangle"),E['ba'],.12);add(fx,nz,E['ok'],.3)
for i,f in enumerate((392,523,659)): add(fx,tone(f,f,.14,"triangle"),E['ba']+.2+i*.06,.07)
for i in range(3): add(fx,tone(1050,1050,.08,"sine"),E['ok']-2.7+i*.9,.1)
add(fx,tone(1300,1290,.8,"sine"),E['ok'],.07)
for i,f in enumerate((523,659,784,1047)): add(fx,tone(f,f,.18,"triangle"),E['ok']+.02+i*.07,.08)
add(fx,tone(300,1000,.2,"triangle"),E['ho']-.1,.08)
# 曲：アプリの「化けたでござる！」の曲（自作）と同じ音
src=open(SRC).read();MEL=re.search(r"MEL='([^']+)'",src)[1].split();BAS=re.search(r"BAS='([^']+)'",src)[1].split();SEMI=dict(C=-9,D=-7,E=-5,F=-4,G=-2,A=0,B=2)
hz=lambda n:440*2**((SEMI[n[0]]+(n[1]=='#')+(int(n[-1])-4)*12)/12);st=30/108;k=0
while k*st<N/30:
    i=k%len(MEL);t=k*st
    if MEL[i]!='0':add(bg,tone(hz(MEL[i]),hz(MEL[i]),.2,"triangle"),t,.2);add(bg,tone(hz(MEL[i])*2,hz(MEL[i])*2,.09,"sine"),t,.05)
    if i%4==0:add(bg,tone(hz(BAS[i>>3]),hz(BAS[i>>3]),.22,"triangle"),t,.17)
    if i%8==6:add(bg,tone(1500,1500,.03),t,.012)
    k+=1
duck=1-.5*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
x=np.tanh((vo+fx+bg*.55*duck)*1.5)*.62;w=wave.open("x.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i","f/%04d.jpg","-i","x.wav","-af",f"loudnorm=I=-16:TP=-1.5,afade=t=out:st={N/30-.15}:d=0.15","-ar","44100","-t",str(N/30),"-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT],check=True);print(OUT,N/30)
