import cv2,numpy as np,subprocess,re,math,sys
from PIL import Image,ImageOps
from playwright.sync_api import sync_playwright
T='/home/claude/sns-images/kanjii-ramen/tokyo-walk/01-shibuya/scripts/'
S0=open(T+'full10.py').read()
css=re.search(r"css='''(.*?)'''",open(T+'b.py').read(),re.S).group(1)+'body{background:transparent}ruby{ruby-align:center}.card rt{font-size:36px;letter-spacing:4px}'
css+=re.search(r"css\+='''(.*?)'''",S0,re.S).group(1)+'.big rt{font-size:46px;letter-spacing:4px}'
jp=lambda h,sz=120:f'<div class="jp big" style="font-size:{sz}px;line-height:1.25">{h}</div>'
card=lambda top,h:f'<div class=c style="top:{top}px"><div class=card style="padding:14px 44px 20px;max-width:990px">{h}</div></div>'
ro=lambda t:f'<div style="font-size:42px">{t}</div>'
kj=lambda t:f'<div style="font-size:42px;margin-top:10px;border-top:4px dashed #ccc;padding-top:10px">{t}</div>'
SENT='<ruby>ふじさん<rt>富士山</rt></ruby>が <span class=red><ruby>みえる<rt>見える</rt></ruby></span>'
ch=lambda ok:''.join(f'<span class=ch style="{"background:rgba(229,57,53,.9)" if ok==k else ""}"><b>{k}</b>{t}</span>' for k,t in [('A','is tall'),('B','can see'),('C','is far')])
Q=lambda n:card(335,jp(SENT,92)+ro('Fujisan ga <b class=red>mieru</b>'))+f'<div class="c ol" style="top:612px;font-size:64px">mieru means...? <span style="color:#FFD43B">{n}</span></div><div class=c style="top:722px">{ch("")}</div>'
P={'A':'<div class="c ol" style="top:325px;font-size:205px;line-height:1.1;font-weight:900;letter-spacing:-2px;-webkit-text-stroke:30px #E53935">SHIBUYA</div><div class=c style="top:562px"><span class=tag style="font-size:70px;line-height:1.15;-webkit-text-stroke:14px rgba(24,34,58,.95)">Mt. Fuji from here...<br>for FREE?! 🗻</span></div>',
'B':card(340,jp('<ruby>ふじさん<rt>富士山</rt></ruby>')+ro('Fujisan')+kj('<span class="jp red">山</span> (san / yama) = mountain'))+'<div class=c style="top:1165px"><div class=n>Mt. Fuji, seen from Shibuya!<br><small>Only on a clear day. Winter is best!</small></div></div>',
'D':card(335,jp('<ruby>むりょう<rt>無料</rt></ruby>')+'<div style="font-size:54px">muryō = <b class=red>free!</b></div>'+kj('<span class="jp red">無</span> = no　<span class="jp red">料</span> = fee')),
'L':re.search(r"'L':'(.*?)','K'",S0,re.S).group(1).replace("\\'","'").replace('top:1412px','top:1318px'),
'Q3':Q(3),'Q2':Q(2),'Q1':Q(1),
'E':card(335,jp('<ruby class=red>みえる<rt>見える</rt></ruby>',130)+'<div style="font-size:60px">= can see!</div>'+kj(f'<span class=jp>ふじさんが みえる</span><br>You can see Mt. Fuji.')),
'F':card(335,'<div style="font-size:58px;line-height:1.3">The view is <span class="jp red">むりょう</span>...<br>but ramen is NOT! 🍜💸</div><div class=red style="font-size:42px;margin-top:14px">Want to know where this is?<br>Just ask us in the comments! 💬</div>')}
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
    for k,h in P.items():
        g.set_content(f'<meta charset=utf8><style>{css}</style>{h}');g.wait_for_timeout(300);g.screenshot(path=f'ov{k}.png',omit_background=True)
