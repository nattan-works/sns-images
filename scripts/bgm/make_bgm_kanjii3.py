"""かんじいの自作BGM 2〜4曲目（2026-12-26）。数式で作った音だけ（ほかの人の曲・音源は使わない）。旋律もオリジナル。
使い方: python3 make_bgm_kanjii3.py  → bgm_kanjii_02〜04.wav（8小節・くり返しても切れ目が出ない）
02 おまつり（笛・太鼓・三味線ふう 132BPM）／03 おさんぽ（口笛・ウクレレふう はねる 104BPM）／04 ピコピコ（ゲーム音ふう 128BPM）"""
import numpy as np
from scipy.io import wavfile
SR=44100;f=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR;rng=np.random.default_rng(5)
class Song:
    def __init__(s,bpm,swing=False): s.B=60/bpm;s.sw=swing;s.N=int(SR*32*s.B);s.X=np.zeros((s.N,2))
    def put(s,w,beat,vol,pan=0):
        b=int(beat);r=beat-b
        if s.sw: r=r*4/3 if r<=.5 else 2/3+(r-.5)*2/3
        i=(int((b+r)*s.B*SR)+np.arange(len(w)))%s.N
        np.add.at(s.X[:,0],i,w*vol*np.sqrt((1-pan)/2));np.add.at(s.X[:,1],i,w*vol*np.sqrt((1+pan)/2))
    def mel(s,notes,ins,vol,pan=0):
        assert abs(sum(l for _,l in notes)-32)<1e-6,sum(l for _,l in notes);b=0
        for m,l in notes:
            if m: s.put(ins(m,l*s.B),b,vol,pan)
            b+=l
    def save(s,p):
        x=s.X-s.X.mean(0);x=np.tanh(x/np.abs(x).max()*1.3)/np.tanh(1.3)*.5;wavfile.write(p,SR,(x*32767).astype(np.int16));print(p,round(s.N/SR,2),'秒')
def env(t,a,r):
    d=t[-1] if len(t) else 0;return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def fue(m,d):   # 笛：ゆれと息の音
    t=T(d*.95+.05);v=1+.006*np.sin(2*np.pi*5.5*t)*np.clip((t-.12)/.2,0,1);ph=2*np.pi*np.cumsum(f(m)*v)/SR;n=rng.standard_normal(len(t));n=np.convolve(n,np.ones(6)/6,'same')
    return (np.sin(ph)+.28*np.sin(2*ph)+.1*np.sin(3*ph)+.05*n)*env(t,.018,.05)
def kuchibue(m,d):   # 口笛
    t=T(d*.92+.06);g=1-.03*np.exp(-t/.025);v=g*(1+.007*np.sin(2*np.pi*5*t)*np.clip((t-.15)/.2,0,1));ph=2*np.pi*np.cumsum(f(m)*v)/SR
    return (np.sin(ph)+.06*np.sin(2*ph))*env(t,.03,.07)
def piko(m,d,duty=.25):   # ゲーム音（角を丸めた矩形波）
    t=T(d*.8+.02);w=sum(np.sin(np.pi*n*duty)/n*np.cos(2*np.pi*n*f(m)*t) for n in range(1,14) if n*f(m)<9000)
    return w*env(t,.004,.03)*(.55+.45*np.exp(-t*7))
def hajiku(m,d=.5,k=8,br=5):   # はじく弦
    t=T(d);w=2*np.pi*f(m)*t;return sum(np.sin(n*w)/n**1.3*np.exp(-(k+2.6*n)*t) for n in range(1,br+1))*np.minimum(1,t/.002)
def bass(m,d=.5):
    t=T(d);w=2*np.pi*f(m)*t;return (np.sin(w)+.35*np.sin(2*w)+.12*np.sin(3*w))*np.exp(-4.5*t)*np.minimum(1,t/.005)*np.clip((d-t)/.03,0,1)
def don(lo=62,d=.45):   # 太鼓
    t=T(d);ph=2*np.pi*np.cumsum(lo*(1+1.3*np.exp(-t*38)))/SR;n=np.convolve(rng.standard_normal(len(t)),np.ones(9)/9,'same');return np.sin(ph)*np.exp(-8*t)+.25*n*np.exp(-90*t)
def ka(fr=1500):
    t=T(.09);return (np.sin(2*np.pi*fr*t)+.5*np.sin(2*np.pi*fr*1.52*t))*np.exp(-65*t)*np.minimum(1,t/.001)
def shaka(k=60):
    t=T(.07);n=rng.standard_normal(len(t));n=n-np.convolve(n,np.ones(5)/5,'same');return n*np.exp(-k*t)*np.minimum(1,t/.003)
def snare():
    t=T(.16);n=rng.standard_normal(len(t));n=n-np.convolve(n,np.ones(9)/9,'same')*.6;return .6*n*np.exp(-26*t)+.5*np.sin(2*np.pi*190*t)*np.exp(-30*t)
