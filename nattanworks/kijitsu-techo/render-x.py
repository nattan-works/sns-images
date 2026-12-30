from playwright.sync_api import sync_playwright
import os,sys,subprocess,re,numpy as np
from scipy.io import wavfile
D=9.0;F=30;R=48000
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
for t in(.5,1.0,*[1.7+q*.085 for q in range(9)]): add(t,tap(.3))
for q in range(3): add(2.64+q*.2,don(.35))
add(3.5,don(.5));add(4.86,tap(.6));add(4.9,tap(.4));add(5.18,pop(620));add(5.38,pop(880,.25))
for q in range(3): add(5.82+q*.1,pop(560+q*90,.25))
kiran(6.6,.09);add(7.6,pop(700,.3));add(7.8,pop(840,.3))
from bgm import make
m=make();o=m*.3+a*.75;o=np.tanh(o*1.1)   # 曲はうっすら。効果音が前
wavfile.write('/tmp/m.wav',R,(m.T*.5*32767).astype('int16'));wavfile.write('/tmp/t.wav',R,(np.clip(o,-1,1).T*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/tk/%04d.jpg -i /tmp/t.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest techo-reel-x.mp4',shell=True,check=True)
