# 1/1 初もうで：8点をねらう版（番号と二礼などの文字なし、お賽銭が入る、おち＝列のみんなもおじぎ）。python3 douga2.py 出力.mp4 [ig]   （ig=インスタ用：曲なし・Save & try again!）
import sys,os,subprocess,wave,math
import re
import numpy as np,cv2
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';IG='ig' in sys.argv;T='/tmp/hm/';os.makedirs(T,exist_ok=True);V=H+'voice/';SR=44100
BGM=H+'../../scripts/bgm/bgm_kanjii_02.wav'
# --- 声（秒は元の音の切りぬき場所） ---
def seg(f,parts,tempo=1.0,db=-18):
    n=len(parts);fl=';'.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03,apad=pad_dur={g}[s{i}]' for i,(x,y,g) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
S=[];A=[];t=0.0                                  # S=場面（名前,始まり,終わり）  A=（時刻,音）
def say(x,gap=.1):
    global t
    A.append((t,x));t+=len(x)/SR+gap
def scene(n,f):
    global t
    a=t;t+=.04;f();S.append((n,a,t))
M={}
def s1():
    say(seg('p1b.wav',[(.43,1.18,.04),(1.32,2.12,.05),(3.0,4.0,0)],1.25),.02);M['clap1']=(t,t+.27);globals()['t']+=.42;M['you']=t;say(seg('p1b.wav',[(4.67,5.75,0)],1.15),.14)
scene('1',s1)
def s3():                                          # 鳥居の前で「神社で、初もうで」→ Bow at the gate
    M['jin']=t;say(seg('jinja.mp3',[(.03,.65,.05),(1.06,1.72,0)],1.05),.12);M['gate']=t
    say(seg('p3.wav',[(1.57,2.45,0)],1.1),.35)
scene('3',s3)
def s4():
    global t
    say(seg('p4.wav',[(1.44,2.45,.05)],1.15),0);M['lr']=t;say(seg('p4.wav',[(2.74,3.25,.08),(3.49,4.19,0)],1.2),.2)
scene('4',s4)
scene('5a',lambda:say(seg('p5.wav',[(1.4,2.99,0)],1.2),.12))
def s5():                                          # But five yen means... ごえん（五円）、ごえん（ご縁）... a good connection!
    say(seg('p5.wav',[(3.71,4.97,0)],1.15),.1);M['g1']=t;say(seg('goen2.mp3',[(.03,.56,0)]),.16);M['g2']=t;say(seg('goen2.mp3',[(.03,.56,0)]),.1);M['gc']=t;say(seg('p5.wav',[(5.07,6.03,0)],1.08),.5)
scene('5b',s5)
def s5c():
    global t
    M['nage']=t-.04;t+=1.0
scene('5c',s5c)
def s6(n,p):
    def f():
        global t
        say(seg('p6.wav',p,1.15),.04 if n=='6b' else .0);M[n]=t;t+={'6a':1.42,'6b':.72,'6c':.95}[n]
    return f
scene('6a',s6('6a',[(2.48,3.46,0)]));scene('6b',s6('6b',[(5.06,6.0,0)]))
def s7():
    M['jp']=t;say(seg('goen2.mp3',[(1.57,3.2,0)]),.35)
scene('7a',s7)
scene('6c',s6('6c',[(7.62,8.62,0)]))
def s8():
    global t
    M['mada']=t-.04;t+=1.0
scene('7c',s8)
def s9():                                          # 顔を上げる（まわりが見ている）
    global t
    M['oops']=t-.04;t+=.62
scene('7d',s9)
def s10():                                         # 引くと、列のみんなもおじぎ
    global t
    M['minna']=t-.04;t+=.55;say(seg('p7.wav',[(.86,1.58,0)]),2.05)
scene('8',s10)
END=t
# --- 音 ---
mix=np.zeros(int(END*SR)+SR*2,np.float32);last=0
for a,x in A:
    assert a>=last-.01,(a,last);i=int(a*SR);mix[i:i+len(x)]+=x;last=a+len(x)/SR
def add(a,x): i=int(a*SR);mix[i:i+len(x)]+=x.astype(np.float32)
rng=np.random.default_rng(4)
def pan(v=.5):                                     # 拍手「パン」（計算で作った音）
    q=np.arange(int(.22*SR))/SR;n=rng.normal(0,1,len(q));n=np.convolve(n,[.25,.5,.25],'same')-np.convolve(n,np.ones(24)/24,'same')
    return v*n*(np.exp(-q/.012)+.18*np.exp(-q/.05))/2.2
