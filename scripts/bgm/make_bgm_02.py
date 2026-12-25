"""たんごろうの自作BGM 2曲目「ひょこひょこ」（2026-12-25）。数式で作った音だけ（他の人の曲・音源は使わない）。
使い方: python3 make_bgm_02.py bgm_tangoro_02.wav
へ長調・120BPM・はねるリズム・8小節（16秒）。木琴の旋律＋はじく低音＋和音の裏打ち＋木の「ポク」＋しゃらしゃら。
終わりの余韻を頭に重ねてあるので、くり返しても切れ目が出ない。"""
import sys, numpy as np
from scipy.io import wavfile
SR=44100; BPM=120; B=60/BPM; N=int(SR*32*B); X=np.zeros((N,2)); f=lambda m:440*2**((m-69)/12)
def put(s,beat,vol,pan=0):
    b=int(beat); fr=beat-b; fr=fr*4/3 if fr<=.5 else 2/3+(fr-.5)*2/3   # はねる（裏拍を後ろへ）
    i=(int((b+fr)*B*SR)+np.arange(len(s)))%N
    np.add.at(X[:,0],i,s*vol*np.sqrt((1-pan)/2)); np.add.at(X[:,1],i,s*vol*np.sqrt((1+pan)/2))
T=lambda d:np.arange(int(d*SR))/SR
def mokkin(m):
    t=T(.7);w=2*np.pi*f(m)*t
    return (np.sin(w)*np.exp(-7*t)+.35*np.sin(3.93*w)*np.exp(-22*t)+.1*np.sin(9.2*w)*np.exp(-45*t))*np.minimum(1,t/.002)
def pizz(m,d=.45,k=9):
    t=T(d);w=2*np.pi*f(m)*t
    return sum(np.sin(n*w)/n**1.5*np.exp(-(k+3*n)*t) for n in (1,2,3,4))*np.minimum(1,t/.003)
def poku(fr):
    t=T(.12);return np.sin(2*np.pi*fr*t)*np.exp(-45*t)*np.minimum(1,t/.001)
rng=np.random.default_rng(3)
def shaker():
    t=T(.07);n=rng.standard_normal(len(t));n=n-np.convolve(n,np.ones(5)/5,'same');return n*np.exp(-55*t)*np.minimum(1,t/.008)
# 旋律（オリジナル）：(音, 拍)。0は休み
mel=[(77,.5),(0,.5),(81,.5),(77,.5),(84,1),(0,1),  (82,.5),(81,.5),(77,.5),(74,.5),(77,1),(0,1),
     (79,.5),(0,.5),(82,.5),(79,.5),(86,1),(84,1),  (82,.5),(79,.5),(76,.5),(79,.5),(84,1),(0,1),
     (81,.5),(84,.5),(0,.5),(81,.5),(77,1),(0,1),  (74,.5),(77,.5),(82,.5),(77,.5),(86,1),(0,1),
     (84,.5),(82,.5),(79,.5),(76,.5),(79,.5),(82,.5),(76,1),  (77,1),(84,.5),(0,.5),(77,1),(0,1)]
assert sum(l for _,l in mel)==32
b=0
for m,l in mel:
    if m: put(mokkin(m),b,.30,.15)
    b+=l
ch=[(41,(65,69,72)),(38,(65,69,74)),(43,(62,67,70)),(36,(64,67,70)),(41,(65,69,72)),(46,(65,70,74)),(36,(64,67,70)),(41,(65,69,72))]
for i,(r,c) in enumerate(ch):
    o=i*4; fifth=r+7
    put(pizz(r,.6,5),o,.42); put(pizz(fifth,.6,5),o+2,.34)
    for k in (1,3):
        for n in c: put(pizz(n),o+k,.075,-.3)
    put(poku(880),o+1.5,.10,.4); put(poku(1175),o+3.5,.08,.4)
    for k in range(8): put(shaker(),o+k/2,.05 if k%2 else .028,-.45)
X=X/np.abs(X).max()*.5
wavfile.write(sys.argv[1],SR,(X*32767).astype(np.int16)); print(N/SR,'秒')
