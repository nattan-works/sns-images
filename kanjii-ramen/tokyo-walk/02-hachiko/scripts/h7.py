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
P={'A':'<div class="c ol" style="top:1075px;font-size:205px;line-height:1.1;font-weight:900;letter-spacing:-2px;-webkit-text-stroke:30px #E53935">SHIBUYA</div><div class=c style="top:1318px"><span class=tag style="font-size:58px">Can you find Kanjii? 👀</span></div>',
'B':card(345,jp('<ruby>ハチこう<rt>ハチ公</rt></ruby>',112)+ro('Hachiko')+kj('He waited here for <span class=red>almost 10 years</span>.')),
'E':card(955,jp('<ruby>まつ<rt>待つ</rt></ruby>',128).replace('big','big red')+'<div style="font-size:62px">= to wait</div>'+kj('ハチこうの まえで <span class=red>まつ</span><br><span style="font-size:36px">I wait in front of Hachiko.</span>')),
'G':card(345,jp('<ruby>しんごう<rt>信号</rt></ruby>を <span class=red>まつ</span>',98)+ro('shingo o <b class=red>matsu</b>')+kj('I wait for the traffic light.')),
'S':'<div class="c ol" style="top:1262px;font-size:52px;line-height:1.5;-webkit-text-stroke:12px #26324a"><span class=jp>スクランブル<ruby>こうさてん<rt style="font-size:28px;letter-spacing:3px">交差点</rt></ruby></span></div><div class="c ol" style="top:1372px;font-size:80px;line-height:1.1;font-weight:900;letter-spacing:-1px;-webkit-text-stroke:20px #E53935">SCRAMBLE CROSSING</div>',
'F':card(335,'<div style="font-size:50px;line-height:1.35">3 hours later...<br>Kanjii&#39;s noodles got soggy. 😢</div><div class=red style="font-size:42px;margin-top:12px">Who would YOU wait for? 💬</div>'),
'L':'<div style="position:absolute;right:165px;top:1500px;font-family:VT323,\'Share Tech Mono\',\'Space Mono\',\'DejaVu Sans Mono\',monospace;font-size:47px;font-weight:700;line-height:1;color:#FFA63D;text-shadow:0 0 10px rgba(255,90,0,.9),0 0 3px #a33c00,0 2px 4px rgba(0,0,0,.6)">DEC 2026</div><div class=c style="top:256px"><span style="display:inline-block;background:rgba(229,57,53,.62);color:#fff;border-radius:40px;padding:6px 32px;font-size:38px">🇯🇵 Japan Trip ~Shibuya~</span></div>','K':'<div class=c style="top:380px"><div class="n" style="font-size:56px">Look! <span class="jp red">らーめん</span> 🍜<br><small>It says "ramen"!</small></div></div><div class=c style="top:700px"><div class=ar style="font-size:90px;line-height:80px">▼</div></div>'}
for n_ in (3,2,1): P['Q%d'%n_]=f'<div class=c style="top:318px">'+jp('<ruby>まつ<rt>待つ</rt></ruby>',118).replace('class="jp big"','class="jp big wh"')+f'</div><div class="c ol" style="top:1022px;font-size:64px;-webkit-text-stroke:14px #26324a">matsu means...? <span style="color:#FFD43B">{n_}</span></div><div class=c style="top:1118px"><span class=ch><b>A</b>To run</span><span class=ch><b>B</b>To wait</span><span class=ch><b>C</b>To eat</span></div>'
css+='''.card{background:rgba(16,24,44,.20)!important;color:#fff;-webkit-text-stroke:9px rgba(24,34,58,.92);paint-order:stroke fill}
.card div{color:#fff!important}.card .red,.card .red *,.n .red{color:#FFD43B!important}.card div[style*=dashed]{border-top:3px solid rgba(255,255,255,.55)!important}
.big{-webkit-text-stroke:15px rgba(24,34,58,.92)}.big rt{-webkit-text-stroke:9px rgba(24,34,58,.92)}
.n,.tag,.pin{background:none!important;border:0!important;color:#fff;-webkit-text-stroke:10px rgba(24,34,58,.92);paint-order:stroke fill}.tag{color:#FFD43B}
.ch{background:rgba(16,24,44,.42);border:3px solid rgba(255,255,255,.85);color:#fff}.ch b{background:rgba(255,255,255,.92);color:#26324a}.wh{color:#FFD43B;paint-order:stroke fill}'''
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
H1=prep('7aba3ffa',[(800,160,885,300),(1245,920,1290,955),(555,925,600,965),(1475,895,1512,955),(490,900,540,940),(412,608,455,652)],9,.9,1)
H2=prep('d1056930',[(192,903,238,962),(338,928,378,962),(30,928,72,968),(103,922,142,952),(1178,898,1228,942),(1243,943,1278,983),(1052,608,1095,658),(1375,690,1470,790)],9,.9,1)
H3=prep('85494820',[(1398,722,1495,805),(18,808,62,852),(0,718,42,765),(68,783,118,832),(1178,235,1398,435),(862,120,892,360)],10,.9,1)
H4=prep('812a0098',[(1110,880,1155,925),(1210,845,1265,905),(410,650,650,720)],10,.9,1)
CR=prep('94ae562c',[(1212,140,1312,580),(0,375,125,550),(1252,1008,1290,1052),(1412,1003,1452,1048),(478,985,562,1052),(1183,1003,1218,1038),(78,965,128,1012),(400,985,430,1015),(740,990,770,1015),(1375,935,1402,980)],9,.9,1)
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
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{Hh} -r {FPS} -i - -i mix7.wav -t {DUR} -af volume=1.0 -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart TokyoWalk_02_hachiko_v7.mp4'.split(),stdin=subprocess.PIPE)
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
pop=lambda u:0 if u<=0 else (1 if u>=1 else 1-math.exp(-6*u)*math.cos(9*u))
import random;random.seed(4)
crowd=[(215+165*j+(82 if r else 0),1610+130*r) for r in range(2) for j in range(5-r)]
order=list(range(len(crowd)));random.shuffle(order)
KS=load('w_ok.png') if 0 else load('k_ho.png');OH=load('w_oh.png')
road_c=(1143,1558);chk=[0,170,205,300,330,390,450,560]
def put3(fr,t,L):
    for f,X,Y,k,amp in L:
        hop=abs(math.sin(2*math.pi*(.95*t+S[f][3])))*amp;shade(fr,X,Y-4,200*k);paste(fr,spr(f,t),X,Y-hop+20*k,k)
