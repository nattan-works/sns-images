# かんじい 12/27「寿司」作り直し：網点＋水色・紺ふちの冒頭（横からすべりこむ）→ 3択 → 例文カラオケ → オチ（2026-12-26）。使い方: python3 sushi_make.py out.mp4 [ig] / still 秒 out.png
import sys,math,subprocess,wave,os,json
import numpy as np,cv2
ROOT=os.path.dirname(os.path.abspath(__file__))+'/../'
exec(open(ROOT+'v4-konbini-food/moji.py').read())
VD=ROOT+'v7-sushi/voice/';IG='ig' in sys.argv;SC=ROOT+'character-v2/scenes/'
BGM=ROOT+'../scripts/bgm/'+next(x['曲'] for x in json.load(open(ROOT+'../scripts/bgm/used_kanjii.json')) if x['日']=='2026-12-27')
FX=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
D=(28,24,38);N=(34,58,110);NV=(16,28,78);RD=(205,30,30);SK=(150,226,255)
CD,ANS,EX,OC,EN,END=1.6,4.6,6.75,9.25,12.7,14.75 if IG else 14.4
def bg(f):
    im=cv2.imread(SC+f);im=cv2.resize(im,(1086,1920),interpolation=cv2.INTER_AREA)[:,3:1083];return cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
