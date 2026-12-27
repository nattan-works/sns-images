import cv2,numpy as np,subprocess,wave,math,sys
from playwright.sync_api import sync_playwright
F=30;WH=(1080,1920);Q0,A0,R0,E0,END=4.4,7.8,10.5,18.75,21.0
c=cv2.VideoCapture('four.mp4');op=[]
while True:
    k,f=c.read()
    if not k:break
    op.append(f)
LA,LB,LC=[cv2.imread(f'L{x}.png') for x in 'ABC'];S2=cv2.imread('s2.png')
ST='-webkit-text-stroke:%dpx #111;paint-order:stroke fill'
J="font-family:'Noto Sans CJK JP';font-weight:900"
def T(y,sz,h,st=16,x=''): return f'<div style="position:absolute;top:{y}px;left:0;right:0;font-weight:900;font-size:{sz}px;line-height:1.15;white-space:nowrap;color:#fff;{ST%st};{x}">{h}</div>'
Y=lambda s:f'<span style="color:#FFD21F">{s}</span>'
def pill(y,l,t,on=0): return f'<div style="position:absolute;top:{y}px;left:210px;width:660px;box-sizing:border-box;border-radius:26px;background:{"#1FA45B" if on else "#fff"};color:{"#fff" if on else "#111"};font-weight:800;font-size:56px;line-height:1;padding:24px 30px;text-align:left;box-shadow:0 5px 14px #0006"><span style="color:{"#fff" if on else "#E53935"};margin-right:24px">{l}</span>{t}</div>'
def quiz(n): return T(276,60,'Quick! Say this:',14)+T(338,196,'どうぞ',26,J+';color:#FFD21F')+T(588,52,'dōzo = ?',13)+pill(740,'A','Go ahead!')+pill(864,'B','Goodbye!')+pill(988,'C','One more!')+f'<div style="position:absolute;top:1118px;left:465px;width:150px;height:150px;border-radius:80px;background:#E53935;color:#fff;font-weight:900;font-size:104px;line-height:150px">{n}</div>'
def hd(n,h): return T(272,46,'Good manners at photo spots',12)+f'<div style="position:absolute;top:346px;left:0;right:0;white-space:nowrap"><span style="display:inline-block;vertical-align:middle;width:104px;height:104px;border-radius:60px;background:#1FA45B;color:#fff;font-weight:900;font-size:72px;line-height:104px;margin-right:22px">{n}</span><span style="vertical-align:middle;font-weight:900;font-size:84px;color:#fff;{ST%18}">{h}</span></div>'
H={'q3':quiz(3),'q2':quiz(2),'q1':quiz(1),
'a':T(270,200,'どうぞ',26,J+';color:#FFD21F')+T(520,84,'= Go ahead!',18),
'r1':hd(1,'Line up'),
'r2':hd(2,'Take 2 or 3')+T(1050,104,'ハイ、チーズ！',22,J+';color:#FFD21F')+T(1180,46,'Hai, chiizu! = Say cheese!',13),
'r3':hd(3,'Let them go next')+T(1050,104,'つぎ、'+'<span style="color:#FFD21F">どうぞ！</span>',22,J)+T(1180,46,'Tsugi, dōzo! = You’re next!',13),
'e1':T(300,84,'Back in line!',18)+T(440,56,'Didn’t get it? Watch it again!',14),
'e2':T(356,77,'<span style="visibility:hidden;-webkit-text-stroke:0">DON’T say </span>'+Y('“ONE MORE”'),18).replace('-webkit-text-stroke:18px','-webkit-text-stroke:20px')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=b.new_page(viewport={'width':1080,'height':1920});O={}
    for k,h in H.items():
        v.set_content('<body style="margin:0;width:1080px;height:1920px;position:relative;font-family:Poppins;text-align:center">'+h+'</body>');v.wait_for_timeout(350);v.screenshot(path='o.png',omit_background=True);o=cv2.imread('o.png',-1);O[k]=(o[:,:,:3].astype(np.float32),o[:,:,3:]/255.)
    b.close()
def al(f,k,pop=1.):
    o,a=O[k]
    if pop<1: M=cv2.getRotationMatrix2D((540,440),0,.8+.2*pop);o=cv2.warpAffine(o,M,WH);a=cv2.warpAffine(a.astype(np.float32),M,WH)[:,:,None]*min(1,pop*1.4)
    return (f*(1-a)+o*a).astype(np.uint8)
def cover(i,z=1.,ux=.5,uy=.5):
    h,w=i.shape[:2];s=max(1080/w,1920/h)*z;vw,vh=1080/s,1920/s;x=(w-vw)*ux;y=(h-vh)*uy
    return cv2.warpAffine(i,np.float32([[s,0,-x*s],[0,s,-y*s]]),WH,flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def bulge(i,cx,cy,R,k):  # 服の顔だけ、おなかの前でふくらむ
    x0,y0=cx-R,cy-R;r=i[y0:cy+R,x0:cx+R];yy,xx=np.mgrid[0:2*R,0:2*R].astype(np.float32);d=np.hypot(xx-R,yy-R)/R;w=np.clip(1-d*d,0,1)**1.5;m=1-k*w
    o=i.copy();o[y0:cy+R,x0:cx+R]=cv2.remap(r,(xx-R)*m+R,(yy-R)*m+R,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return o
def frame(i,b=16): return cv2.copyMakeBorder(i,b,b,b,b,cv2.BORDER_CONSTANT,value=(252,252,252))
def put(f,ph,cx,cy,an,s=1.):
    h,w=ph.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,s);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    k=cv2.warpAffine(np.full((h,w),255,np.uint8),M,WH);g=cv2.GaussianBlur(np.roll(k,12,0),(0,0),10);f=(f*(1-.35*(g/255.)[:,:,None])).astype(np.uint8)
    q=cv2.warpAffine(ph,M,WH,flags=cv2.INTER_AREA);a=(k/255.)[:,:,None];return (f*(1-a)+q*a).astype(np.uint8)
rs=lambda i,w:cv2.resize(i,(w,int(w*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA)
bgR=(cv2.GaussianBlur(S2,(0,0),22)*.72).astype(np.uint8);bgR=cv2.resize(bgR,WH)
p1=frame(rs(LC[905:1385,45:525],620));P3=cv2.imread('p3.png');P5=cv2.imread('p5.png');p2=frame(rs(P3[0:620],600));p5=frame(rs(P5[20:640,120:960],600));p3=frame(rs(LB[700:1500,60:1170],720));s0=frame(rs(S2[850:1600,380:1080],520))
pop=lambda u:1. if u>=1 else (0 if u<=0 else 1-math.exp(-6*u)*math.cos(8*u))
def draw(t):
    if t<A0:
        u=(t-Q0)/(A0-Q0);f=(cover(LA,1.12+.05*u,.12,.8)*.55).astype(np.uint8);n=3-min(2,int((t-Q0-1.0)/.8)) if t>Q0+1.0 else 3;return al(f,f'q{n}',pop((t-Q0)/.25))
    if t<R0:
        u=(t-A0)/(R0-A0);f=cover(bulge(LB,339,1410,190,.16*abs(math.sin(t*5))),1+.05*u,.4,1);return al(f,'a',pop((t-A0)/.25))
    if t<E0:
        s=t-R0;f=bgR
        if s<1.7: return al(put(f,p1,540,800,-2.5,pop(s/.25)),'r1')
        if s<5.45:
            w=s-1.7
            if w>=3.05: f=put(f,p2,400,740,-7,1+.05*math.exp(-(w-3.05)*14))
            if w>=3.4: f=put(f,p5,690,800,6,1+.05*math.exp(-(w-3.4)*14))
            if w<3.05: f=put(f,s0,540,765,0,1+.02*w)
            return al(f,'r2')
        return al(put(f,p3,540,755,2,pop((s-5.45)/.25)),'r3')
    s=t-E0;I=bulge(LC,747,1737,215,.2*abs(math.sin(t*6)));u=min(1,max(0,(s-1.2)/.75));u=u*u*(3-2*u)
    z0=max(1080/1190,1920/2160);x0=-(1190*z0-1080)*.55;y0=-(2160*z0-1920);z1=1.065;x1=538-682*z1;y1=1075-1322*z1
    z=z0+(z1-z0)*u;f=cv2.warpAffine(I,np.float32([[z,0,x0+(x1-x0)*u],[0,z,y0+(y1-y0)*u]]),WH,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if s<1.25: return al(f,'e1',pop(s/.25))
    f=al(f,'e2');k=(t-(END-5/F))*F   # 最後の5コマで、最初のコマにとけこむ
    if k>-.01: w=[.18,.42,.66,.86,.96][min(4,int(k+.01))];f=cv2.addWeighted(f,1-w,op[0],w,0)
    return f
if len(sys.argv)>1:
    L=[]
    for t in map(float,sys.argv[1:]): L.append(cv2.resize(draw(t),(480,853),interpolation=cv2.INTER_AREA))
    cv2.imwrite('fs.jpg',np.vstack([np.hstack(L[:4]),np.hstack(L[4:8])]));sys.exit()
sr=44100;N=int(END*sr);M=np.zeros(N)
def rd(f):
    subprocess.run(f'ffmpeg -y -loglevel error -i {f} -ar {sr} -ac 1 _.wav',shell=True);w=wave.open('_.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def add(x,t,g=1.): i=int(t*sr);x=x[:max(0,N-i)];M[i:i+len(x)]+=x*g
bg=rd('/home/claude/sns-images/scripts/bgm/bgm_kanjii_03.wav');g=.17;fo=np.ones(int(1.62*sr));fo[-400:]=np.linspace(1,0,400)
add(bg[:len(fo)]*fo,0,g*.25);L=int((END-Q0)*sr);x=np.tile(bg,2)[:L].copy();x[-900:]*=np.linspace(1,0,900)
duck=np.ones(L)
def cut(n,*p,gap=.1):
    x=rd(f'en{n}.wav');o=[]
    for a,b in p:
        y=x[int(a*sr):int(b*sr)].copy();k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);o+=[y,np.zeros(int(gap*sr))]
    y=np.concatenate(o[:-1]);return y/np.sqrt(np.mean(y**2))*.13
def jv(f): x=rd(f);return x/np.sqrt(np.mean(x[abs(x)>.01]**2))*.13
V=[(cut(1,(.37,1.02),(1.58,2.28),gap=.03),.0),(cut(2,(.44,1.04),(1.62,3.02),gap=.12),2.25),(cut(3,(.38,.8),(1.18,1.82),gap=.08),Q0+.02),(jv('j1.wav'),Q0+1.3),
(jv('j1.wav'),A0+.12),(cut(4,(.44,1.15),(2.05,2.9)),A0+.95),
(cut(5,(.45,.92),(1.23,1.8)),R0+.1),(cut(5,(2.4,3.97)),R0+1.72),(jv('j2.wav'),R0+3.25),(cut(5,(5.48,6.55)),R0+5.5),(jv('j3.wav'),R0+6.5),(cut(6,(1.13,1.98)),END-.87)]
for vx,t in V: print(round(t,2),"-",round(t+len(vx)/sr,2))
for vx,t in V:
    if t<Q0-.1: continue
    a=int(max(0,t-Q0-.05)*sr);duck[a:a+len(vx)+int(.12*sr)]=.38
duck=np.convolve(duck,np.ones(1500)/1500,'same');add(x*duck,Q0,g)
subprocess.run(f'ffmpeg -y -loglevel error -i four.mp4 -vn -ar {sr} -ac 1 f4.wav',shell=True);q=rd('f4.wav');q[:int(1.6*sr)]*=.10;add(q,0,1)
for vx,t in V: add(vx,t,1.35)
def tone(fr,d,k): n=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*fr*n)*np.exp(-n*k)
for i in range(3): add(tone(1050,.14,18),Q0+1.0+.8*i,.2)
add(tone(1568,.7,5)+.6*tone(2093,.7,6),A0,.2)
R=np.random.default_rng(3)
for t in (R0+1.7+1.62,):  # シャッター1枚目は掛け声の直後
    pass
for t in (R0+4.75,R0+5.1):
    for d,q in((0,.5),(.045,.35)): n=int(.03*sr);add(R.normal(size=n)*np.exp(-np.arange(n)/(.006*sr)),t+d,q*.6)
M=np.tanh(M*1.25);M=M/abs(M).max()*.84
w=wave.open('full.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((M*32767).astype('<i2').tobytes());w.close()
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {F} -i - -i full.wav -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest v23.mp4'.split(),stdin=subprocess.PIPE)
for i in range(int(END*F)):
    t=i/F;f=op[min(i,len(op)-1)] if t<Q0-1e-6 else draw(t);ff.stdin.write(np.ascontiguousarray(f).tobytes())
ff.stdin.close();ff.wait()