def pon(f=1050,d=.09,v=.10): q=np.arange(int(d*SR))/SR;return v*np.sin(2*np.pi*f*q)*np.exp(-q/.03)
def chin(v=.13):                                   # お賽銭「チャリン」
    q=np.arange(int(.7*SR))/SR;return v*sum(a*np.sin(2*np.pi*f*q)*np.exp(-q/d) for f,a,d in((3130,1,.16),(4720,.6,.1),(6240,.4,.07)))
def suzu(v=.10):                                   # 鈴「シャン」
    q=np.arange(int(.9*SR))/SR;return v*sum(np.sin(2*np.pi*f*q+p)*np.exp(-q/.22) for f,p in((2210,0),(2790,1),(3560,2)))/1.6
for k in M['clap1']: add(k,pan(.34));add(k+.012,pan(.22))
CL=(M['6b'],M['6b']+.36)
for k in CL: add(k,pan(.62))
s=dict((n,(a,b)) for n,a,b in S)
for x in(M['gate']-.04,s['4'][0],s['6a'][0]): add(x,pon())
add(s['5a'][0]+.02,chin(.06));add(M['nage']+.66,chin(.2));add(M['nage']+.80,chin(.10));[add(M['minna']+.05+.09*k,pon(330-18*k,.16,.15)) for k in range(5)];add(s['7a'][0],suzu());add(M['g1']-.05,pon(1050,.09,.12));add(M['g2']-.05,pon(1320,.12,.14));add(M['jin'],suzu(.06));add(M['mada'],pon(420,.3,.2));add(M['oops'],pon(880,.12,.2));add(M['oops']+.11,pon(1320,.25,.2))
if not IG:
    b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
    b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
