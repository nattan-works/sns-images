# 完成版（短い版、約11秒。12/28 本人「短くないと飛ばされる」）：冒頭（kaku.py）→本物のゲーム（rec.py の g1231・g0103）→答え→例文→終わり。声は site/v（VOICEVOX白上虎太郎・Kokoro）とアプリの声
# 使い方: python3 mv11.py → 1231_ig.mp4（曲なし）・_bgm.mp4（X・Threads）・_yt.mp4（最後が「もう1回見てね」）
import os,sys,json,shutil,subprocess,re,wave
import numpy as np,cv2
import kaku
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.getcwd();S=D+"/../sns-images/scripts/"
src=open("mk4.py").read();ns={"os":os,"np":np,"Image":Image}
CSS=re.search(r'CSS="(.*)"\n',open("mv3.py").read()).group(1)+re.search(r'CSS\+="(.*)"\n',src).group(1)
def tail(p): return f"<svg width=1080 height=1920 style='position:absolute;inset:0'><path d='{p}' fill='#fff' stroke='#14142b' stroke-width=8 stroke-linejoin=round /></svg>"
def say(txt,ss,tl,cx,k=1): return f"<div style='position:absolute;inset:0;transform-origin:50% 32%;transform:scale({k})'><div class=q style='left:70px;top:525px;width:940px;height:165px;font-size:{ss}px'><span class=w>{txt}</span></div>{tail(tl)}<div style='position:absolute;left:{cx}px;top:680px;width:94px;height:14px;background:#fff'></div></div>"
G={"1231":"linear-gradient(#080c2ad0 0,#080c2a90 32%,#0000 42%)","0103":"linear-gradient(#2a1808b8 0,#2a180870 32%,#0000 42%)"}
TL={"1231":("M330 686 L420 686 L445 960 Z",328),"0103":("M480 686 L570 686 L565 900 Z",478)}
C={"1231":dict(badge="中3の英単語",l1="書くときだけ、",s1=116,sy=["ウェド","・ネス","・デイ"],s2=96,en=["Wed","nes","day"],ts=[0,.45,1.0],react=1.62,clip="m1m.mp4",still="c1m.jpg",bg="h1.jpg",a1="夜中の0時は、",ay="ミド・ニグ・ヒト！",as2=96,yo="ミッドナイト！",yb=(640,1190,410),q2="今夜の0時は？",g="street.jpg",gd="linear-gradient(#0a1240cc,#0a124080)",cards=["tonight","midnight","minute","mountain"],a=1,ex=["We","stayed","up","until","midnight."],exja="ぼくたちは真夜中まで起きていた。",e1="ミドニグヒトで、",bgm="bgm_tangoro.wav"),
"0103":dict(badge="中2の英単語",l1="口が勝手に、",s1=122,sy=["フリ","・エンド"],s2=124,en=["fri","end"],ts=[0,.5],react=1.0,clip="m2g.mp4",still="c2.jpg",bg="h2.jpg",a1="約束は、",ay="プロ・ミセ！",as2=124,yo="プロミス！",yb=(40,960,350),q2="今年の約束は？",g="jinja.jpg",gd="linear-gradient(#ffffff20,#ffffff00)",cards=["surprise","practice","promise","present"],a=2,ex=["I","always","keep","my","promises."],exja="ぼくはいつも約束を守ります。",e1="プロミセで、",bgm="bgm_tangoro_02.wav")}
GAW={"1231":("midnight","真夜中"),"0103":("promise","約束")}
pop=lambda u:0 if u<0 else u/.12*1.12 if u<.12 else 1.12-(u-.12)/.08*.12 if u<.2 else 1
H=2.3;V="site/v/";YT=False
wl=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
HO={False:D+"/../sns-images/tangoro/2026-12-21/v29gameword/voice/save_ho_mikaesu_short.wav",True:D+"/../sns-images/tangoro/gogen-trial/voice/yt_end_hochan.wav"}
KU=[True] # 例文のカラオケを入れるか
def times(k):
    global GL,Q1,Q2,AN,EX,T,YO,EV
    GL=json.load(open(f"g{k}/log.json"));Q1=H+GL["ok"];Q2=H+GL["n"]/30;w="midnight" if k=="1231" else "promise";ex=V+"1231_ex.ogg" if k=="1231" else "site/audio/en/promise_e1.mp3"
    ta=Q2+.08;YO=ta+wl(V+k+"_a.ogg")+.03;tw=YO+.05;AN=tw+wl(f"site/audio/en/{w}.mp3")+(.12 if KU[0] else .55);te=AN+.06;EX=T=te+wl(ex)+.4 if KU[0] else AN
    EV=[(V+k+"_h.ogg",0),(V+k+"_q.ogg",H+.05),(V+k+"_a.ogg",ta),(f"site/audio/en/{w}.mp3",tw)]+([(ex,te)] if KU[0] else [])
    e=0
    for f,t in EV:
        if t<e-.03: sys.exit(f"NG 声が重なっている {f} {t:.2f} < {e:.2f}")
        e=t+wl(f);print(k,os.path.basename(f),round(t,2),"→",round(e,2))
