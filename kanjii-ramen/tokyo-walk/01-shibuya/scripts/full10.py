import cv2,numpy as np,subprocess,re,math
from PIL import Image,ImageOps
from playwright.sync_api import sync_playwright
css=re.search(r"css='''(.*?)'''",open('b.py').read(),re.S).group(1)+'body{background:transparent}ruby{ruby-align:center}.card rt{font-size:36px;letter-spacing:4px}'
jp=lambda h,sz=120:f'<div class="jp big" style="font-size:{sz}px;line-height:1.25">{h}</div>'
card=lambda top,h:f'<div class=c style="top:{top}px"><div class=card style="padding:18px 44px 22px;max-width:980px">{h}</div></div>'
pn=lambda t:''
ro=lambda t:f'<div style="font-size:42px;color:#555">{t}</div>'
kj=lambda t:f'<div style="font-size:42px;margin-top:10px;border-top:4px dashed #ccc;padding-top:10px">{t}</div>'
SENT='らーめん<ruby>や<rt>屋</rt></ruby>さんが<br><span class=red>たくさん</span>'
Q=lambda n:card(350,jp(SENT,96)+ro('ramen-ya-san ga <b class=red>takusan</b>'))+f'<div class="c ol" style="top:752px;font-size:66px">takusan means...? <span style="color:#FFD43B">{n}</span></div><div class=c style="top:880px"><span class=ch><b>A</b>A few</span><span class=ch><b>B</b>A lot</span><span class=ch><b>C</b>Closed</span></div>'
P={'A':'<div class="c ol" style="top:335px;font-size:205px;line-height:1.1;font-weight:900;letter-spacing:-2px;-webkit-text-stroke:30px #E53935">SHIBUYA</div><div class=c style="top:592px"><span class=tag style="font-size:58px">Can you find Kanjii? 👀</span></div>',
'B':pn('📍 Word 1')+card(350,jp('<ruby>しぶや<rt>渋谷</rt></ruby>')+ro('Shibuya')+kj('<span class="jp red">谷</span> (ya) = valley'))+'<div class=c style="top:1290px"><div class=n>Shibuya Scramble Crossing<br><small>Early morning = almost empty. Rare!</small></div></div>',
'C':'<div class=c style="top:760px"><span class=pin style="font-size:50px;border:5px solid #26324a">Heeey! 👋</span></div>',
'D':pn('📍 Word 2')+card(350,jp('<ruby>みやますざか<rt>宮益坂</rt></ruby>')+ro('Miyamasuzaka')+kj('<span class="jp red">坂</span> (saka / zaka) = slope, hill'))+'<div class=c style="top:1282px"><div class=n>A slope by Shibuya Station<br><small>Shibuya is a valley, so it has many slopes!</small></div></div>',
'L':'<div style="position:absolute;right:165px;top:1412px;font-family:VT323,\'Share Tech Mono\',\'Space Mono\',\'DejaVu Sans Mono\',monospace;font-size:47px;font-weight:700;line-height:1;color:#FFA63D;text-shadow:0 0 10px rgba(255,90,0,.9),0 0 3px #a33c00,0 2px 4px rgba(0,0,0,.6)">DEC 2026</div><div class=c style="top:256px"><span style="display:inline-block;background:rgba(229,57,53,.62);color:#fff;border-radius:40px;padding:6px 32px;font-size:38px">🇯🇵 Japan Trip ~Shibuya~</span></div>','K':'<div class=c style="top:380px"><div class="n" style="font-size:56px">Look! <span class="jp red">らーめん</span> 🍜<br><small>It says "ramen"!</small></div></div><div class=c style="top:700px"><div class=ar style="font-size:90px;line-height:80px">▼</div></div>','Q3':Q(3),'Q2':Q(2),'Q1':Q(1),
'E':card(345,jp('たくさん',130).replace('big','big red')+'<div style="font-size:64px">= a lot!</div>'+kj('らーめん<ruby>や<rt>屋</rt></ruby>さんが たくさん<br>There are lots of ramen shops.')),
'F':card(350,'<div style="font-size:56px;line-height:1.35">So many rivals...<br>Kanjii is worried. 😅</div><div class=red style="font-size:40px;margin-top:14px">Where is the first view from? 🤔<br>Comment <span style="-webkit-text-stroke:0">📍</span> and we&#39;ll tell you!</div>')}
css+='''.card{background:rgba(16,24,44,.20)!important;color:#fff;-webkit-text-stroke:9px rgba(24,34,58,.92);paint-order:stroke fill}
.card div{color:#fff!important}.card .red,.card .red *,.n .red{color:#FFD43B!important}.card div[style*=dashed]{border-top:3px solid rgba(255,255,255,.55)!important}
.big{-webkit-text-stroke:15px rgba(24,34,58,.92)}.big rt{-webkit-text-stroke:9px rgba(24,34,58,.92)}
.n,.tag,.pin{background:none!important;border:0!important;color:#fff;-webkit-text-stroke:10px rgba(24,34,58,.92);paint-order:stroke fill}.tag{color:#FFD43B}
.ch{background:rgba(16,24,44,.42);border:3px solid rgba(255,255,255,.85);color:#fff}.ch b{background:rgba(255,255,255,.92);color:#26324a}'''
css+='.big rt{font-size:46px;letter-spacing:4px}'
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
    for k,h in P.items():
        g.set_content(f'<meta charset=utf8><style>{css}</style>{h}');g.wait_for_timeout(300);g.screenshot(path=f'ov{k}.png',omit_background=True)
