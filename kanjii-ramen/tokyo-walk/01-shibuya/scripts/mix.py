import subprocess,numpy as np
from scipy.io import wavfile
SR=44100;N=21*SR;v=np.zeros(N);b=21/32
# 番号:(開始,速さ,切る長さ,終わりの上限)
C={1:(.12,1,1.36,2.2),2:(3.05,1,None,9*b),3:(9*b+.12,1.12,None,15*b),4:(15*b+.05,1.1,None,17*b),5:(17*b+.1,1,None,22*b),6:(22*b+.3,1.0,None,26*b),7:(26*b+.03,1.19,None,20.98)}
for n,(s,sp,cut,lim) in C.items():
    f=f'voice/t{n}.wav';tr=f'atrim=0:{cut},afade=t=out:st={cut-.05}:d=0.05,' if cut else ''
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'{tr}atempo={sp},loudnorm=I=-16:TP=-2:LRA=7,aresample=44100','-ac','1','x.wav'],check=True)
    a=wavfile.read('x.wav')[1]/32768;i=int(s*SR);print(n,round(s,2),'→',round(s+len(a)/SR,2),'上限',round(lim,2),'OK' if s+len(a)/SR<=lim else '★はみ出し');a=a[:N-i];v[i:i+len(a)]+=a
wavfile.write('voice_only.wav',SR,(np.clip(v,-1,1)*32767).astype(np.int16))
m=wavfile.read('bgm_walk_21s.wav')[1]/32768*.55
e=(np.abs(v)>.01).astype(float);w=int(.3*SR);k=np.hanning(w);k/=k.sum()
from scipy.signal import fftconvolve
e=np.clip(fftconvolve(np.r_[e[-w:],e,e[:w]],k,'same')[w:-w]*2.2,0,1)
o=m*(1-.5*e)[:,None]+v[:,None]*.9;print('peak',abs(o).max());o/=max(1,abs(o).max()/.95)
wavfile.write('mix.wav',SR,(o*32767).astype(np.int16))
