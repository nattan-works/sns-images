from playwright.sync_api import sync_playwright
import os,sys,subprocess,re,numpy as np
from scipy.io import wavfile
D=18.5;F=30;R=48000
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
add(0,don(.6));add(.02,pop(520));add(1.52,pop(760));add(2.47,don(.45))
for q in range(6): add(3.6+q*.09,tap(.18))
add(4.2,pop(240,.5));add(4.32,pop(200,.5))
for q in range(7): add(4.55+q*.08,tap(.18))
for q in range(7): add(5.25+q*.125,tap(.16))
add(6.1,bell(880,.14,14,.3));add(6.35,bell(1318.5,.16,6,.8));yatta(7.05,.13)
_add=add
def add(t,s): _add(t-.35,s)   # 「間に合った」を短くした分
add(7.95,pop(760));add(9.0,pop(240,.5));add(10.2,pop(620));add(11.12,bell(880,.12,14,.3))
add(12.45,tap(.3));add(12.6,bell(1318.5,.14,6,.8));kiran(13.5)
add(15.2,pop(560));yatta(15.95);kiran(17.45,.08)
wavfile.write('/tmp/t.wav',R,(np.clip(a,-1,1)*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/tk/%04d.jpg -i /tmp/t.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest ticket-reel-x.mp4',shell=True,check=True)
