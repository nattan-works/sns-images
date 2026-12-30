from playwright.sync_api import sync_playwright
import os,sys,subprocess,re,numpy as np
from scipy.io import wavfile
D=13.9;F=30;R=48000
os.makedirs('/tmp/tk',exist_ok=True)
only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('reel-x.html'));g.wait_for_timeout(600)
    for i in ([int(round(t*F)) for t in only] or range(int(D*F))):
        g.evaluate(f'render({i/F+1e-4})');g.screenshot(path=f'/tmp/tk/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only: sys.exit()
src=open('../kijitsu-nawatobi/render_line.py').read()
i=src.index('a=np.zeros');j=src.index('for t,f in((0.02')
exec(src[i:j])   # 音の作り方は「なわとび」と同じ
_add=add
def add(t,s): _add(t if t<7.9 else t-.5 if t<9.2 else t-.9,s)   # 絵と同じ縮め方
yatta(0,.14);add(.95,tap(.5));add(1.0,tap(.35))
for q in range(9): add(1.45+q*.17,tap(.16))
add(3.15,don(.5));add(3.45,pop(240,.5));add(4.85,tap(.5));add(4.9,tap(.35));add(5.25,pop(620))
for q,f in enumerate((660,740,830,880,988)): add(6.95+q*.16,bell(f,.09,12,.3))
for q,x in enumerate((8.6,8.75,8.9,8.95,9.02)): add(x,pop(520+q*70))
add(9.75,bell(880,.12,10,.4));kiran(11.4,.1);yatta(13.05,.1)
from bgm import make
m=make();o=m*.3+a*.75;o=np.tanh(o*1.1)   # 曲はうっすら。効果音が前
wavfile.write('/tmp/m.wav',R,(m.T*.5*32767).astype('int16'));wavfile.write('/tmp/t.wav',R,(np.clip(o,-1,1).T*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/tk/%04d.jpg -i /tmp/t.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest live-reel-x.mp4',shell=True,check=True)
