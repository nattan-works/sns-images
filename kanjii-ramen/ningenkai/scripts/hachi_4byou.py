import cv2,numpy as np,subprocess,wave,math
from playwright.sync_api import sync_playwright
F=30;L=cv2.imread('LA.png');h,w=L.shape[:2]
last=cv2.imread('last.jpg')
with sync_playwright() as p:
    c=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=c.new_page(viewport={'width':1080,'height':1920})
    v.set_content('''<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center"><div style="position:absolute;top:300px;left:0;right:0;font-weight:900;font-size:104px;line-height:1.12;color:#fff;-webkit-text-stroke:20px #111;paint-order:stroke fill">They’re <span style="color:#FFD21F">ALL</span><br>waiting.</div></body>''');v.wait_for_timeout(500);v.screenshot(path='tw.png',omit_background=True);c.close()
T=cv2.imread('tw.png',-1);a=T[:,:,3:]/255.
def mb(f,k):
    k=max(1,int(k));return f if k<3 else cv2.blur(f,(k,1))
def crop(u):  # u 0..1 左から右へ
    z=1920/h*1.12;W=int(w*z);H=int(h*z);r=cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA);x=int((W-1080)*u);y=int((H-1920)*.8);return r[y:y+1920,x:x+1080]
subprocess.run('ffmpeg -y -loglevel error -i two.mp4 -vn -ar 44100 -ac 1 t2.wav',shell=True)
r=wave.open('t2.wav');s2=np.frombuffer(r.readframes(r.getnframes()),'<i2').astype(np.float32)/32768;sr=44100;S=np.zeros(int(sr*4.2));S[:min(len(s2),2*sr)]=s2[:2*sr]
R=np.random.default_rng(2);n=int(.28*sr);x=np.cumsum(R.normal(size=n));x-=np.convolve(x,np.ones(400)/400,'same');x/=abs(x).max();i=int(1.95*sr);S[i:i+n]+=.45*x*np.sin(np.pi*np.arange(n)/n)**2
for t,q in((2.5,.16),(3.3,.16)):   # しーんの「…コツ」
    k=int(.05*sr);i=int(t*sr);S[i:i+k]+=q*np.sin(2*np.pi*900*np.arange(k)/sr)*np.exp(-np.arange(k)/(.012*sr))
W=wave.open('four.wav','wb');W.setparams((1,2,sr,0,'NONE',''));W.writeframes((np.clip(S,-1,1)*32000).astype('<i2').tobytes());W.close()
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {F} -i - -i four.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -shortest four.mp4'.split(),stdin=subprocess.PIPE)
c=cv2.VideoCapture('two.mp4');fr=[]
while True:
    ok,f=c.read()
    if not ok: break
    ff.stdin.write(f.tobytes());last=f
pan=8
for i in range(66):
    if i<pan:
        u=(i+1)/pan;e=u*u*(3-2*u);d=int(1080*e);n0=crop(0);f=np.hstack([last[:,d:],n0[:,:d]]) if 0<d<1080 else (n0 if d>=1080 else last);f=mb(f,150*math.sin(math.pi*u))
    else:
        t=(i-pan)/(66-pan-1);e=min(1,max(0,(t-.18)/.6));e=e*e*(3-2*e);f=crop(e)
        if i>=pan+4: f=(f*(1-a)+T[:,:,:3]*a).astype(np.uint8)
    ff.stdin.write(np.ascontiguousarray(f).tobytes())
    if i in(4,14,36,65): cv2.imwrite(f'v{i}.jpg',cv2.resize(f,(480,853),interpolation=cv2.INTER_AREA))
ff.stdin.close();ff.wait();cv2.imwrite('sh4.jpg',np.hstack([cv2.imread(f'v{i}.jpg') for i in (4,14,36,65)]))