CUT={'1231':99,'0103':1.3};SRC={'1231':(2.12,.9),'0103':(1.15,1.6)} # 反応カットの始まり、もとの動画の何秒から・何倍
def bd(c): return f"<div class=b>{c['badge']}</div>"
def tx(x,y,s,cl="",k=1): return f"<div class='t {cl}' style='top:{y}px;font-size:{s}px;transform:scale({k})'>{x}</div>"
def bub(x,y,w,h,s,t,k,fs=1): return f"<div class=q style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{s}px;border-radius:48px;text-align:center;line-height:1.3;transform:scale({k})'><span>{t}</span></div>"
def scene(key,c,t):
    if t<H: # 透明（下に動画）
        kt=kaku.T1 if key=="1231" else kaku.T3;cu=CUT[key]
        sp="".join(f"<span style='display:inline-block;{'color:#ffe600' if t>=x[0] else 'color:#fff'};transform:scale({1+.16*max(0,1-abs(t-x[0]-.12)/.12) if t>=x[0] else 1})'>{y}</span>" for y,x in zip(c["sy"],kt))
        if key=="1231": k=max(150,int(kaku.kao(t)));tl=(f"M{k-45} 686 L{k+45} 686 L{k+10} 905 Z",k-47)
        else: tl=("M800 686 L890 686 L1000 800 Z",798)
        h=f"<div class=dk style='background:{G[key]}'></div>"+bd(c)+tx(c["l1"],378,c["s1"])+say(sp,c["s2"],*(tl if t<cu else TL[key]))
        if key=="1231" and t>=kaku.OWL+.1: h+=bub(60,1395,190,110,58,"え？",pop(t-kaku.OWL-.1))
        if t>=cu:
            u=t-cu
            if key=="1231": h+="<img class=bg src=ch3.png>"+(bub(430,1300,180,110,58,"え？",pop(u-.08)) if u>.08 else "")
            else: h+="<div class=e style='left:40px;top:800px;width:400px;transform:rotate(-4deg)'><b style='font-size:92px'>friend</b></div>"+(bub(60,985,230,110,58,"えっ？",pop(u-.12)) if u>.12 else "")
        return h
    if t<Q2: # 下に本物のゲーム。上に問題と 3・2・1
        u=t-H;p=GL["pick"]-u;ok=t>=Q1
        h=f"<div class=dk style='background:linear-gradient(#080c2ae0 0,#080c2ab0 30%,#0000 40%)'></div>"+bd(c)
        if not ok: h+=tx("じゃあ、",378,88,"",pop(u))+tx(c["q2"],472,128,"y",pop(u-.08))
        else: h+=tx(GAW[key][0],378,128,"y",pop(t-Q1))+tx(GAW[key][1],535,88,"",pop(t-Q1-.08))
        p/=.75
        if 0<p<=3: n=int(np.ceil(p));h+=f"<div style='position:absolute;left:0;right:0;top:640px;text-align:center'><div style='display:inline-block;width:170px;height:170px;border-radius:50%;background:conic-gradient(#ffe600 {int((p%1)*30)*12}deg,#ffffff50 0);padding:16px;transform:scale({1.18-.18*min(1,(n-p)/.2):.2f})'><div style='width:138px;height:138px;border-radius:50%;background:#fff;color:#d8382f;font-size:96px;line-height:134px'>{n}</div></div></div>"
        return h
    h=f"<img class=bg src={c['bg']}><div class=dk style='background:{G[key]}'></div>"+bd(c);pr="" if key=="1231" else "<div class=e style='left:30px;top:790px;width:430px;transform:rotate(-4deg)'><b style='font-size:88px'>promise</b></div>"
    if t<AN:
        u=t-Q2;h+=tx(c["a1"],378,c["s1"])+pr+say(c["ay"],c["as2"],*TL[key],pop(u-.15))
        x,y,w=c["yb"]
        if t>YO: h+=bub(x,y,w,150,44,f"読むときは、<br><b style='font-weight:400;color:#d8382f;font-size:50px'>{c['yo']}</b>",pop(t-YO))
    elif t<EX:
        u=t-AN;h+="<div class=e style='top:385px'><b style='font-size:76px;line-height:112px;padding:10px 40px 18px;max-width:930px'>"+" ".join(f"<span style='display:inline-block;margin:0 10px;color:{'#d8382f' if u>=.04+i*(EX-AN-.5)/len(c['ex']) else '#2b2b3a'}'>{w}</span>" for i,w in enumerate(c["ex"]))+"</b></div>"+tx(c["exja"],660,54)+f"<div class=e style='top:762px;transform:scale({pop(u-.25)})'><b style='font-size:46px'>{'もう1回見てね' if YT else 'わからなかったら保存'}</b></div>"
    else:
        u=t-EX;h+=pr+tx(c["e1"],380,108,"",pop(u+.1))+tx("覚えられた！",505,128,"y",pop(u))+f"<div class=e style='top:668px;transform:scale({pop(u-.5)})'><b style='font-size:54px'>{'もう1回見てね' if YT else 'わからなかったら保存'}</b></div>"
    return h