ov={k:cv2.imread(f'ov{k}.png',-1) for k in P}
ph=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/a1ee42c6-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR)
for x0,y0,x1,y1 in [(0,0,270,310),(540,330,602,735),(640,185,752,345),(895,1840,1118,2016),(1030,278,1118,425)]:
    p=26;a,b,c,d=max(0,y0-p),y1+p,max(0,x0-p),x1+p;R=ph[a:b,c:d]
    m=np.zeros(R.shape[:2],np.uint8);m[y0-a:y1-a,x0-c:x1-c]=255;m=cv2.blur(cv2.dilate(m,np.ones((17,17),np.uint8)),(17,17))[:,:,None]/255.
    R[:]=(R*(1-m)+cv2.GaussianBlur(R,(0,0),14)*m).astype(np.uint8)
ph=cv2.LUT(ph,np.array([min(255,255*(v/255*1.1)**.78) for v in range(256)],np.uint8))
def prep(f,boxes,sg=9,gam=.85,blue=.93):
    q=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/'+f+'-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR)
    for x0,y0,x1,y1 in boxes:
        p=16;a,b,c,d=max(0,y0-p),y1+p,max(0,x0-p),x1+p;R=q[a:b,c:d]
        m=np.zeros(R.shape[:2],np.uint8);m[y0-a:y1-a,x0-c:x1-c]=255;m=cv2.blur(cv2.dilate(m,np.ones((9,9),np.uint8)),(9,9))[:,:,None]/255.
        R[:]=(R*(1-m)+cv2.GaussianBlur(R,(0,0),sg)*m).astype(np.uint8)
    l=[np.array([min(255,255*(v/255*k)**gam) for v in range(256)],np.uint8) for k in (blue,1,1.05)]
    return cv2.merge([cv2.LUT(c,t) for c,t in zip(cv2.split(q),l)])