mix=np.clip(mix[:int(END*SR)],-.97,.97)
with wave.open(T+'mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
# --- 画面：各ページの完成画像と、文字のない絵の差から、文字だけを取り出して動かす ---
def run(scr,*a):
    if scr in('page3.py','page4.py','osaisen.py','page6.py'):      # 番号なしの版をその場で作る
        c=open(H+scr).read().replace(',592,',',540,')
        c=re.sub(r";badge\(o,\d,122,\d+\)",'',c)
        if scr=='page3.py': c=c.replace("sys.argv[0].endswith('page3.py')","True")
        if scr=='page6.py': c=re.sub(r"(?m)^d=ImageDraw.Draw\(o\);k,y,r=.*$","d=ImageDraw.Draw(o)",c);c=re.sub(r"(?m)^f=J\(84\);.*$","",c);c=re.sub(r"(?m)^d.rounded_rectangle\(\(x-46.*$","",c)
        scr='nb_'+scr;open(H+scr,'w').write(c)
    o=T+scr[:-3]+'_'.join(map(str,a)).replace(' ','')+'.png';subprocess.run([sys.executable,H+scr,o,*map(str,a)],check=True);return np.array(Image.open(o).convert('RGB'))
def E(n): return Image.open(H+'e/'+n).convert('RGB')
def R(im): return np.array(im.resize((1080,1920),Image.LANCZOS))
def stub(scr,cut):                                 # 作り方のとちゅう（文字を入れる前）までを動かす
    g={'__file__':H+scr,'__name__':'x'};sv=sys.argv;sys.argv=[scr,T+'x.png',cut[1]] if cut[1] else [scr,T+'x.png'];exec(open(H+scr).read().split(cut[0])[0],g);sys.argv=sv;return np.array(g['o'].convert('RGB'))
def ov(fin,base,y0=0,y1=1920):                     # 文字だけ（透明の板）
    d=np.abs(fin.astype(int)-base).max(2);m=(d>6).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m[:y0]=0;m[y1:]=0
    m=cv2.GaussianBlur(m,(3,3),0);ys,xs=np.nonzero(m);c=((xs.min()+xs.max())/2,(ys.min()+ys.max())/2);return fin,m,c
B={'1':stub('hatsumode_top.py',('d2=Image.new',None)),'3':R(E('0101_ojigi_torii.png')),'4':R(E('0101_temizu.png')),'5a':stub('osaisen.py',("\nif st=='1'",'1')),'5b':stub('osaisen.py',("\nif st=='1'",'2')),'rei':R(E('0101_rei.png')),'hak':R(E('0101_hakushu.png')),'tat':R(E('0101_tatsu.png')),'mada':R(E('0101_hitori.png'))}
m=E('0101_hitori.png');w=1180;h=w*16//9;B['zoom']=R(m.crop((760-w//2,2440-h,760+w//2,2440)));B['minna']=R(E('0101_minna.png'));B['oops']=R(E('0101_kizuku.png').crop((760-w//2,2440-h,760+w//2,2440)))
F={'1':run('hatsumode_top.py'),'1r':run('hatsumode_top.py','red'),'3':run('page3.py'),'4':run('page4.py'),'5a':run('osaisen.py',1),'5b':run('osaisen.py',2),'6a':run('page6.py',1),'6b':run('page6.py',2),'6c':run('page6.py',3),'7c':run('page7.py',2),'7d':run('page7.py',3),'8':run('page8.py')}
KA=[run('page7.py',1,k) for k in range(12)];KT=[0,.23,.47,.63,.71,.84,.99,1.14,1.33,1.42,1.62]
O={'1t':ov(F['1'],B['1'],0,428),'1y':ov(F['1'],B['1'],428,598),'1j':ov(F['1'],B['1'],598,840),'1c':ov(F['1'],B['1'],1250,1700),
 '1k':ov(F['1r'],B['1'],560,840),'3t':ov(F['3'],B['3'],0,398),'3s':ov(F['3'],B['3'],398,900),
 '4t':ov(F['4'],B['4'],0,366),'4s':ov(F['4'],B['4'],366,700),'4o':ov(F['4'],B['4'],800,1200),'5at':ov(F['5a'],B['5a'],0,625),'5aa':ov(F['5a'],B['5a'],625,900),'5bt':ov(F['5b'],B['5b'],0,408),'5b1':ov(F['5b'],B['5b'],408,552),'5b2':ov(F['5b'],B['5b'],552,700),'5ba':ov(F['5b'],B['5b'],700,900),
 '6at':ov(F['6a'],B['rei'],0,366),'6bt':ov(F['6b'],B['hak'],0,366),'6bc':ov(F['6b'],B['hak'],1100,1560),'6ct':ov(F['6c'],B['rei'],0,366),
 '7c':ov(F['7c'],B['zoom'],0,700),'7d':ov(F['7d'],B['oops'],0,700),'8a':ov(F['8'],B['minna'],0,316),'8b':ov(F['8'],B['minna'],316,700)}
for k in range(12): O[f'k{k}']=ov(KA[k],B['hak'],0,700)
ease=lambda x:1-(1-min(1,max(0,x)))**3
def pop(u,d=.2): return 0 if u<=0 else ease(u/d)+(.07*math.exp(-(u-d)/.09)*math.cos((u-d)*22) if u>d else 0)
def cam(im,z=1,dx=0,dy=0,cx=540,cy=1250): return cv2.warpAffine(im,np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def lay(fr,k,z=1,dx=0,dy=0):
    if z<=.02: return fr
    c,m,(cx,cy)=O[k]
    if abs(z-1)>.002 or dx or dy:
        A_=np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z+dy]]);m2=cv2.warpAffine(m,A_,(1080,1920));c=cv2.warpAffine(c,A_,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    else: m2=m
    a=m2[...,None].astype(np.float32)/255;return (fr*(1-a)+c*a).astype(np.uint8)
from PIL import ImageDraw,ImageFont
FN='/tmp/fonts/luckiest-guy.ttf'
def cnt(n):                                        # 回数の大きな数字
    im=Image.new('RGBA',(300,300),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((20,20,280,280),fill=(255,222,40),outline=(28,24,38),width=12);d.text((150,166),str(n),font=ImageFont.truetype(FN,170),fill=(214,20,34),anchor='mm');return np.array(im)
CN={1:cnt(1),2:cnt(2)}
def num(fr,n,z,cx=540,cy=690):
    if z<=.05: return fr
    im=cv2.resize(CN[n],None,fx=z*.8,fy=z*.8,interpolation=cv2.INTER_AREA);h,w=im.shape[:2];x,y=int(cx-w/2),int(cy-h/2);a=im[...,3:].astype(np.float32)/255;fr=fr.copy();fr[y:y+h,x:x+w]=(fr[y:y+h,x:x+w]*(1-a)+im[...,:3]*a).astype(np.uint8);return fr
bump=lambda u,w:math.sin(math.pi*u/w)**2 if 0<u<w else 0
def frame(t):
    n,a,b=next((x for x in S if x[1]<=t<x[2]),S[-1]);u=t-a
    if n=='1':
        c=max([math.exp(-(t-k)/.07) for k in M['clap1'] if t>=k] or [0]);y=t-M['you'];z=1+.012*u+(.16*ease(y/.16) if y>0 else 0)
        fr=cam(B['1'],z,cx=555,cy=1240)
        if y<0: fr=lay(fr,'1c',1+.18*c)                    # 手をたたく線は、拍手に合わせて
        fr=lay(fr,'1t');fr=lay(fr,'1y',1+(.28*math.exp(-y/.1) if y>0 else 0)+.02*math.sin(t*9),8*math.exp(-y/.18)*math.sin(y*70) if y>0 else 0);return lay(fr,'1j')
    if n=='3':
        fr=cam(B['3'],1+.02*u,cy=1100);g=t-M['gate']
        if g<-.05: return lay(fr,'1k',.7+.3*pop(u+.04),0,-330)
        fr=lay(fr,'3t',.6+.4*pop(g+.09));return fr      # えしゃくは投稿文に
    if n=='4':
        g=t-M['lr'];fr=cam(B['4'],1+.05*ease(g/1.2) if g>0 else 1,cx=520,cy=1420);fr=lay(fr,'4t',.6+.4*pop(u+.04));fr=lay(fr,'4s',pop(g+.05));return lay(fr,'4o',pop(g-.35))
    if n=='5a': fr=cam(B['5a'],1+.03*u,cx=441,cy=1335);fr=lay(fr,'5at',.6+.4*pop(u+.04));return lay(fr,'5aa',pop(u-.7))
    if n=='5b': fr=cam(B['5b'],1.05+.02*u,cx=699,cy=1343);fr=lay(fr,'5bt',.6+.4*pop(u+.04));fr=lay(fr,'5b1',pop(t-M['g1']+.06));fr=lay(fr,'5b2',pop(t-M['g2']+.06));return lay(fr,'5ba',pop(t-M['gc']+.02))
    if n=='5c':                                     # 5円玉が手から飛んで、さい銭箱へ
        x=min(1,u/.62);fr=cam(PB,1.05+.02*(M['nage']+.04-M['g1']+1)+.04*ease(u),cx=699,cy=1343)
        if x<1:
            z=1-.80*x;cx,cy=699+(548-699)*x,1343+(318-1343)*x-420*math.sin(math.pi*x)*.55;wd=abs(math.cos(x*9))*.75+.25
            c=cv2.resize(COIN,(max(4,int(260*z*wd)),max(4,int(260*z))),interpolation=cv2.INTER_AREA);h_,w_=c.shape[:2];X,Y=int(cx-w_/2),int(cy-h_/2)
            if Y>=0: a_=c[...,3:]/255.;fr[Y:Y+h_,X:X+w_]=(fr[Y:Y+h_,X:X+w_]*(1-a_)+c[...,:3]*a_).astype(np.uint8)
        elif u<.95:                                   # キラッ
            im=Image.fromarray(fr);d=ImageDraw.Draw(im);q=(u-.62)/.33
            for g in range(8):
                e=math.radians(45*g+10);r0,r1=30+70*q,50+120*q;d.line((548+r0*math.cos(e),318+r0*math.sin(e),548+r1*math.cos(e),318+r1*math.sin(e)),fill=(255,226,60),width=int(12*(1-q))+2)
            fr=np.array(im)
        return fr
    if n in('6a','6c'):
        q=t-M[n];st=[0,.80] if n=='6a' else [0];k=sum(q>=x for x in st);p=0      # 立つ → 下げる.2秒 → 止まる.3秒 → 起きる.18秒 → 立つ → もう1回
        for i,x in enumerate(st):
            if q>=x: p=ease((q-x)/.22)
            if q>=x+.50 and i+1<len(st): p=1-ease((q-x-.50)/.18)
        fr=B['hak'] if n=='6c' and q<-.25 else B['mada'] if n=='6c' and q>.72 else rei(p)      # みんなは起きるのに、かんじいだけそのまま
        fr=lay(fr,n+'t',.6+.4*pop(u+.04));return num(fr,k,pop(q-st[k-1]) if k else 0)
    if n=='6b':
        c=max([math.exp(-(t-k)/.09) for k in CL if t>=k] or [0]);k=sum(t>=x for x in CL);fr=cam(B['hak'],1+.035*c,cy=1300)
        if k and c>.12: fr=lay(fr,'6bc',1+.12*c)
        fr=lay(fr,'6bt',.6+.4*pop(u+.04));return num(fr,k,pop(t-CL[k-1]) if k else 0)
    if n=='7a':
        q=t-M['jp'];k=sum(q>=x for x in KT);return lay(cam(B['hak'],1),f'k{k}',.7+.3*pop(u+.04))
    if n=='7c':
        z=1+.16*ease(u/.9);fr=cam(B['zoom'],z,cx=540,cy=1560);return lay(fr,'7c',pop(u+.02))
    if n=='7d': return cam(B['oops'],1.16+.05*math.exp(-u/.1)*math.cos(u*30),cx=540,cy=1560)
    p=ease(u/.45);fr=cam(B['minna'],1.5-.5*p,cx=540,cy=1450);fr=lay(fr,'8a',pop(u-.35));fr=lay(fr,'8b',pop(u-.75)+.02*math.sin(u*9)*(u>1));x=(t-(END-.25))/.22
    return cv2.addWeighted(fr,1-min(1,x),frame(0),min(1,x),0) if x>0 else fr
# 前の5人だけの切り抜き（kirinuki_rei.py）。後ろの人とさい銭箱は動かさない
RM=cv2.resize(cv2.imread(H+'e/0101_rei_mask.png',0),(1080,1920),interpolation=cv2.INTER_AREA);BOX=1740
sm=cv2.resize(cv2.dilate(RM,np.ones((9,9))),(540,960));BGR=cv2.resize(cv2.inpaint(cv2.resize(B['rei'],(540,960),interpolation=cv2.INTER_AREA),(sm>20).astype(np.uint8)*255,5,cv2.INPAINT_TELEA),(1080,1920))
k0=(cv2.dilate(RM,np.ones((9,9)))[...,None]>20);BGR=np.where(k0,BGR,B['rei']).astype(np.uint8)
UP=.13                                              # 体を起こした分
def bow(up):                                       # up=0 深いおじぎ、1 体を起こした所
    if up<.004: return B['rei']
    z=1+UP*up;A_=np.float32([[1,0,0],[0,z,BOX-BOX*z]]);c=cv2.warpAffine(B['rei'],A_,(1080,1920),borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(RM,A_,(1080,1920)).astype(np.float32)[...,None]/255
    f=(BGR*(1-m)+c*m).astype(np.uint8);f[BOX-2:]=B['rei'][BOX-2:];return f
def rei(p):                                        # p=0 まっすぐ立つ、1 深いおじぎ（手前の5人だけ動く）
    if p<=.2: return B['tat']
    return bow((1-p)*1.5)
_p=Image.fromarray(B['5b']).convert('RGB');_o=R(E('0101_tenohira.png')) if E('0101_tenohira.png').height*1080/E('0101_tenohira.png').width<1920 else np.array(E('0101_tenohira.png').resize((1080,round(E('0101_tenohira.png').height*1080/E('0101_tenohira.png').width)),Image.LANCZOS).crop((0,0,1080,1920)))
_m=np.zeros((1920,1080),np.uint8);cv2.circle(_m,(699,1343),124,255,-1);COIN=np.dstack([_o,_m])[1343-130:1343+130,699-130:699+130].copy();cv2.circle(COIN,(130,130),1,(0,0,0,0),0) if 0 else None
_h=np.zeros((1920,1080),np.uint8);cv2.circle(_h,(699,1343),136,255,-1);cv2.circle(_h,(441,1335),138,255,-1);PB=cv2.cvtColor(cv2.inpaint(cv2.cvtColor(_o,cv2.COLOR_RGB2BGR),_h,9,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB)
_q=cv2.resize(_o[1590-85:1590+85,740-85:740+85],(360,360),interpolation=cv2.INTER_CUBIC);_mm=np.zeros((360,360),np.uint8);cv2.circle(_mm,(180,180),166,255,-1)      # 5円玉のあとは、手のひらの別の所の肌をうつしてなじませる
_a=PB.copy();cv2.circle(_a,(441,1335),138,tuple(int(v) for v in np.median(_o[1190:1215,560:640].reshape(-1,3),axis=0)),-1);PB=cv2.seamlessClone(_q.astype(np.uint8),_a,_mm,(701,1352),cv2.NORMAL_CLONE)
_c=np.zeros((1920,1080),np.uint8);cv2.circle(_c,(441,1335),160,255,-1);_c5=np.zeros_like(_c);cv2.circle(_c5,(701,1352),170,255,-1);_c[_c5>0]=0;cv2.circle(_c,(441,1335),129,255,-1);_c=cv2.GaussianBlur(_c,(5,5),0)[...,None]/255.;PB=(PB*(1-_c)+_o*_c).astype(np.uint8);PB=cv2.convertScaleAbs(PB,alpha=.92)
if __name__=='__main__':
    for n,a,b in S: print(n,round(a,2),round(b,2))
    print('長さ',round(END,2))
    if '-s' in sys.argv:                            # 見本：場面の画面だけ書き出す
        for k in map(float,sys.argv[sys.argv.index('-s')+1].split(',')): Image.fromarray(frame(k)).save(T+f's_{k:05.2f}.png')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',T+'mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