def doc(h,clear): return f"<!doctype html><meta charset=utf-8><style>{CSS}{'html,body{background:transparent!important}' if clear else ''}</style>{h}"
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    k=1080/768;q=[(x*k,y*k+165) for x,y in [(768-682,588),(768-386,612),(768-374,721),(768-668,708)]];A=[];B=[]
    for (x,y),(u,v) in zip(q,[(0,0),(900,0),(900,300),(0,300)]): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    co=np.linalg.solve(np.array(A,float),np.array(B,float))
    def shot(h,p,clear=False,first=[0]):
        open("x.html","w").write(doc(h,clear));g.goto(f"file://{D}/x.html");g.evaluate("Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())])");g.wait_for_timeout(350 if first[0]<8 else 0);first[0]+=1;g.screenshot(path=p,omit_background=clear)
    for n in (1,2,3):
        w="".join(f"<span style='opacity:{1 if j<n else 0}'>{x}</span>" for j,x in enumerate(C["1231"]["en"]))
        shot(f"<div style='width:900px;height:300px;color:#f4f4ea;font-size:132px;line-height:300px;text-align:center'>{w}</div>","bd.png",True)
        Image.open("bd.png").crop((0,0,900,300)).transform((1080,1920),Image.PERSPECTIVE,co,Image.BICUBIC).save(f"ch{n}.png")
    SR=44100;VAR=[(False,True,(("a",.28),)),(False,False,(("b",.28),))] if os.environ.get("MIHON") else [(False,True,(("bgm",.28),("ig",0))),(True,True,(("yt",.28),))]
    def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
    norm=lambda a,l=.12:a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
    def tone(f,d,f2=None,k=5): n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-k*np.arange(n)/n)
    for key,c in C.items():
        if len(sys.argv)>1 and key not in sys.argv[1:]: continue
        shutil.rmtree("vf",ignore_errors=True);os.makedirs("vf");still=Image.open(c["still"]).convert("RGB");vf=[]
        if key=="0103": subprocess.run(["ffmpeg","-v","error","-i",c["clip"],"-vf",f"trim=start={SRC[key][0]},setpts=(PTS-STARTPTS)/{SRC[key][1]},fps=30,scale=1080:-2","vf/%04d.png"],check=True);vf=sorted(os.listdir("vf"))
        O=f"r{key}"
        for YT,KU[0],outs in VAR:
            times(key);N=round(T*30);cache={}
            shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
            for i in range(N):
                t=i/30
                h=scene(key,c,t);cl=t<Q2
                if h not in cache: shot(h,"s.png",cl);cache.clear();cache[h]=Image.open("s.png").convert("RGBA").copy()
                if cl:
                    if t<H:
                        if t<CUT[key]: im=Image.fromarray(cv2.cvtColor((kaku.koku if key=="1231" else kaku.kami)(t),cv2.COLOR_BGR2RGB))
                        else: im=still.copy();im.paste(Image.open("vf/"+vf[min(int(round((t-CUT[key])*30)),len(vf)-1)]).convert("RGB"),(0,165))
                    else: im=Image.open(f"g{key}/{min(GL['n']-1,int(round((t-H)*30))):04d}.jpg")
                    im=im.convert("RGBA");im.alpha_composite(cache[h])
                else: im=cache[h]
                im.convert("RGB").save(f"{O}/{i:04d}.jpg",quality=93)
            for f in os.listdir(O):
                if int(f[:4])>=N: os.remove(f"{O}/{f}")
            for i in range(9): Image.blend(Image.open(f"{O}/{N-9+i:04d}.jpg").convert("RGB"),Image.open(f"{O}/0000.jpg").convert("RGB"),(i+1)/9).save(f"{O}/{N-9+i:04d}.jpg",quality=93)
            M=int(SR*T);mix=np.zeros(M);vo=np.zeros(M)
            def add(b_,a_,t_,v=1): i=int(t_*SR);n=min(len(a_),M-i);b_[i:i+n]+=a_[:n]*v
            for f,t in EV: add(vo,norm(rd(f)),t)
            for e in GL["beep"]: # ゲームが鳴らした音を、鳴った時刻のまま作り直す
                n=int(SR*e["d"]);x=np.arange(n)/SR;ph=2*np.pi*e["f"]*x;w={"square":np.sign(np.sin(ph)),"sawtooth":2*((e["f"]*x)%1)-1,"triangle":2/np.pi*np.arcsin(np.sin(ph))}.get(e["type"],np.sin(ph));add(mix,w*np.geomspace(1,.002,n),H+e["t"],e["v"]*.8)
            for i in range(3): add(mix,tone(1050,.07),H+GL["pick"]-2.25+i*.75,.12)
            q=(kaku.OWL if key=="1231" else CUT[key])+.1;add(mix,tone(620,.16,1100,3),q,.12) # ほーちゃんの「え？」
            for t in (H,Q2,YO)+((AN,) if KU[0] else ()): add(mix,tone(1200,.09,600),t,.09)
            for k,f in enumerate((784,1175)): add(mix,tone(f,.2),Q1+.09*k,.12) # 正解
            bg=norm(rd(S+"bgm/"+c["bgm"]));bg=np.tile(bg,M//len(bg)+1)[:M];duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
            for name,g_ in outs:
                x=np.tanh((vo+mix+bg*g_*duck)*1.5)*.62;w=wave.open("x.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
                subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{O}/%04d.jpg","-i","x.wav","-af",f"loudnorm=I=-16:TP=-1.5,afade=t=out:st={T-.25}:d=0.25","-ar","44100","-t",str(N/30),"-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{key}_{name}.mp4"],check=True)
            print(key,"YT" if YT else "","長さ",round(T,2))
    b.close()