b_=21/32
T1,T2,T3,T4=9.5*b_,15*b_,18.5*b_,25.5*b_
def frame(t):
    if t<T1:
        e=ez((t-1.9)/1.5);w=1134+(840-1134)*e;cx=757+(765-757)*e;cy=1008+(748-1008)*e;z=1080/w
        fr=view(H1,cx,cy,w);p=lambda x,y:(540+z*(x-cx),960+z*(y-cy));g=.17+.17*e
        X,Y=p(889,1008);put3(fr,t,[('w_k.png',X,Y,g*z/1.1,5*e+2)])
        if e>.5:
            X,Y=p(1040,1122);X2,Y2=p(500,1122)
            q=min(1,(e-.5)*2);put3(fr,t,[('w_r.png',X,Y,.36*q,8),('w_g.png',X2,Y2,.36*q,8)]) if q>.02 else 0
        if t<2.2:over(fr,ov['A'],min(1,(2.2-t)*5))
        if t>3.2:over(fr,ov['B'],min(1,(t-3.2)*6))
    elif t<T2:
        u=(t-T1)/(T2-T1);w=1028-10*u;fr=view(H2,770,w*8/9,w)
        put3(fr,t,[('w_g.png',190,1650,.36,8),('w_k.png',310,1665,.40,8),('w_r.png',430,1650,.36,8)])
        over(fr,ov['Q%d'%(3-min(2,int((t-T1)/((T2-T1)/3))))],min(1,(t-T1)*8+.3))
    elif t<T3:
        u=(t-T2)/(T3-T2);w=1000-10*u;fr=view(H3,756,w*8/9,w)
        put3(fr,t,[('w_g.png',85,1780,.36,8),('w_k.png',205,1795,.40,8),('w_r.png',325,1810,.36,8)]);over(fr,ov['E'])
    elif t<T4:
        u=(t-T3)/(T4-T3);fr=view(CR,790,1122,1000-16*u)
        put3(fr,t,[('w_g.png',185,1255,.27,6),('w_k.png',278,1262,.31,6),('w_r.png',371,1255,.27,6)]);over(fr,ov['S']);over(fr,ov['G'],min(1,(t-T3-.25)*8) if t>T3+.25 else 0)
    else:
        u=(t-T4)/(DUR-T4);fr=view(H4,770,748,640-16*u)
        sx=4*math.sin(40*t) if t<T4+.8 else 0;p=pop((t-T4)/.5);shade(fr,848,1385,70);paste(fr,OH,848+sx,1392,.42*max(.01,p));over(fr,ov['F'],min(1,(t-T4)*6))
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
