"""21秒ぴったり・8小節でつながるオリジナルBGM。音の余韻は先頭に回り込ませるので切れ目がない"""
import re,numpy as np
from scipy.io import wavfile
src=open('/home/claude/nattan-works/sns-images/scripts/bgm/make_bgm.py').read()
SR=44100;f=lambda m:440*2**((m-69)/12)
exec(src[src.index("def pluck"):src.index("if kind ==")])
DUR=21.0;N=int(SR*DUR);beat=DUR/32;L=np.zeros(N);R=np.zeros(N)
def put(s,b,pan=0.):
    ix=(int(b*beat*SR)+np.arange(len(s)))%N
    np.add.at(L,ix,s*(1-pan)*.5);np.add.at(R,ix,s*(1+pan)*.5)
mel=[[(72,1),(74,.5),(76,.5),(79,1),(76,1)],[(74,1),(72,.5),(69,.5),(72,1),(74,1)],[(76,1),(79,.5),(81,.5),(79,1),(76,1)],[(74,.5),(76,.5),(79,.5),(76,.5),(74,2)],
[(76,.5),(76,.5),(79,1),(81,.5),(79,.5),(76,1)],[(74,.5),(76,.5),(74,.5),(69,.5),(72,1),(76,1)],[(81,.5),(79,.5),(76,.5),(79,.5),(81,1),(84,1)],[(79,.5),(76,.5),(74,.5),(76,.5),(74,.5),(72,.5),(74,1)]]
ch=[48,45,41,43,48,45,41,43]
for b,(m,c) in enumerate(zip(mel,ch)):
    t=b*4
    for n,l in m: put(pluck(n,1.3,4,3.3)*.24,t,.2);t+=l
    for k in range(4):
        put(bass(c,.5)*.3,b*4+k)
        put(pluck(c+(24 if k%2 else 19),.45,2,8)*.08,b*4+k+.5,-.35)
        if k in(1,3): put(pluck(c+31,.4,2,9)*.08,b*4+k,-.3);put(clap()*.035,b*4+k,.1)
for n,o in zip((79,84,88),(0,.17,.34)): put(bell(n)*.13,22+o,.1)   # クイズの答えの「ピンポン」
for b in (17.2,18.67,20.33): put(pluck(91,.15,2,30)*.07,b,0)
st=np.stack([L,R],1);st=st/abs(st).max()*.5
wavfile.write('bgm_walk_21s.wav',SR,(st*32767).astype(np.int16));print('つなぎ目',abs(st[0]-st[-1]).max())
