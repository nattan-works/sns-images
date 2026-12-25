# 「失敗の場面」の回を作る。使い方: make.py たんごろうアプリの public フォルダ node_modules [stills 0,2.5,...]
# 別の回は DAY=json のパス。json に pic=[絵, x, y, 幅]・origin・vo=[出だし,問題,最後の声]・out・game（rec_sanpo.py で録ったフォルダ）を書ける
# 盤は文字さがしゲームの board.js で作り、部屋・ほーちゃん・盤の見た目もゲームのもの（1コマずつ時間を進めて録る）
import sys,os,json,subprocess,threading,http.server,functools,shutil,wave
import numpy as np
from playwright.sync_api import sync_playwright
C=json.load(open(os.environ.get("DAY","day.json")));T=C["T"];GM=C.get("game")
if GM: G=json.load(open(GM+"/log.json"));T.update(end=T["q"]+G["n"]/30,dur=T["q"]+G["n"]/30+3.4,found=99,ex=99,hint=99,trace=99)

wl=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
HO=.95 # ほーちゃんの声は、たんごろうが言い終わってから（2026-12-24 本人「最後声が被ってる」）
if "vo" in C: HO=max(.95,.05+wl("../"+C["vo"][2])+.12);T["dur"]=T["end"]+HO+wl("../../2026-12-21/v29gameword/voice/save_ho_mikaesu_short.wav")+.1
S="/tmp/site_shippai";shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
for a,b in ((sys.argv[1],"web"),(sys.argv[2],"nm"),("../ill","ill")): os.symlink(os.path.abspath(a),f"{S}/{b}")
shutil.copy("scene.html",S+"/index.html")
if "pic" in C:
    from PIL import Image
    f,x,y,w=C["pic"];Image.open("../"+f).convert("RGB").crop((x,y,x+w,y+w*16//9)).resize((1296,2304),Image.LANCZOS).save(S+"/pic.jpg",quality=93)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=S));threading.Thread(target=sv.serve_forever,daemon=True).start()
still=[float(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e));pg.goto(f"http://127.0.0.1:{sv.server_port}/");print(pg.evaluate("c=>init(c)",C));pg.evaluate("h=>window.HO=h",HO)
    pg.evaluate("t=>Promise.all(['20px \"Mochiy Pop One\"','800 20px \"M PLUS Rounded 1c\"','700 20px \"M PLUS Rounded 1c\"'].map(f=>document.fonts.load(f,t)))",json.dumps(C,ensure_ascii=False)+open("scene.html").read())
    pg.evaluate("PWS()")
    if "pic" in C: pg.evaluate("async o=>{const i=new Image();i.src='/pic.jpg';await i.decode();document.getElementById('pic').style.backgroundImage='url(/pic.jpg)';window.ORG=o}",C.get("origin","50% 40%"))
    pg.evaluate("Promise.all([...document.images].map(i=>i.decode()))");pg.wait_for_timeout(500)
    if still:
        for k,t in enumerate(still): pg.evaluate("t=>draw(t)",t);pg.screenshot(path=f"/tmp/s{k:02d}.jpg",type="jpeg",quality=88)
        sys.exit()
    f=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","/tmp/sh.mp4"],stdin=subprocess.PIPE)
    for i in range(round(T["dur"]*30)):
        j=i-round(T["q"]*30)
        if GM and 0<=j<G["n"]: f.stdin.write(open(f"{GM}/{j:04d}.jpg","rb").read());continue
        pg.evaluate("t=>draw(t)",i/30);f.stdin.write(pg.screenshot(type="jpeg",quality=92))
    f.stdin.close();f.wait();b.close()
SR=44100;N=int(SR*T["dur"]);mix=np.zeros(N);vo=np.zeros(N)
def add(b,a,t,v=1): i=int(t*SR);n=min(len(a),len(b)-i);b[i:i+n]+=a[:n]*v
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
def norm(a,l=.12): return a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def tone(f,d,f2=None,k=5): n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-k*np.arange(n)/n)
add(mix,tone(700,.5,170,3),.02,.16);add(mix,tone(1200,.09,600),T["q"],.16)                   # あわてる音、場面が変わる
if GM: # ゲームが鳴らした音（beep）を、鳴った時刻のまま作り直す
    for e in G["beep"]:
        n=int(SR*e["d"]);x=np.arange(n)/SR;ph=2*np.pi*e["f"]*x;w={"square":np.sign(np.sin(ph)),"sawtooth":2*((e["f"]*x)%1)-1,"triangle":2/np.pi*np.arcsin(np.sin(ph))}.get(e["type"],np.sin(ph));add(mix,w*np.geomspace(1,.002,n),T["q"]+e["t"],e["v"]*.9)
    for i in range(3): add(mix,tone(1050,.07),T["q"]+G["pick"]-3+i,.12)
else:
  for i in range(3): add(mix,tone(1050,.07),T["trace"]-3.35+i,.12)                               # 3・2・1
  for i in range(8): add(mix,tone(600*2**(i/12*1.5),.06),T["trace"]+.085*i,.09)                  # なぞる
  for k,f in enumerate((523,784,1047,1319)): add(mix,tone(f,.1 if k<3 else .4),T["found"]+.06*k,.12)
for k,f in enumerate((659,880)): add(mix,tone(f,.14),T["end"]+.08*k,.1)
V="../voice/"
vh,vq,ve=["../"+x for x in C["vo"]] if "vo" in C else [V+x+".wav" for x in ("hook","q","end")]
ev=[(V+C["en"]+".mp3",T["found"]+.12),(V+C["en"]+"_e1.mp3",T["ex"])] if not GM else [(sys.argv[1]+a["src"],T["q"]+a["t"]) for a in G["audio"]]
if "vo" in C and not GM: ev=[(f"{sys.argv[1]}/audio/en/{C['en']}{x}.mp3",t) for x,t in (("",T["found"]+.12),("_e1",T["ex"]))]
if not GM: # 例文の声は、画面の例文を読んだものを必ず指定する（アプリの _e1.mp3 は別の例文のことがある。2026-12-25 vacation で画面と声がちがった）
    if "exvo" not in C: sys.exit("NG 例文の声 exvo がない（画面の例文と同じ文を読んだ声を指定する。アプリの声と文が同じと確かめたら exvo:\"app\"）")
    if C["exvo"]!="app": ev[1]=("../"+C["exvo"],T["ex"])
vend=0
for f,t in ((vh,.05),(vq,T["q"]+(G["ask"]+.05 if GM else .08)),*ev,(ve,T["end"]+.05),("../../2026-12-21/v29gameword/voice/save_ho_mikaesu_short.wav",T["end"]+HO)):
    a=norm(rd(f))
    if t<vend-.02: sys.exit(f"NG 声が重なっている {f} {t:.2f} < {vend:.2f}（予約しない）")
    vend=t+len(a)/SR;print(f,round(t,2),"→",round(t+len(a)/SR,2));add(vo,a,t)
b=norm(rd("../../../scripts/bgm/"+os.environ.get("BGM","bgm_tangoro.wav")));b=np.tile(b,N//len(b)+1)[:N];duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
for name,g in (("bgm",.28),("ig",0)):
    x=np.tanh((vo+mix+b*g*duck)*1.5)*.62;w=wave.open("/tmp/sh.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
    subprocess.run(f'ffmpeg -v error -y -i /tmp/sh.mp4 -i /tmp/sh.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -shortest /tmp/sh_{name}.mp4 && bash ../../../scripts/yt-loop/loop_end.sh /tmp/sh_{name}.mp4 {"../"+C["out"] if "out" in C else "../"+C["en"]+"_shippai"}_{name}.mp4',shell=True,check=True)