SL=prep('caaf0071',[(725,1160,788,1232),(1080,1170,1130,1215),(935,1185,995,1230)])
R1=prep('4455d321',[(628,1155,692,1280),(782,1150,852,1305),(846,1000,935,1115),(900,1240,985,1310),(1475,1285,1511,1340),(785,1300,858,1465),(1195,1110,1230,1215),(945,1155,1005,1330)],12)
R2=prep('c6e34877',[(930,425,1122,672),(1205,425,1388,690),(1100,640,1140,770),(612,780,772,965),(580,1365,752,1640),(1040,1345,1148,1510),(1190,1300,1340,1540)],14)
def view(q,cx,cy,w):
    z=1080/w;return cv2.warpAffine(q,np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def over(d,s,al=1.):
    ys=np.where(s[:,:,3].any(1))[0]
    if not len(ys):return
    a,b=ys[0],ys[-1]+1;xs=np.where(s[a:b,:,3].any(0))[0];l,r=xs[0],xs[-1]+1
    t=s[a:b,l:r];m=t[:,:,3:]/255.*al;d[a:b,l:r]=(d[a:b,l:r]*(1-m)+t[:,:,:3]*m).astype(np.uint8)
# 腕: 範囲(x0,y0,x1,y1)と回転の中心
S={'w_g.png':([((0,20,62,125),(66,118),1),((322,75,384,168),(322,150),-1)],(765,1052),108,0),
'w_k.png':([((388,90,469,330),(385,285),1)],(872,1040),150,.25),
'w_r.png':([((0,190,100,300),(60,300),1)],(1004,1030),150,.5)}
def load(f):
    s=cv2.imread(f,-1).astype(np.float32);s[:,:,:3]*=s[:,:,3:]/255.
    return cv2.copyMakeBorder(s,60,20,60,60,cv2.BORDER_CONSTANT)
Q_={}
for f,(arms,pos,H,phs) in S.items():
    s=load(f);body=s.copy();L=[]
    for (a,b,c,d),pv,sg in arms:
        a,b,c,d=a+60,b+60,c+60,d+60;L_=np.zeros_like(s);L_[b:d,a:c]=s[b:d,a:c];body[b:d,a:c]=0;L.append((L_,(pv[0]+60,pv[1]+60),sg))
    Q_[f]=(body,L,pos,H/(s.shape[0]-80),phs)
def spr(f,t):
    body,L,*_ ,phs=Q_[f];o=body.copy()
    for l,pv,sg in L:
        an=sg*(4+17*math.sin(2*math.pi*(1.9*t+phs)));r=cv2.warpAffine(l,cv2.getRotationMatrix2D(pv,an,1),(l.shape[1],l.shape[0]))
        o=r*(1-o[:,:,3:]/255.)+o
    return o

from importlib import util
def cutk(box,out):
    src=open('/home/claude/walk/a.py').read().split("K='kanjii")[0];ns={};exec(src,ns);ns['cut']('kanjii_expressions.png',box,out)
cutk((500,55,990,540),'w_oh.png')
def paste(fr,s,X,Y,k,rot=0):
    """足元の中心(X,Y)に、倍率kで貼る"""
    sw,hh=max(1,int(s.shape[1]*k)),max(1,int(s.shape[0]*k));s=cv2.resize(s,(sw,hh),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    x,y=int(X-sw/2),int(Y-hh);a,b,c,d=max(0,-x),max(0,-y),min(sw,W-x),min(hh,Hh-y)
    if c<=a or d<=b:return
    s=s[b:d,a:c];R=fr[y+b:y+d,x+a:x+c];R[:]=np.clip(R*(1-s[:,:,3:]/255.)+s[:,:,:3],0,255).astype(np.uint8)
def shade(fr,X,Y,w):
    x0,x1,y0,y1=max(0,int(X-w)),min(W,int(X+w)),max(0,int(Y-w*.3)),min(Hh,int(Y+w*.3))
    if x1<=x0 or y1<=y0:return
    R=fr[y0:y1,x0:x1];m=np.zeros(R.shape[:2],np.uint8);cv2.ellipse(m,(int(X-x0),int(Y-y0)),(int(w*.7),int(w*.12)),0,0,360,110,-1);m=cv2.GaussianBlur(m,(0,0),max(1,w*.05))[:,:,None]/255.;R[:]=(R*(1-m)).astype(np.uint8)
W,Hh,FPS,DUR=1080,1920,30,21.0
ph[:]=ph
TX=1.15;T1,T2,TL,T3,T4=5.90625,9.84375,11.15625,14.4375,17.0625
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{Hh} -r {FPS} -i - -i mix.wav -t {DUR} -af volume=1.0 -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart TokyoWalk_01_full_v10.mp4'.split(),stdin=subprocess.PIPE)
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
pop=lambda u:0 if u<=0 else (1 if u>=1 else 1-math.exp(-6*u)*math.cos(9*u))
import random;random.seed(4)
crowd=[(215+165*j+(82 if r else 0),1610+130*r) for r in range(2) for j in range(5-r)]
order=list(range(len(crowd)));random.shuffle(order)
KS=load('w_ok.png') if 0 else load('k_ho.png');OH=load('w_oh.png')
road_c=(1143,1558);chk=[0,165,250,315,390,445,500,580]
def frame(t):
    if t<T1:
        e=ez((t-1.9)/1.5);g=.24*(.62/.24)**e
        w=math.exp(math.log(980)*(1-e)+math.log(520)*e);z=W/w
        cx=850*(1-e)+872*e;cy=1000*(1-e)+905*e
        M=np.float32([[z,0,W/2-z*cx],[0,z,Hh/2-z*cy]])
        fr=cv2.warpAffine(ph,M,(W,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        for f in S:
            *_,pos,k,phs=Q_[f];hop=abs(math.sin(2*math.pi*(.95*t+phs)))*9*g
            X,Y=z*(872+(pos[0]-872)*g)+M[0,2],z*(1015+(pos[1]-1015)*g)+M[1,2]
            shade(fr,X,Y-6*z*g,60*z*g);paste(fr,spr(f,t),X,Y-hop*z+20*k*z*g,k*z*g)
        if t<2.2: over(fr,ov['A'],min(1,(2.2-t)*5))
        if t>3.0: over(fr,ov['C'],min(1,(t-3.0)*6))
        if t>3.3: over(fr,ov['B'],min(1,(t-3.3)*6))
    else:
        if t<T2: u=(t-T1)/(T2-T1);fr=view(SL,875,1328-14*u,774-34*u)
        elif t<T3:
            e=ez((t-T2)/.6);b_=ez((t-TL)/.5);wz=(860-330*e)*(1-b_)+800*b_
            fr=view(R1,(1000-115*e)*(1-b_)+1000*b_,(1140-155*e)*(1-b_)+1250*b_,wz)
        elif t<T3+TX: u=(t-T3)/TX;fr=view(R2,935,752,840-30*u)
        else: u=(t-T3-TX)/(DUR-T3-TX);fr=view(R1,1000,1250,800-30*u)
        if T2<=t<TL: pass
        elif t<T3:
            PX,PY=(600,1265) if t<T2 else (385,1440)
            for f,X,Y,k in [('w_g.png',PX-118,PY-4,.31),('w_r.png',PX+122,PY,.31),('w_k.png',PX,PY+6,.36)]:
                hop=abs(math.sin(2*math.pi*(.95*t+S[f][3])))*9;shade(fr,X,Y-4,62);paste(fr,spr(f,t),X,Y-hop+20*k,k)
        else:
            for n in order if 0 else range(len(crowd)):
                X,Y=crowd[n];d=T3+TX+.05+order[n]*.1;p=pop((t-d)/.45)
                if p>0:
                    h=abs(math.sin(2*math.pi*(1.1*t+n*.37)))*8
                    if t<T4 or not(400<X<680): shade(fr,X,Y,52);paste(fr,KS,X,Y-h,.26*p)
            if t>=T4:
                p=pop((t-T4)/.5);sx=6*math.sin(40*t) if t<T4+.8 else 0;shade(fr,545,1690,105);paste(fr,OH,545+sx,1695,.5*max(.01,p))
        if t<T2: over(fr,ov['D'],min(1,(t-T1)*6))
        elif t<TL: over(fr,ov['K'],min(1,(t-T2-.2)*6) if t>T2+.2 else 0)
        elif t<T3: over(fr,ov['Q%d'%(3-min(2,int((t-TL)/1.1)))],min(1,(t-TL)*8+.3))
        elif t<T4: over(fr,ov['E'])
        else: over(fr,ov['F'],min(1,(t-T4)*6))
    over(fr,ov['L']);return fr
LP=.7
for i in range(int(DUR*FPS)):
    t=i/FPS;fr=frame(t)
    if t>DUR-LP:
        m=ez((t-(DUR-LP))/(LP-.1));fr=cv2.addWeighted(frame(t-DUR),m,fr,1-m,0)
    if i in chk:cv2.imwrite(f'g{i}.jpg',cv2.resize(fr,(500,889)))
    ff.stdin.write(fr.tobytes())
ff.stdin.close();ff.wait()
im=[cv2.imread(f'g{i}.jpg') for i in chk];cv2.imwrite('wchk.jpg',np.vstack([np.hstack(im[:4]),np.hstack(im[4:])]))