# 02 おまつり
s=Song(132);E,Q=.5,1
s.mel([(86,E),(83,E),(81,E),(83,E),(86,Q),(0,Q),(81,E),(78,E),(76,E),(78,E),(81,Q),(0,Q),(78,E),(81,E),(83,E),(81,E),(78,E),(76,E),(74,Q),(76,Q),(78,E),(76,E),(81,1.5),(0,E),
(86,E),(83,E),(81,E),(83,E),(88,Q),(86,Q),(83,E),(81,E),(78,E),(81,E),(83,Q),(0,Q),(81,E),(78,E),(76,E),(74,E),(76,E),(78,E),(81,Q),(78,E),(76,E),(74,Q),(86,Q),(0,Q)],fue,.26,.1)
for i,(r,c) in enumerate([(38,(62,66,69)),(38,(62,66,69)),(47,(62,66,71)),(45,(61,64,69)),(43,(62,67,71)),(38,(62,66,69)),(45,(61,64,69)),(38,(62,66,69))]):
    o=i*4
    for b,v in ((0,.75),(1.5,.4),(2,.7),(3,.35),(3.5,.45)): s.put(don(),o+b,v)
    for b,v in ((1,.13),(2.5,.09),(3,.13)): s.put(ka(),o+b,v,.4)
    s.put(bass(r),o,.26);s.put(bass(r+7 if r<45 else r-5),o+2,.22)
    for b in (.5,1.5,2.5,3.5):
        for n in c: s.put(hajiku(n,.35,11,7),o+b,.06,-.35)
    for b in range(4): s.put(ka(3100),o+b+.5,.035,-.5)
s.save('bgm_kanjii_02.wav')
# 03 おさんぽ
s=Song(104,True)
s.mel([(83,Q),(86,E),(83,E),(79,Q),(0,Q),(81,E),(83,E),(81,E),(79,E),(76,1.5),(0,E),(79,E),(81,E),(83,Q),(86,E),(88,E),(86,Q),(83,E),(81,E),(79,E),(83,E),(81,1.5),(0,E),
(88,Q),(86,E),(83,E),(86,Q),(0,Q),(83,E),(86,E),(83,E),(81,E),(79,Q),(76,Q),(74,E),(76,E),(79,E),(81,E),(83,E),(81,E),(79,E),(81,E),(79,1.5),(0,E),(79,E),(86,E),(79,Q)],kuchibue,.24,.1)
for i,(r,c) in enumerate([(43,(62,67,71)),(40,(64,67,71)),(48,(64,67,72)),(50,(62,66,69)),(48,(64,67,72)),(40,(64,67,71)),(50,(62,66,69)),(43,(62,67,71))]):
    o=i*4;s.put(bass(r,.6),o,.36);s.put(bass(r+7 if r<48 else r-5,.6),o+2,.3)
    for b,v in ((1,.1),(1.5,.05),(3,.1),(3.5,.055)):
        for j,n in enumerate(c): s.put(np.concatenate([np.zeros(j*260),hajiku(n,.45,9)]),o+b,v,-.3)
    for k in range(8): s.put(shaka(),o+k/2,.045 if k%2 else .022,.45)
    s.put(ka(900),o+3.5,.08,.35)
s.save('bgm_kanjii_03.wav')
# 04 ピコピコ
s=Song(128)
s.mel([(76,E),(79,E),(81,E),(79,E),(84,Q),(81,E),(79,E),(76,E),(74,E),(76,E),(79,E),(74,Q),(0,Q),(72,E),(74,E),(76,E),(79,E),(81,Q),(79,E),(76,E),(74,E),(76,E),(79,E),(76,E),(74,Q),(0,Q),
(84,E),(84,E),(81,E),(84,E),(86,Q),(84,E),(81,E),(79,E),(81,E),(84,E),(81,E),(79,Q),(0,Q),(76,E),(79,E),(81,E),(84,E),(86,E),(84,E),(81,E),(79,E),(81,E),(84,Q),(0,E),(84,E),(84,E),(0,Q)],piko,.2,.08)
for i,(r,c) in enumerate([(41,(65,69,72)),(43,(67,71,74)),(45,(64,69,72)),(43,(62,67,71)),(41,(65,69,72)),(48,(64,67,72)),(43,(62,67,71)),(48,(64,67,72))]):
    o=i*4
    for b in range(4): s.put(don(52,.25),o+b,.5)
    for b in (1,3): s.put(snare(),o+b,.13)
    for k in range(8): s.put(bass(r if k%2==0 else r+12,.22),o+k/2,.2);s.put(shaka(90),o+k/2,.05 if k%2 else .02,.4)
    for k in range(16): s.put(piko(c[(0,1,2,1)[k%4]]+(12 if k%8>3 else 0),.1,.5),o+k/4,.04,-.45 if k%2 else .45)
s.save('bgm_kanjii_04.wav')
