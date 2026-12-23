# 声・効果音・BGM を重ねる（v30game4/make/audio_day.py の合体ゲーム版）。mix.wav＝BGMあり（YouTube・X）、nobgm.wav＝BGMなし（インスタ）
import numpy as np,subprocess,json,wave
C=json.load(open("day.json"));T=C["T"];J=json.load(open("/tmp/gattai_join.json"))["join"];SR=44100;N=int(SR*T["dur"])
mix=np.zeros(N);vo=np.zeros(N)
def add(b,a,t,v=1):
    i=int(t*SR);n=min(len(a),len(b)-i);b[i:i+n]+=a[:n]*v
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
def norm(a,l=.12):
    assert np.abs(a).max()>.05,'音が入っていないファイルがある'
    return a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def tone(f,d,f2=None,k=5):
    n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-k*np.arange(n)/n)
def puff(d=.22,s=14):
    n=int(SR*d);x=np.random.default_rng(1).uniform(-1,1,n)*(1-np.arange(n)/n)**2;return np.convolve(x,np.ones(s)/s,"same")
add(mix,puff(.1,3),.4,.45);add(mix,tone(1500,.07,500),.4,.3);add(mix,tone(330,.2,180),.42,.25)      # パカッと割れる
for i in range(3): add(mix,tone(1050,.07),T["q"]+i,.16)
add(mix,tone(420,.16,900),T["hit"]+.02,.13);add(mix,puff(),T["hit"]+.43,.8);add(mix,tone(500,.35,1100),T["hit"]+.46,.07)  # 投げる→命中→札が飛ぶ
add(mix,puff(.14,5),J,.5);add(mix,tone(196,.22),J,.35)                                              # ガチャン
for k,f in enumerate((523,784,1047,1319)): add(mix,tone(f,.1 if k<3 else .4),J+.06*k,.11)
for k,f in enumerate((659,880)): add(mix,tone(f,.14),T["ask"]+.08*k,.1)
for f,t in ((C["q"],T["q"]+.08),(C["w"],J+.03),(C["ev"],J+.95),(C["save"],T["ask"]+.12)): add(vo,norm(rd(f)),t)
b=norm(rd("../../../../scripts/bgm/bgm_tangoro.wav"));b=np.tile(b,N//len(b)+1)[:N]
duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(4410)/4410,"same")/.05,0,1)
for name,g in (("mix",.28),("nobgm",0)):
    x=np.tanh((vo+mix+b*g*duck)*1.5)*.62;w=wave.open(f"/tmp/{name}.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
