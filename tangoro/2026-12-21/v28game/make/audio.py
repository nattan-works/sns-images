import numpy as np,subprocess
SR=44100;D=12.1;R="/home/claude/sns-images/tangoro/2026-12-21/"
mix=np.zeros(int(SR*D))
def add(a,t,v=1):
    i=int(t*SR);n=min(len(a),len(mix)-i);mix[i:i+n]+=a[:n]*v
def wav(f):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
def norm(a,l=.11): return a*(l/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
def tone(f,d,f2=None):
    n=int(SR*d);fr=np.geomspace(f,f2 or f,n);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-5*np.arange(n)/n)
def puff(d=.22):
    n=int(SR*d);x=np.random.default_rng(1).uniform(-1,1,n)*(1-np.arange(n)/n)**2;return np.convolve(x,np.ones(14)/14,'same')
def hit(t):
    add(puff(),t,.7)
    for k,f in enumerate((660,880,1175)): add(tone(f,.09 if k<2 else .25),t+.08*k,.13)
hit(.33);add(tone(420,.16,900),4.13,.13);hit(4.4)
for t in (1.02,2,3): add(tone(1050,.07),t,.2)
for k,f in enumerate((880,1319)): add(tone(f,.1),6.55+.07*k,.1)
for k,f in enumerate((523,659,784,1047)): add(tone(f,.12 if k<3 else .4),7.98+.09*k,.15)
add(tone(784,.12),9.1,.1)
for f,t in (("../../../tangorou-web/app/public/audio/en/quickly.mp3",.36),("v22power/voice/1223_q_hochan.wav",1.0),("v22power/voice/1223_w.wav",4.45),("v24call/voice/1223_e_simple.wav",5.2),("v22power/voice/1223_w.wav",8.12),("v25voice/voice/save_ho_mikaesu.wav",9.16)): add(norm(wav(R+f)),t)
mix.astype(np.float32).tofile("mix.f32")
