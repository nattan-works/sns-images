# 1/2 おみくじの動画。python3 douga.py 出力.mp4 [ig]（ig=インスタ用、曲なし） [-s 0,1.5,…]（見本の画面だけ）
import sys,os,subprocess,wave,math,json
import numpy as np,cv2
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';IG='ig' in sys.argv;T='/tmp/om/';os.makedirs(T,exist_ok=True);V=H+'voice/';SR=44100
BGM=H+'../../scripts/bgm/'+next(x['曲'] for x in json.load(open(H+'../../scripts/bgm/used_kanjii.json')) if x['日']=='2027-01-02')
def seg(f,parts,tempo=1.0,db=-18):                 # 声（秒は元の音の切りぬき場所、うしろの間）
    n=len(parts);fl=';'.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03,apad=pad_dur={g}[s{i}]' for i,(x,y,g) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
S=[];A=[];M={};t=0.0
def say(x,gap=.1):
    global t
    A.append((t,x));t+=len(x)/SR+gap
def scene(n,f):
    global t
    a=t;t+=.04;f();S.append((n,a,t))
def wait(d):
    global t
    t+=d
def s1():
    say(seg('renge.wav',[(.39,1.92,0)],1.16),.12);M['pho']=t-.14;say(seg('renge.wav',[(3.08,3.64,.03)],1.16),.02);M['bad']=t;say(seg('renge.wav',[(4.12,5.72,0)],1.14),.12)
def s2a():                                         # えっ、凶!?
    M['huh']=t;say(seg('kanjii.wav',[(0,.52,0)],1.1),.1);M['kyo']=t;say(seg('jp2.mp3',[(0,.46,0)]),.12);M['bl']=t;say(seg('kanjii.wav',[(.95,1.88,0)],1.12),.14)
def s2b():                                         # おみくじ = paper fortune → Me too! → 例文
    M['omi']=t;say(seg('jp.mp3',[(0,.66,0)]),.14);M['imi']=t;say(seg('guru.wav',[(.42,1.92,0)],1.2),.12);M['me']=t;wait(.9);M['ka']=t;say(seg('jp.mp3',[(1.5,2.76,0)]),.5)
def s3():
    M['tie']=t;say(seg('guru.wav',[(2.88,3.91,0)],1.28),.03);M['take']=t;say(seg('guru.wav',[(4.53,6.12,0)],1.38),.05);M['both']=t;say(seg('guru.wav',[(7.1,7.62,0),(7.84,8.58,0)],1.2),.22)
def s4():
    M['hmm']=t;say(seg('kanjii.wav',[(2.46,2.88,.1),(3.0,4.13,0)],1.12),.5)
def s5():
    M['next']=t;say(seg('renge.wav',[(6.98,7.7,0)]),.18);M['again']=t;say(seg('kanjii.wav',[(4.67,5.55,.1),(5.83,6.58,0)],1.05),.18);M['dai']=t;wait(1.15);M['yomu']=t;say(seg('jp2.mp3',[(1.5,2.24,0)]),.75);M['chi']=t;say(seg('jp.mp3',[(4.0,4.36,.12),(4.88,5.42,0)]),.06);M['sha']=t;wait(1.3)
for n,f in(('1',s1),('2a',s2a),('2b',s2b),('3',s3),('4',s4),('5',s5)):scene(n,f)
END=t
# --- 音 ---
mix=np.zeros(int(END*SR)+SR*2,np.float32);last=0
for a,x in A:
    assert a>=last-.01,(a,last);i=int(a*SR);mix[i:i+len(x)]+=x;last=a+len(x)/SR
def add(a,x): i=int(max(0,a)*SR);mix[i:i+len(x)]+=x.astype(np.float32)
Tq=lambda d:np.arange(int(d*SR))/SR
def pon(f=1050,d=.09,v=.11): q=Tq(d);return v*np.sin(2*np.pi*f*q)*np.exp(-q/(d*.35))
def suzu(v=.07): q=Tq(.9);return v*sum(np.sin(2*np.pi*f*q+p)*np.exp(-q/.22) for f,p in((2210,0),(2790,1),(3560,2)))/1.6
def gaan(v=.17): q=Tq(.7);return v*sum(a*np.sin(2*np.pi*f*q) for f,a in((196,1),(233,.7),(277,.6),(98,.8)))*np.exp(-q/.22)/2
rng=np.random.default_rng(4)
def shutter(v=.5):
    o=np.zeros(int(.2*SR))
    for a,g in((0,1),(.075,.7)):
        q=Tq(.05);n=rng.normal(0,1,len(q))*np.exp(-q/.007);i=int(a*SR);o[i:i+len(n)]+=g*n
    return v*o*.35
