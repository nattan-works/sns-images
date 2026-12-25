# 声・効果音・BGM を重ねて mix.wav を作る（時間は scene.html の T と同じにする）
import numpy as np,subprocess,os,wave
import sys,json
DAY=sys.argv[1];C=json.load(open("days.json"))[DAY];BASE="/home/claude/sns-images/tangoro/2026-12-21/"
exl=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",BASE+C["ev"]]));sh=max(0,5.74+exl-6.95)
SR=44100;D=12.6+sh;V="/home/claude/sns-images/tangoro/2026-12-21/v29gameword/voice/";BG=os.path.join(V,"../../../../scripts/bgm",os.environ.get("BGM","bgm_tangoro.wav"))
mix=np.zeros(int(SR*D));vo=np.zeros_like(mix)
def add(b,a,t,v=1):
    i=int(t*SR);n=min(len(a),len(b)-i);b[i:i+n]+=a[:n]*v
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
def norm(a,l=.12): return a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def tone(f,d,f2=None):
    n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-5*np.arange(n)/n)
def puff(d=.22):
    n=int(SR*d);x=np.random.default_rng(1).uniform(-1,1,n)*(1-np.arange(n)/n)**2;return np.convolve(x,np.ones(14)/14,"same")
def hit(t,p=1):
    add(mix,puff(.22*p),t,.8*p)
    for k,f in enumerate((660,880,1175)): add(mix,tone(f,.09 if k<2 else .25),t+.08*k,.13)
def ouch(t): add(mix,puff(.3),t,.9);add(mix,tone(240,.22,150),t,.3)
(ouch if C["open"]=="miss" else hit)(.3)                                                              # 1秒目：顔に雪玉
for t in (1.5,2.45,3.45): add(mix,tone(1050,.07),t,.16)               # カウントダウン
add(mix,tone(420,.16,900),4.5,.13);hit(4.87)                          # 投げる→命中
for k,f in enumerate((523,659,784,1047)): add(mix,tone(f,.12 if k<3 else .4),6.9+sh+.08*k,.1)
add(mix,tone(784,.12),8.95+sh,.1)
v22=BASE+"v22power/voice/"+DAY
for f,t in (([(V+"tan_yarareta.ogg",.4)] if C["open"]=="miss" else [])+[(BASE+C["q"] if "q" in C else v22+"_q_hochan.wav",1.6),(BASE+C["w"] if "w" in C else v22+"_w.wav",4.9),(BASE+C["ev"],5.62),(V+"tan_oboechatta.ogg",6.98+sh),(V+"save_ho_mikaesu_short.wav",9.0+sh)]): add(vo,norm(rd(f)),t)
b=norm(rd(BG),.12);b=np.tile(b,int(np.ceil(len(mix)/len(b))))[:len(mix)];b=np.pad(b,(0,len(mix)-len(b)));k=np.ones(4410)/4410
duck=1-.45*np.clip(np.convolve(np.abs(vo),k,"same")/.05,0,1)
for name,g in (("mix",.28),("nobgm",0)):
    x=np.tanh((vo+mix+b*g*duck)*1.5)*.62
    w=wave.open(f"{name}_{DAY}.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
