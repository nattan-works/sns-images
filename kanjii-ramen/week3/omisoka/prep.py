import subprocess,cv2,numpy as np
from scipy.io import wavfile
W='/home/claude/sns-images/kanjii-ramen/week3/omisoka/'
for s,d in (('q.wav','q'),('a.wav','a'),('o.wav','ochi'),('z/om_e.wav','e'),('z/om_w.wav','w')):
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-ar','44100','-ac','1','t.wav'],check=True)
    r,x=wavfile.read('t.wav');e=np.abs(x.astype(float));i=np.where(e>e.max()*.02)[0];x=x[max(0,i[0]-900):i[-1]+2600]
    wavfile.write('t2.wav',r,x);subprocess.run(['ffmpeg','-v','error','-y','-i','t2.wav','-af','loudnorm=I=-16:TP=-2','-ar','44100',W+f'voice/omisoka_{d}.wav'],check=True);print(d,len(x)/r)
rng=np.random.default_rng(3)
for s,d in (('n1.png','omisoka'),('n2.png','omisoka_ochi')):
    im=cv2.resize(cv2.imread(s),(1080,1920),interpolation=cv2.INTER_LANCZOS4);cv2.imwrite(W+f'ill/1231_{d}.png',im)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p {W}scene/{d}.mp4'.split(),stdin=subprocess.PIPE)
    N=240
    for k in range(N):
        z=1+.05*k/N;b=3*np.sin(k/30*2*np.pi*.9)
        M=np.float32([[z,0,540*(1-z)],[0,z,1000*(1-z)+b]]);p.stdin.write(cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close();p.wait()