add(M['bad']-.03,gaan(.12));add(M['huh']-.02,pon(420,.3,.16));add(M['omi']-.04,suzu());add(M['me'],pon(880,.12,.18));add(M['me']+.11,pon(1320,.25,.18))
add(M['tie']-.04,pon());add(M['take']-.04,pon(1180));add(M['both']-.04,pon(1050,.12,.14));add(M['both']+.06,pon(1570,.25,.14))
[add(M['hmm']+.45+.07*k,pon(900+90*k,.08,.07)) for k in range(8)];add(M['next']-.04,suzu(.06));add(M['again']-.03,gaan(.17));add(M['sha'],shutter());add(M['pho'],shutter(.42));add(M['dai'],pon(1050,.12,.14));add(M['yomu'],suzu(.1));[add(M['yomu']+.06*k,pon(f_,.3,.12)) for k,f_ in enumerate((1047,1319,1568,2093))]
if not IG:
    b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
    b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
mix=np.clip(mix[:int(END*SR)],-.97,.97)
with wave.open(T+'mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
# --- 絵：文字を1つ入れるごとの差から、文字だけの板を作る ---
def states(scr,cuts,args=()):
    src=open(H+scr).read();R=[]
    for c in cuts:
        i=src.index(c) if c else len(src);g={'__file__':H+scr,'__name__':'x'};sv=sys.argv;sys.argv=[scr,T+'x.png',*map(str,args)]
        exec(compile(src[:i],scr,'exec'),g);sys.argv=sv;R.append(np.array(g['o'].convert('RGB')))
    return R
def ov(fin,base):
    d=np.abs(fin.astype(int)-base).max(2);m=(d>5).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));m=cv2.GaussianBlur(m,(3,3),0);ys,xs=np.nonzero(m);return fin,m,((xs.min()+xs.max())/2,(ys.min()+ys.max())/2)
def layers(st): return [ov(b,a) for a,b in zip(st,st[1:])]
P='put(o,word('
s=states('top.py',["    "+P+"'POV","    "+P+"'FOR","    "+P+"'BAD","o.convert("]);B1n=states('top.py',["if 'nomoji'"])[0];L1=layers([B1n]+s)      # 札、POV、FOR、BAD
s=states('page2.py',['# ふきだし','# 言葉',P+"'OMIKUJI",'# 例文']);B2=s[0];L2=layers(s)                                              # ふきだし、おみくじ、意味
base2=s[-1];KA=[ov(states('page2.py',['o.convert('],(k,))[0],base2) for k in range(12)];KT=[.05,.11,.28,.39,.54,.64,.76,.87,.99,1.11,1.24]   # 1文字ずつの時刻
s=states('page3.py',[P+"'BAD",P+"'BOTH",'def fuda',"fuda('TIE",'o.convert(']);B3=s[0];L3=layers([s[0],s[1],s[2],s[3],s[4]])            # BAD?、BOTH、持ち帰る、結ぶ
s=states('page4.py',[P+"'BAD",P+"'JUST",'def fuda(',"fuda('+ A",'o.convert(']);B4=s[0];L4=layers(s)
s=states('ochi.py',["fuda('GREAT",P+"'NEXT",P+"'BAD",'d=ImageDraw.Draw(o);d.rounded','o.convert(']);B5=s[0];L5=layers(s)            # 大吉の札、NEXT、BAD、チーズ
g={'__file__':H,'__name__':'x'};exec(open('/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py').read(),g);W_,K_,YT,YB,RD=g['W'],g['K'],g['YT'],g['YB'],(214,18,32);word,put,F2=g['word'],g['put'],g['F2']
from PIL import ImageDraw,ImageFont
CJ='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';PO='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';JF=lambda n,p=CJ:ImageFont.truetype(p,n)
def mk(base,f):
    o_=Image.fromarray(base).convert('RGBA');f(o_,ImageDraw.Draw(o_));return ov(np.array(o_.convert('RGB')),base)