ov={k:cv2.imread(f'ov{k}.png',-1) for k in P}
ph=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/28c3457b-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR)
R=ph[1138:1180,755:800];R[:]=cv2.GaussianBlur(R,(0,0),9)   # ビルのロゴ
W,Hh,FPS,DUR=1080,1920,30,21.0
def grab(a,b): i=S0.index(a);return S0[i:S0.index(b,i)]
exec(grab("def over","# 腕"));exec(grab("def load","Q_={}"));exec(grab("def paste","W,Hh"))
""" """
S={'w_g.png':([((0,20,62,125),(66,118),1),((322,75,384,168),(322,150),-1)],0,108,0),'w_k.png':([((388,90,469,330),(385,285),1)],0,150,.25),'w_r.png':([((0,190,100,300),(60,300),1)],0,150,.5)}
exec(grab("Q_={}","from importlib"));OH=load('w_oh.png')
b=21/32;T1,T2,T3,T4=9*b,15*b,22*b,26*b
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
pop=lambda u:0 if u<=0 else (1 if u>=1 else 1-math.exp(-6*u)*math.cos(9*u))
def cam(cx,cy,w): z=1080/w;return z,540-z*cx,960-z*cy
def trio(fr,t,c,x,y,k,p=1.,jump=9,who='grk'):
    z,ox,oy=c;X0,Y0=z*x+ox,z*y+oy
    for f,dx,q in [('w_g.png',-118,.31),('w_r.png',122,.31),('w_k.png',0,.36)]:
        if f[2] not in who or p<=0: continue
        s=k/.36;X=X0+dx*s;h=abs(math.sin(2*math.pi*(.95*t+S[f][3])))*jump*s
        shade(fr,X,Y0-2,58*s*p);paste(fr,spr(f,t),X,Y0-h+20*q*s,q*s*p)
WIDE=(660,1008,1132);NEAR=(640,850,760);QUIZ=(640,716,760)
def frame(t):
    if t<T1:
        e=ez((t-1.9)/1.3);v=[a*(1-e)+c*e for a,c in zip(WIDE,NEAR)]
        if e==0: v[2]-=10*max(0,t)
        elif e==1: v[2]-=6*(t-3.2)
    elif t<T2: v=[660,1008,1132-6*(t-T1)]
    elif t<T4: v=[640,716,760-4*(t-T2)]
    else: v=[660,1008,1132-6*(t-T4)]
    c=cam(*v);z,ox,oy=c
    fr=cv2.warpAffine(ph,np.float32([[z,0,ox],[0,z,oy]]),(W,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if t<T1:
        trio(fr,t,c,577,1517,.27*z,1-ez((t-2.3)/.6))
        trio(fr,t,c,425,858,.30,pop((t-2.9)/.45))
        if t<2.2: over(fr,ov['A'],min(1,(2.2-t)*5))
        if t>3.1: over(fr,ov['B'],min(1,(t-3.1)*6))
    elif t<T2: trio(fr,t,c,577,1517,.40,jump=16);over(fr,ov['D'],min(1,(t-T1)*6+.2))
    elif t<T3: trio(fr,t,c,425,858,.30);over(fr,ov['Q%d'%(3-min(2,int((t-T2)/1.53)))],min(1,(t-T2)*8+.3))
    elif t<T4: trio(fr,t,c,425,858,.30,jump=34);over(fr,ov['E'])
    else:
        trio(fr,t,c,577,1517,.40,who='gr',jump=5)
        p=pop((t-T4)/.5);sx=6*math.sin(40*t) if t<T4+.8 else 0;X,Y=z*577+ox,z*1517+oy
        shade(fr,X,Y,90);paste(fr,OH,X+sx,Y+12,.55*max(.01,p));over(fr,ov['F'],min(1,(t-T4)*6))
    over(fr,ov['L']);return fr
if len(sys.argv)<2:
    ts=[0,2.6,4.8,7.5,11,15.5,18.5,20.5];im=[cv2.resize(frame(t),(480,853),interpolation=cv2.INTER_AREA) for t in ts]
    cv2.imwrite('chk.jpg',np.vstack([np.hstack(im[:4]),np.hstack(im[4:])]))
else:
    a='mix.wav' if len(sys.argv)>2 else 'bgm_walk_21s.wav'
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{Hh} -r {FPS} -i - -i {a} -t {DUR} -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {sys.argv[1]}'.split(),stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        t=i/FPS;fr=frame(t)
        if t>DUR-.7: m=ez((t-(DUR-.7))/.6);fr=cv2.addWeighted(frame(t-DUR),m,fr,1-m,0)
        if i==0: cv2.imwrite('cover.jpg',fr,[1,93])
        ff.stdin.write(fr.tobytes())
    ff.stdin.close();ff.wait()
