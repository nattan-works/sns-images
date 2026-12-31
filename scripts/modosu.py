# 動画の終わりに「最初の画面に戻る」0.4秒を足す（前の画面が下へ流れ、最初の画面が上から入って止まる）
# 使い方：python3 scripts/modosu.py もと.mp4 できあがり.mp4 　音：最後の1拍(0.4秒)をくり返す
import subprocess,sys,numpy as np
from scipy.io import wavfile
src,out=sys.argv[1:];W,H,F,R=1080,1920,30,48000
Z=W*H*3;rd=lambda:subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
g=rd();a=b=None;cnt=0
while len(d:=g.stdout.read(Z))==Z:
    b=np.frombuffer(d,np.uint8).reshape(H,W,3);cnt+=1
    if a is None:a=b
add=[]
for i in range(5):                       # 5コマで入れかわる（動きのぶれつき）
    s=np.zeros((H,W,3),np.float32);n=8
    for k in range(n):
        p=(i+(k+1)/n*.8)/5;p=1-(1-p)**2;y=int(H*p)
        s+=np.concatenate([a[H-y:],b[:H-y]]) if y else b
    add.append((s/n).astype(np.uint8))
add+=[a]*7
w=subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(w,np.int16).reshape(-1,2).astype(float);n=cnt*R//F;x=np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
q=int(.4*R);z=x[-q:].copy();e=int(.004*R);r=np.linspace(0,1,e)[:,None];z[:e]*=r;x[-e:]*=r[::-1];z[-e:]*=r[::-1]
t=np.arange(int(.17*R))/R;s=np.random.default_rng(1).normal(size=len(t))*np.sin(np.pi*t/.17)**2*900;z[:len(t)]+=s[:,None]  # シュッ
wavfile.write('/tmp/md.wav',R,np.clip(np.vstack([x,z]),-32768,32767).astype(np.int16))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','/tmp/md.wav','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],stdin=subprocess.PIPE)
g=rd()
while len(d:=g.stdout.read(Z))==Z:p.stdin.write(d)
for f in add:p.stdin.write(f.tobytes())
p.stdin.close();assert p.wait()==0