def ji(d,xy,t,n,c,p=CJ,sw=14):d.text(xy,t,font=JF(n,p),fill=c,stroke_width=sw,stroke_fill='white',anchor='mm')
LH=mk(B2,lambda o,d:put(o,word('HUH?!',F2,300,W_,W_,0,RD,26,K_,18,760),540,440,-3))
LK=mk(B2,lambda o,d:(ji(d,(250,410),'凶',270,(206,16,30),sw=22),ji(d,(250,590),'kyō',84,(28,24,38),PO,12)))
LB=mk(B2,lambda o,d:put(o,word('= BAD LUCK?!',F2,200,W_,W_,0,RD,22,K_,15,590),715,430,-3))
def _rei(k):                                        # 例文だけを大きく1枚で（ふりがな・カラオケ・ローマ字・英語）
    def f(o,d):
        O_=(236,110,0);I_=(28,24,38);T_='おみくじを引きました。';n=80;F_=JF(n);w=d.textlength(T_,font=F_);x=540-w/2
        d.rounded_rectangle((70,290,1010,640),36,fill=(255,255,255,255),outline=K_,width=7)
        for i,c in enumerate(T_):
            q=O_ if i<k else I_;d.text((x,414),c,font=F_,fill=q,anchor='lm')
            if c=='引':d.text((x+n/2,342),'ひ',font=JF(42),fill=q,anchor='mm')
            x+=d.textlength(c,font=F_)
        d.text((540,506),'omikuji o hikimashita',font=JF(58,PO),fill=(110,100,110),anchor='mm');d.text((540,584),'I drew a fortune slip.',font=JF(62,PO),fill=(34,58,110),anchor='mm')
    return f
KA=[mk(B2,_rei(k)) for k in range(12)]
def _chi(o,d):
    d.rounded_rectangle((110,330,970,640),36,fill=(255,255,255,255),outline=K_,width=7);d.text((556,446),'ハイ、チーズ！',font=JF(112),fill=(206,16,30),anchor='mm');d.text((540,570),'Hai, chiizu! = Say cheese!',font=JF(56,PO),fill=(34,58,110),anchor='mm')