B1=bg('1227_sushi_kaiten.png');B2=bg('1227_sushi_kaiten_ochi.png') if os.path.exists(SC+'1227_sushi_kaiten_ochi.png') else B1
def cam(im,z,dx=0,dy=0): return cv2.warpAffine(im,np.float32([[z,0,540-540*z+dx],[0,z,1350-1350*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
new_=lambda:Image.new('RGBA',(1080,1100),(0,0,0,0))
def L(f):
    im=new_();f(ImageDraw.Draw(im));return im
def tx(d,y,s,f,c=D,sw=10,x=540): d.text((x,y),s,font=f,fill=c,stroke_width=sw,stroke_fill='white',anchor='mm')
def sprite(f,w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0));f(ImageDraw.Draw(im));return im
def pwr(d):
    f=FX(48);t='Must-know before visiting Japan!';w=d.textlength(t,font=f)+56;d.rounded_rectangle((540-w/2,252,540+w/2,328),20,fill=NV,outline=SK,width=6);d.text((540,290),t,font=f,fill='white',anchor='mm')
ease=lambda x:1-(1-min(1,max(0,x)))**3
bump=lambda v,w:math.sin(math.pi*v/w) if 0<v<w else 0
pop=lambda a,amp,tau=.1: amp*math.exp(-a/tau)*math.cos(a*22) if 0<=a<.7 else 0
# --- 冒頭：網点（漫画の点々）の雲形の上に、水色＋紺ふちの文字 ---
def dots():
    S=2;im=Image.new('RGBA',(1080*S,1100*S),(0,0,0,0));m=Image.new('L',im.size,0);md=ImageDraw.Draw(m)
    md.rounded_rectangle((40*S,240*S,1040*S,690*S),70*S,fill=255)
    g=Image.new('RGBA',im.size,(255,255,255,255));gd=ImageDraw.Draw(g)
    for r,y in enumerate(range(230,705,21)):
        for x in range(30,1060,24):
            xx=x+(12 if r%2 else 0);k=min(1,max(0,(abs(y-465)/235)*.75+(abs(xx-540)/510)*.45-.12));q=11.5*k
            if q>1: gd.ellipse(((xx-q)*S,(y-q)*S,(xx+q)*S,(y+q)*S),fill=(98,190,240,255))
    im.paste(g,(0,0),m);ImageDraw.Draw(im).rounded_rectangle((40*S,240*S,1040*S,690*S),70*S,outline=NV+(255,),width=10*S);return im.resize((1080,1100),Image.LANCZOS)
DT=dots()
W1=word('MUST KNOW',F1,200,(190,240,255),(70,180,250),0,NV,20,NV,16,800)
W2=word('BEFORE',F1,92,W,W,0,K,14,NV,8,420);W3=word('JAPAN!',F1,196,(255,250,150),(255,196,20),0,NV,20,NV,16,620)
def hop(im,t,f,cx,y,u,step,h,sw,c=D):
    d=ImageDraw.Draw(im);x=cx-d.textlength(t,font=f)/2
    for i,k in enumerate(t):
        d.text((x,y-h*bump(u-step*i,.26)),k,font=f,fill=c,stroke_width=sw,stroke_fill='white',anchor='lm');x+=d.textlength(k,font=f)
def intro(t):
    im=DT.copy();a=1 if t<=0 else ease((t-.02)/.2);b=1 if t<=0 else ease((t-.1)/.22)
    # 最初のコマから文字は全部見えている。小さく横にずれた所から、すべりこんで止まる
    o=lambda e,s:s*(1-e)*60 if t>0 else 0
    put(im,W1,540+o(a,1),350,-2,1+pop(t-.2,.05));put(im,W2,282-o(b,1),535,-2);put(im,W3,690+o(b,1),545,-2,1+pop(t-.3,.07))
    hop(im,'寿司',J(190),540,800,t-.82,.12,34,13);return im
CH=['Noodle soup','Rice with fish','Sweet bean cake'];OK=1
def chs(i,st):
    def f(d):
        d.rounded_rectangle((10,9,690,91),41,fill=N if st==1 else (224,224,228) if st==2 else 'white',outline=D if st==0 else None,width=4)
        d.ellipse((22,20,82,80),fill='white' if st==1 else (160,160,165) if st else D);d.text((52,50),'ABC'[i],font=FX(34),fill=N if st==1 else 'white',anchor='mm')
        d.text((112,50),CH[i],font=FX(48),fill='white' if st==1 else (130,130,136) if st else D,anchor='lm')
    return sprite(f,700,100)
CS={(i,k):chs(i,k) for i in range(3) for k in range(3)}
NS={n:sprite(lambda d,n=n:(d.ellipse((6,6,174,174),fill=RD if n==1 else N,outline='white',width=10),d.text((90,90),str(n),font=FX(112),fill='white',anchor='mm')),180,180) for n in(1,2,3)}
TAGL=L(pwr);QL=L(lambda d:(tx(d,517,'sushi',FX(48),N,8),tx(d,584,'What is it?',FX(54))));AL=L(lambda d:tx(d,517,'sushi',FX(48),N,8))
AN=sprite(lambda d:d.text((450,50),'= rice with fish',font=FX(62),fill=N,stroke_width=10,stroke_fill='white',anchor='mm'),900,100)
def fr_q(u):
    im=TAGL.copy();im.alpha_composite(QL);n=max(1,3-int(u));f=u-(3-n);hop(im,'寿司',J(146),540,402,u-.05,.12,26,11)
    for i in range(3):
        e=ease((u+.1-.1*i)/.24)
        if e>0: put(im,CS[i,0],540,672+94*i+(1-e)*50,0,.8+.2*e)
    j=5*math.sin(f*45) if n==1 else 0;put(im,NS[n],880+j,425,0,1+.4*math.exp(-f/.1));return im
def spark(d,x,y,r): d.polygon([pt for i in range(4) for pt in ((x+r*math.cos(math.pi*i/2),y+r*math.sin(math.pi*i/2)),(x+r*.2*math.cos(math.pi*i/2+math.pi/4),y+r*.2*math.sin(math.pi*i/2+math.pi/4)))],fill=(255,206,40,255))
def fr_a(u):
    im=TAGL.copy();im.alpha_composite(AL);tx(ImageDraw.Draw(im),402,'寿司',J(150),sw=11);put(im,AN,540,588,0,.3+.7*ease(u/.15)+pop(u-.15,.12) if u>0 else .3)
    for i in range(3):
        if i!=OK: put(im,CS[i,2],540,672+94*i)
    put(im,CS[OK,1],540,672+94*OK,4*math.exp(-u*3)*math.sin(u*24),1+.08*math.exp(-u*3)+pop(u,.12));d=ImageDraw.Draw(im)
    for k,(x,y,r) in enumerate([(150,740,34),(932,740,40),(150,470,26),(930,480,28)]):
        v=min(1,max(0,(u-.05*k)/.2));spark(d,x,y,r*v*(.8+.2*math.sin(u*8+k))) if v>.05 else 0
    return im
RU=[('回転寿司','かいてんずし'),('で',''),('好','す'),('き',''),('な',''),('ネ',''),('タ',''),('を',''),('選','えら'),('び',''),('ま',''),('し',''),('た',''),('。','')]
E0=EX+.02;MO=[6,1,1,1,1,1,1,1,2,1,1,1,1,0];T0,T1=.127,2.42
KT=[E0+T0+(T1-T0)*sum(MO[:i])/sum(MO) for i in range(len(RU))]
def fr_ex(t):
    im=new_();d=ImageDraw.Draw(im);tx(d,330,'寿司',J(128),sw=10);d.rounded_rectangle((44,430,1036,725),28,fill=(252,249,240))
    ft=J(57);rf=J(27,'Bold');x=540-sum(d.textlength(c,font=ft) for c,_ in RU)/2+10
    for i,(c,r) in enumerate(RU):
        w=d.textlength(c,font=ft);col=RD if t>=KT[i] else D;y=-14*bump(t-KT[i],.4 if i==0 else .2);d.text((x,545+y),c,font=ft,fill=col,anchor='lm')
        if r:d.text((x+w/2,494+y),r,font=rf,fill=col,anchor='mm')
        x+=w
    d.text((540,627),'I chose my favorite toppings',font=FX(42),fill=(90,90,105),anchor='mm');d.text((540,680),'at a conveyor-belt sushi place.',font=FX(42),fill=(90,90,105),anchor='mm');return im
P30=sprite(lambda d:d.text((400,80),'30 plates...',font=FX(112),fill=N,anchor='mm'),800,160)
SH=sprite(lambda d:d.text((450,75),'STILL HUNGRY!',font=FX(100),fill=RD,anchor='mm'),900,150)
WA=sprite(lambda d:d.text((400,60),'Save it & review!' if IG else 'Watch it again!',font=FX(66),fill=N,anchor='mm'),800,120)
NT=1.95
def fr_oc(u,v):
    im=new_();d=ImageDraw.Draw(im);d.rounded_rectangle((80,265,1000,265+170+125*ease((u-NT+.1)/.15)+200*ease(v/.18)),32,fill=(255,255,255,245))
    put(im,P30,540,350,0,1+(.3*max(0,1-(u-.75)/.12) if u>=.75 else 0)+pop(u-.87,.06))
    if u>=NT-.04: put(im,SH,540,485,0,1+.27*max(0,1-(u-NT+.04)/.12)+pop(u-NT-.08,.08))
    if v>.1:
        d.text((540,615),"Didn't get it?",font=FX(54),fill=N,anchor='mm');put(im,WA,540,692,0,1+.05*math.sin((v-.1)*9))
    return im
def shake(a,amp,tau): return amp*math.exp(-a/tau)*math.sin(a*62) if a>=0 else 0
def frame0(t):
    if t<CD: b=cam(B1,1.05-.02*ease(t/.4));l=intro(t)
    elif t<ANS: b=cam(B1,1.03);l=fr_q(t-CD)
    elif t<EX: b=cam(B1,1.03+pop(t-ANS,.03));l=fr_a(t-ANS)
    elif t<OC: b=cam(B1,1.03+.04*ease((t-EX)/1.2));l=fr_ex(t)
    else: u=t-OC;b=cam(B2,1.03+(.05*math.exp(-(u-NT)/.3) if u>=NT else 0),shake(u-NT,30,.2),shake(u-NT+.01,14,.2));l=fr_oc(u,t-EN)
    o=Image.fromarray(b);o.paste(l,(0,0),l);return o
def frame(t):
    f=frame0(t);x=min(1,max(0,(t-(END-.4))/.3));return Image.blend(f,frame0(0),x) if x>0 else f
SR=44100
def seg(f,parts,tempo=1.0,db=-18):
    n=len(parts);fl=';'.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03,apad=pad_dur={g}[s{i}]' for i,(x,y,g) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VD+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
if __name__=='__main__':
    if sys.argv[1]=='still': frame(float(sys.argv[2])).save(sys.argv[3]);sys.exit()
    jp=seg('sushi_a.wav',[(2.55,3.02,0)])
    en=seg('save_kanjii.wav',[(.72,1.5,.08),(1.88,3.45,0)],1.25) if IG else seg('again_kanjii.wav',[(0,.69,.1),(1.2,2.04,0)],1.05)
    V=[(.1,seg('sushi_q.wav',[(0,.52,0)])),(.8,jp),(CD+.1,seg('sushi_q.wav',[(.72,2.1,0)])),(ANS+.05,seg('sushi_a.wav',[(0,1.18,0.05),(1.4,2.15,0)],1.05)),(E0,seg('sushi_e.wav',[(0,2.45,0)])),(OC+.05,seg('sushi_ochi.wav',[(0,.74,0)])),(OC+.8,seg('sushi_ochi.wav',[(.91,1.86,0)])),(OC+NT,seg('sushi_ochi.wav',[(2.06,3.62,0)],1.08)),(EN+.05,en)]
    mix=np.zeros(int(END*SR)+SR,np.float32);last=0
    for t,x in V: print(round(t,2),round(t+len(x)/SR,2),'重なり!' if t<last-.03 else '');i=int(t*SR);mix[i:i+len(x)]+=x;last=t+len(x)/SR
    assert last<END-.03
    def tone(f,d,v,fade=False):
        t=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*f*t)*v/8;return (x*np.clip(1-(t-.05)/.3,0,1) if fade else x).astype(np.float32)
    for t,x in [(CD,tone(1050,.07,.35)),(CD+1,tone(1050,.07,.35)),(CD+2,tone(1050,.07,.35)),(ANS,tone(1568,.35,.4,True))]: i=int(t*SR);mix[i:i+len(x)]+=x
    if not IG:
        b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
        b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
    mix=np.clip(mix[:int(END*SR)],-.97,.97);wv=f'/tmp/su/mix{int(IG)}.wav';w=wave.open(wv,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',wv,'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(round(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
