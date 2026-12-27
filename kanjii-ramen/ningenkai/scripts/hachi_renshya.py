import cv2,numpy as np,subprocess,wave,math
from playwright.sync_api import sync_playwright
F=30;N=60;base=cv2.imread('s2.png');P=[cv2.imread(f'p{n}.png') for n in range(1,7)]
cs="-webkit-text-stroke:20px #111;paint-order:stroke fill"
top=f'''<div style="position:absolute;top:272px;left:65px;right:65px"><span style="display:inline-block;background:#fff;color:#111;font-weight:700;font-size:46px;line-height:1;padding:14px 26px;border-radius:16px;white-space:nowrap">POV: your first photo in Japan</span></div>
<div style="position:absolute;top:356px;left:0;right:0;font-weight:900;font-size:77px;line-height:1.15;white-space:nowrap;color:#fff;{cs}"><span style="color:#FF4B3E">DON’T</span> say <span style="color:#FFD21F">“ONE MORE”</span></div>'''
def al(img,ov):
    a=ov[:,:,3:]/255.;return (img*(1-a)+ov[:,:,:3]*a).astype(np.uint8)
with sync_playwright() as p:
    c=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=c.new_page(viewport={'width':1080,'height':1920})
    def sh(h,f): v.set_content('<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center">'+h+'</body>');v.wait_for_timeout(60);v.screenshot(path=f,omit_background=True);return cv2.imread(f,-1)
    v.set_content('<body style="font-family:Poppins">a');v.wait_for_timeout(400)
    T=sh(top,'tt.png')
    C={n:sh(f'<div style="position:absolute;top:492px;right:66px;transform:rotate(5deg);background:#E53935;color:#fff;border-radius:22px;padding:12px 24px;font-weight:900;font-size:66px;line-height:1.05;min-width:120px;box-shadow:0 4px 14px #0007"><div style="font-size:30px;font-weight:700">PHOTO</div>#{n}</div>','cc.png') for n in range(1,38)}
    c.close()
def pr(k,wd,z,ox,oy):
    i=P[k];h,w=i.shape[:2];ch=min(h,int(w/z*1.12));cw=int(w/z);x=int((w-cw)*ox);y=int((h-ch)*oy);i=i[y:y+ch,x:x+cw]
    i=cv2.resize(i,(wd,int(wd*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA);b=max(12,wd//45);return cv2.copyMakeBorder(i,b,b,b,b,cv2.BORDER_CONSTANT,value=(252,252,252))
def put(f,ph,cx,cy,an,s=1.):
    h,w=ph.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,s);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    k=cv2.warpAffine(np.full((h,w),255,np.uint8),M,(1080,1920),flags=cv2.INTER_AREA)
    g=cv2.GaussianBlur(np.roll(k,10,0),(0,0),9);f=(f*(1-.35*(g/255.)[:,:,None])).astype(np.uint8)
    q=cv2.warpAffine(ph,M,(1080,1920),flags=cv2.INTER_LINEAR);a=(k/255.)[:,:,None];return (f*(1-a)+q*a).astype(np.uint8)
r=np.random.default_rng(4);ev=[]
for j,(k,x,y,a) in enumerate([(0,520,1190,-4),(1,565,1230,5),(2,520,1150,-3),(3,560,1200,4),(4,530,1230,-5),(5,545,1200,3)]): ev.append((10+j*4,k,850,1,.5,0,x,y,a))
G=[(230,760),(850,1690),(860,900),(220,1660),(540,1250),(240,1200),(850,1300),(540,1720),(560,800),(200,1430),(880,1100),(400,1500),(700,1480),(330,960),(760,1790),(280,1800),(900,1500),(560,1080)]
for j,(x,y) in enumerate(G): ev.append((34+j,[0,3,4,1,5,2][j%6],int(r.integers(470,560)),[1,1.35,1.15][j%3],.5,[0,.25,.1][j%3],x,y,float(r.uniform(-13,13))))
num=[8]+[8+round(29*(e+1)/len(ev)) for e in range(len(ev))]
sr=44100;s=np.zeros(sr*2);R=np.random.default_rng(1)
def ck(t,v):
    for d,g in((0,1),(.045,.7)):
        i=int((t+d)*sr);n=int(.03*sr)
        if i+n<len(s): s[i:i+n]+=v*g*R.normal(size=n)*np.exp(-np.arange(n)/(.006*sr))
ck(0,.55);[ck(e[0]/F,.5) for e in ev]
w=wave.open('ck2.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(s*.5,-1,1)*32000).astype('<i2').tobytes());w.close()
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {F} -i - -i ck2.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -shortest two.mp4'.split(),stdin=subprocess.PIPE)
pile=base.copy();n=0
for i in range(N):
    if i<10: z=1.02+.03*math.exp(-i/3)+.002*i;M=cv2.getRotationMatrix2D((560,1000),.3*math.sin(i*.5),z);f=cv2.warpAffine(base,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE);pile=f
    else:
        for e in [e for e in ev if e[0]==i]: pile=put(pile,pr(*e[1:6]),*e[6:]);n+=1
        f=pile
        L=ev[n-1]
        if i-L[0]==0 and i<34: pass
        z=1+.012*math.exp(-(i-L[0])/1.5)+(.0008*max(0,i-52));M=cv2.getRotationMatrix2D((540,1100),0,z);f=cv2.warpAffine(f,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    f=al(al(f,C[num[n]]),T);ff.stdin.write(f.tobytes())
    if i in(0,12,20,30,38,45,59): cv2.imwrite(f'k{i}.jpg',cv2.resize(f,(480,853),interpolation=cv2.INTER_AREA))
    if i==59: cv2.imwrite('last.jpg',f)
ff.stdin.close();ff.wait()
cv2.imwrite('sh2.jpg',np.vstack([np.hstack([cv2.imread(f'k{i}.jpg') for i in (0,12,20)]),np.hstack([cv2.imread(f'k{i}.jpg') for i in (30,38,59)])]))