LC=mk(B5,_chi)
LQ=mk(B5,lambda o,d:put(o,word('CAN YOU READ IT?',F2,190,W_,W_,0,(24,108,200),24,K_,16,860),540,440,-3))
def _dk(o,d):ji(d,(330,352),'大吉',170,(200,126,0),sw=18);ji(d,(720,362),'daikichi',96,(28,24,38),PO,14)
LG1=mk(B5,_dk);LG2=mk(B5,lambda o,d:put(o,word('GREAT LUCK!',F2,250,YT,YB,0,K_,26,K_,18,860),540,560,-2))
ease=lambda x:1-(1-min(1,max(0,x)))**3
def pop(u,d=.2): return 0 if u<=0 else ease(u/d)+(.07*math.exp(-(u-d)/.09)*math.cos((u-d)*22) if u>d else 0)
def cam(im,z=1,cx=540,cy=1250,dx=0,dy=0): return im if abs(z-1)<.0005 and not dx and not dy else cv2.warpAffine(im,np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def lay(fr,L,z=1,dx=0,dy=0,at=None):
    if z<=.02: return fr
    c,m,(cx,cy)=L
    if at: cx,cy=at
    if abs(z-1)>.002 or dx or dy:
        A_=np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z+dy]]);m=cv2.warpAffine(m,A_,(1080,1920));c=cv2.warpAffine(c,A_,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    a=m[...,None].astype(np.float32)/255;return (fr*(1-a)+c*a).astype(np.uint8)
def biyon(im,cx,cy,r,a):                           # 服の顔がびよーんとふくらむ
    if abs(a)<.004: return im
    x0,y0,x1,y1=cx-r,cy-r,cx+r,cy+r;yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.sqrt((xx-cx)**2+(yy-cy)**2)/r;k=1-a*np.clip(1-d*d,0,1)**2
    o=im.copy();o[y0:y1,x0:x1]=cv2.remap(im,(cx+(xx-cx)*k).astype(np.float32),(cy+(yy-cy)*k).astype(np.float32),cv2.INTER_LINEAR);return o
byo=lambda u:.34*math.exp(-u/.22)*math.cos(u*17) if u>0 else 0
def frame(t):
    n,a,b=next((x for x in S if x[1]<=t<x[2]),S[-1]);u=t-a
    if n=='1':
        y=t-M['bad'];k=ease(y/.16) if y>0 else 0;z=1+.010*u+.10*k;fr=cam(biyon(B1n,524,1500,190,byo(y)*.6),z,690,1120)
        fr=lay(fr,L1[0],z*(1+.25*math.exp(-y/.12) if y>0 else z/z),at=None,dx=(L1[0][2][0]-690)*(z-1),dy=(L1[0][2][1]-1120)*(z-1))
        fr=lay(lay(fr,L1[1]),L1[2]);f_=t-M['pho'];fr=cv2.addWeighted(fr,f_/.16,np.full_like(fr,255),1-f_/.16,0) if 0<=f_<.16 else fr
        return lay(fr,L1[3],1+(.22*math.exp(-y/.1) if y>0 else 0)+.012*math.sin(t*9),9*math.exp(-y/.2)*math.sin(y*70) if y>0 else 0)
    if n=='2a':                                    # かんじいに寄る
        z=1.42-.06*ease(u/.25)+.02*u;return lay(cam(biyon(B2,515,1450,190,byo(u)),z,470,1290,5*math.exp(-u/.15)*math.sin(u*75)),LH,pop(u+.06)) if t<M['kyo'] else lay(lay(cam(biyon(B2,515,1450,190,byo(t-M['bl'])),1.36+.02*u,470,1290),LK,pop(t-M['kyo']+.05)),LB,pop(t-M['bl']+.04))
    if n=='2b':
        k=1-ease(u/.3);g=t-M['me'];z=1+.36*k+.012*max(0,g);fr=cam(biyon(B2,515,1450,190,byo(g)*.5),z,620 if g>0 else 470,1290)
        q=t-M['ka']
        if q<-.1: fr=lay(fr,L2[1],.6+.4*pop(u+.05));fr=lay(fr,L2[2],pop(t-M['imi']+.05))
        fr=lay(fr,L2[0],pop(g+.02),at=(818,960))
        return lay(fr,KA[sum(q>=x for x in KT)],.7+.3*pop(q+.1)) if q>=-.1 else fr
    if n=='3':
        g=t-M['both'];fr=cam(B3,1.02+.012*u-(.02+.012*(M['both']-a))*ease(g/.3)*(g>0),620,1300);fr=lay(fr,L3[0],.6+.4*pop(u+.05));fr=lay(fr,L3[3],pop(t-M['tie']+.03),at=(884,1066));fr=lay(fr,L3[2],pop(t-M['take']+.03),at=(238,920));return lay(fr,L3[1],pop(g+.05)+(.02*math.sin(g*9) if g>.3 else 0))
    if n=='4':
        g=t-M['hmm']-.42;z=1.22-.22*ease(g/.35) if g>0 else 1.22;fr=cam(biyon(B4,562,1445,190,byo(g)*.7),z,500,1100);fr=lay(fr,L4[0],.6+.4*pop(u+.05));fr=lay(fr,L4[1],pop(g+.05));fr=lay(fr,L4[2],pop(g-.35),at=(286,972));return lay(fr,L4[3],pop(g-.6),at=(806,930))
    g=t-M['again'];q=t-M['chi'];k=t-M['sha'];z=1.62-.62*ease((q+.05)/.45) if q>-.05 else 1.62+.05*ease(g/.2)*(g>0)
    e=t-M['dai']
    if e>=0 and q<-.02:                            # おばあさんの大吉に寄る
        x=ease(e/.28);fr=cam(B5,1.62+.38*x+.02*e,540+500*x,1130+90*x);y=t-M['yomu'];return lay(fr,LQ,pop(e-.1)) if y<-.02 else lay(lay(fr,LG1,pop(y+.05)),LG2,pop(y-.3)+(.02*math.sin(y*12) if y>.6 else 0))
    z=2.02-1.02*ease((q+.02)/.4) if q>=-.02 else z
    fr=cam(biyon(B5,486,1455,190,byo(g)),z,1040 if q>=-.02 else 540,1220 if q>=-.02 else 1130,0,0);
    if q<-.02: fr=lay(fr,L5[1],.6+.4*pop(u+.05));fr=lay(fr,L5[2],pop(g+.05),7*math.exp(-g/.2)*math.sin(g*70) if g>0 else 0)
    fr=lay(fr,LC,pop(q+.03));fr=lay(fr,L5[0],pop(q-.35))
    if 0<=k<.22: fr=cv2.addWeighted(fr,k/.22,np.full_like(fr,255),1-k/.22,0)      # カシャッ
    x=(t-(END-.25))/.22;return cv2.addWeighted(fr,1-min(1,x),frame(0),min(1,x),0) if x>0 else fr
if __name__=='__main__':
    for n,a,b in S: print(n,round(a,2),round(b,2))
    print({k:round(v,2) for k,v in M.items()},'長さ',round(END,2),BGM[-18:])
    if '-s' in sys.argv:
        for k in map(float,sys.argv[sys.argv.index('-s')+1].split(',')): Image.fromarray(frame(k)).save(T+f's_{k:05.2f}.png')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',T+'mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
