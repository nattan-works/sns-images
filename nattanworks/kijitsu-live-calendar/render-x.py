from playwright.sync_api import sync_playwright
import os,sys,subprocess,re,numpy as np
from scipy.io import wavfile
D=10.4;X=.8;F=30;R=48000
os.makedirs('/tmp/tk',exist_ok=True)
only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('reel-x.html'));g.wait_for_timeout(600)
    for i in ([int(round(t*F)) for t in only] or range(round(D*F))):
        g.evaluate(f'render({i/F+1e-4})');g.screenshot(path=f'/tmp/tk/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only: sys.exit()
src=open('../kijitsu-nawatobi/render_line.py').read()
i=src.index('a=np.zeros');j=src.index('for t,f in((0.02')
exec(src[i:j])   # 音の作り方は「なわとび」と同じ
ad=lambda t,x:add(t+X+.4,x)   # 冒頭を0.8秒のばした分、あとを全部ずらす
add(0,don(.5));add(.12,pop(240,.4));add(.4,pop(300,.5));add(.85,tap(.5));add(.9,pop(420,.3))
yatta(.8+X,.09);add(2.26,tap(.5));add(2.3,tap(.35))
for q in range(6): ad(1.65+q*.11,tap(.16))
ad(3.2,tap(.5));ad(3.46,pop(620))
for q,f in enumerate((660,740,830,880,988)): ad(4.48+q*.08,bell(f,.08,14,.25))
for q in range(5): ad(5.2+q*.06,pop(520+q*70,.25))
ad(5.3,bell(880,.1,10,.4));kiran(6.08+X+.4,.09);add(8.6,pop(520,.35))
from bgm import make
m=make();c1,c2=int(1.2*R),int(1.6*R);fd=np.minimum(1,np.minimum(np.arange(c2-c1),np.arange(c2-c1)[::-1])/240);m=np.concatenate([m[:,:c2],m[:,c1:c2]*fd,m[:,c2:]],1);e1,e2=m.shape[1]-int(1.2*R),m.shape[1]-int(.4*R);m=np.concatenate([m[:,:e2],m[:,e1:e2],m[:,e2:]],1);h=int(X*R);m=np.concatenate([np.zeros((2,h)),m],1);k=int(.4*R);m[:,:k]+=m[:,h:h+k];m=m[:,:a.shape[-1]];o=m*.3+a*.75;o=np.tanh(o*1.1)   # 曲はうっすら。効果音が前
wavfile.write('/tmp/m.wav',R,(m.T*.5*32767).astype('int16'));wavfile.write('/tmp/t.wav',R,(np.clip(o,-1,1).T*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/tk/%04d.jpg -i /tmp/t.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest live-reel-x.mp4',shell=True,check=True)
