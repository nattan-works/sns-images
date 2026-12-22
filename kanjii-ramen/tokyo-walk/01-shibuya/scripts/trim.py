import subprocess,numpy as np,sys
from scipy.io import wavfile
for n in sys.argv[1:]:
    subprocess.run(['ffmpeg','-v','error','-y','-i',n+'.wav','-ac','1','-ar','44100','m.wav'],check=True)
    sr,a=wavfile.read('m.wav');a=a/32768;w=441;e=np.sqrt(np.convolve(a**2,np.ones(w)/w,'same'));on=e>max(e)*.03
    ix=np.where(on)[0];s,t=max(0,ix[0]-900),min(len(a),ix[-1]+2500);a=a[s:t];on=on[s:t]
    
    out=[];i=0;G=int(.14*sr)
    while i<len(a):
        j=i
        while j<len(a) and on[j]==on[i]: j+=1
        seg=a[i:j]
        if not on[i] and len(seg)>G: print(n,'間',round(len(seg)/sr,2),'@',round(i/sr,2));seg=np.r_[seg[:G//2],seg[-G//2:]]
        out.append(seg);i=j
    a=np.concatenate(out);wavfile.write('t'+n+'.wav',sr,(a*32767).astype(np.int16));print(n,'長さ',round(len(a)/sr,2))
