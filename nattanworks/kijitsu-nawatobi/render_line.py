from playwright.sync_api import sync_playwright
import os,sys,subprocess,numpy as np
from scipy.io import wavfile
D=21.6;F=30;R=48000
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
def bell(f,v=.2,d=5,n=1.3):
    t=np.arange(int(n*R))/R;return v*sum(g*np.sin(2*np.pi*f*m*t)*np.exp(-t*d*k) for m,g,k in((1,1,1),(2,.35,1.6),(2.76,.22,2.4),(5.4,.08,4)))*np.minimum(1,t*400)
def kiran(t0,v=.2):   # きらん：お知らせが届いた音
    for i,f in enumerate((1318.5,1661.2,1975.5,2637)):add(t0+i*.055,bell(f,v,4.5))
def yatta(t0,v=.17):   # やった：タ・タ・ターン
    for q,fs,n in((0,(659.3,784),.35),(.13,(784,987.8),.35),(.26,(1046.5,1318.5,1568),1.5)):
        for f in fs:add(t0+q,bell(f,v,3.2 if n>1 else 9,n))
for t,f in((0.02,560),(.4,640),(2.65,720),(4.75,640)):add(t,pop(f))
for i in range(10):add(3.1+i*.1,tap());add(4.9+i*.055,tap(.08))
add(0,don());add(7.0,don(.6))
for i,t in enumerate((5.75,6.15,6.55)):add(t,pop(300-40*i,.4))
for i in range(11):add(8.05+i*.37,don(.22)[:int(.12*R)])
add(10.2,don(.5));add(12.4,pop(500));add(14.5,bell(880,.1,14,.3));kiran(15.35);yatta(17.85);kiran(19.4,.1)
wavfile.write('/tmp/a.wav',R,(np.clip(a,-1,1)*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/fr/%04d.jpg -i /tmp/a.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest nawatobi-reel.mp4',shell=True,check=True)
