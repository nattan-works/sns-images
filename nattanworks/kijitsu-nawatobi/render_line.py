from playwright.sync_api import sync_playwright
import os,sys,subprocess,numpy as np
from scipy.io import wavfile
D=21.2;F=30;R=48000
os.makedirs('/tmp/fr',exist_ok=True)
only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('line.html'));g.wait_for_timeout(500)
    for i in ([int(t*F) for t in only] or range(int(D*F))):
        g.evaluate(f'render({i/F})');g.screenshot(path=f'/tmp/fr/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only: sys.exit()
a=np.zeros(int(D*R))
def add(t,s):
    i=int(t*R);s=s[:len(a)-i];a[i:i+len(s)]+=s
def pop(f=620,v=.35):
    t=np.arange(int(.16*R))/R;return v*np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*28)
def tap(v=.12):
    t=np.arange(int(.03*R))/R;return v*np.sin(2*np.pi*1500*t)*np.exp(-t*220)
def don(v=.6):
    t=np.arange(int(.6*R))/R;return v*np.sin(2*np.pi*(150*t-90*t*t))*np.exp(-t*7)
for t,f in((0.02,560),(.4,640),(.7,720),(5.35,640)):add(t,pop(f))
for i in range(10):add(3.7+i*.1,tap());add(5.5+i*.055,tap(.08))
add(1.05,don());add(7.6,don(.6))
for i,t in enumerate((6.35,6.75,7.15)):add(t,pop(300-40*i,.4))
for i in range(11):add(8.65+i*.37,don(.22)[:int(.12*R)])
add(10.8,don(.5));add(13.0,pop(500));add(15.1,pop(640));add(15.95,pop(720));add(16.07,pop(960));add(17.0,don(.4));add(18.2,don(.35))
wavfile.write('/tmp/a.wav',R,(np.clip(a,-1,1)*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/fr/%04d.jpg -i /tmp/a.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest nawatobi-reel.mp4',shell=True,check=True)
