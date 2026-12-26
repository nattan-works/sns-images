# かんじい 12/31「おおみそか」：除夜の鐘＋紺と金の冒頭 → 3択 → 例文カラオケ → オチ（2026-12-26）。使い方: python3 omisoka_make.py out.mp4 [ig]
import sys,math,subprocess,wave,random,os
import numpy as np,cv2
ROOT=os.path.dirname(os.path.abspath(__file__))+'/../'
exec(open(ROOT+'v4-konbini-food/moji.py').read())
VD=ROOT+'v6-omisoka/voice/';IG='ig' in sys.argv;SC=ROOT+'character-v2/scenes/';BGM=ROOT+'../scripts/bgm/bgm_kanjii.wav'
FX=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
D=(28,24,38);N=(34,58,110);NV=(16,28,78);RD=(205,30,30);YL=(255,212,59)
CD,ANS,EX,OC,EN,END=2.4,5.4,7.05,9.45,12.82,14.9 if IG else 14.5
def bg(f):
    im=cv2.imread(SC+f);im=cv2.resize(im,(1086,1920),interpolation=cv2.INTER_AREA)[:,3:1083];return cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
B1,B2=bg('1231_omisoka_ie.png'),bg('1231_omisoka_ie_ochi.png')
def cam(im,z,dx=0,dy=0): return cv2.warpAffine(im,np.float32([[z,0,540-540*z+dx],[0,z,1350-1350*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def L(f):
    im=Image.new('RGBA',(1080,1100),(0,0,0,0));f(ImageDraw.Draw(im),im);return im
def tx(d,y,s,f,c=D,sw=10,x=540): d.text((x,y),s,font=f,fill=c,stroke_width=sw,stroke_fill='white',anchor='mm')
def tag(d,t,f,y,hh):
    w=d.textlength(t,font=f)+60;d.rounded_rectangle((540-w/2,y-hh,540+w/2,y+hh),20,fill=NV,outline=YL,width=6);d.text((540,y),t,font=f,fill=YL,anchor='mm')
PWR=lambda d:tag(d,'Tonight is HUGE in Japan!',FX(52),290,39)
def ch(d,on=None):
    for i,t in enumerate(["New Year's Eve",'Christmas Eve','Birthday']):
        y=672+i*94;off=on is not None and i!=on;hit=i==on
        d.rounded_rectangle((200,y-41,880,y+41),41,fill=N if hit else (224,224,228) if off else 'white',outline=None if off or hit else D,width=4)
        d.ellipse((212,y-30,272,y+30),fill='white' if hit else (160,160,165) if off else D);d.text((242,y),'ABC'[i],font=FX(34),fill=N if hit else 'white',anchor='mm')
        d.text((302,y),t,font=FX(48),fill='white' if hit else (130,130,136) if off else D,anchor='lm')
def q(n):
    def f(d,im):
        PWR(d);tx(d,425,'おおみそか',J(148),sw=11,x=465);tx(d,520,'omisoka',FX(46),N,8,x=465);tx(d,588,'What does it mean?',FX(54))
        ch(d);d.ellipse((856,345,1016,505),fill=N,outline='white',width=10);d.text((936,425),str(n),font=FX(112),fill='white',anchor='mm')
    return f
def a(d,im): PWR(d);tx(d,425,'おおみそか',J(160),sw=11);tx(d,520,'omisoka',FX(46),N,8);tx(d,588,"= New Year's Eve",FX(62),N);ch(d,0)
RU=[('大晦日','おおみそか'),('に',''),('、',''),('そ',''),('ば',''),('を',''),('食','た'),('べ',''),('ま',''),('す',''),('。','')]
def ex(k):
    def f(d,im):
        tx(d,320,'おおみそか',J(112),sw=9);d.rounded_rectangle((60,425,1020,690),28,fill=(252,249,240))
        ft=J(68);rf=J(32,'Bold');x=540-sum(d.textlength(c,font=ft) for c,_ in RU)/2+12
        for i,(c,r) in enumerate(RU):
            w=d.textlength(c,font=ft);col=RD if i<k else D;d.text((x,553),c,font=ft,fill=col,anchor='lm')
            if r:d.text((x+w/2,494),r,font=rf,fill=col,anchor='mm')
            x+=w
        d.text((540,641),"We eat soba on New Year's Eve.",font=FX(44),fill=(90,90,105),anchor='mm')
    return f
def oc(s):
    def f(d,im):
        d.rounded_rectangle((90,265,990,265+(530 if s==2 else 330 if s else 200)),32,fill=(255,255,255,245))
        d.text((540,325),'Everyone eats',font=FX(64),fill=D,anchor='mm');d.text((540,405),'soba tonight...',font=FX(64),fill=D,anchor='mm')
        if s: d.text((540,520),'NOT ramen!',font=FX(96),fill=RD,anchor='mm')
        if s==2:
            d.text((540,650),"Didn't get it?",font=FX(54),fill=N,anchor='mm');d.text((540,727),'Save it & review!' if IG else 'Watch it again!',font=FX(66),fill=N,anchor='mm')
    return f
# --- 冒頭：夜空の紺＋金の文字（まるくて元気な文字・キラキラ・大きくなって止まる） ---
G1,G2=(255,246,150),(255,184,20)
def panel():
    S=2;im=Image.new('RGBA',(1080*S,1100*S),(0,0,0,0));m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((36*S,232*S,1044*S,694*S),56*S,fill=255)
    g=Image.new('RGBA',im.size);gd=ImageDraw.Draw(g)
    for y in range(im.height):
        k=min(1,max(0,(y/S-232)/462));gd.line((0,y,im.width,y),fill=(int(10+22*k),int(18+34*k),int(62+62*k),255))
    r=random.Random(5)
    for i in range(70):
        x,y=r.uniform(50,1030)*S,r.uniform(245,680)*S;q=r.uniform(1,3.2)*S;gd.ellipse((x-q,y-q,x+q,y+q),fill=(255,244,200,255))
    im.paste(g,(0,0),m);ImageDraw.Draw(im).rounded_rectangle((36*S,232*S,1044*S,694*S),56*S,outline=(255,205,70,255),width=9*S);return im.resize((1080,1100),Image.LANCZOS)
PA=panel();PM=np.asarray(PA)[...,3]
W1=word('TONIGHT IS',F3,92,W,(255,244,214),0,NV,14,NV,8,640);W2=word('HUGE',F3,250,G1,G2,0,NV,18,(150,84,0),18,860);W2=W2.resize((int(W2.width*1.42),int(W2.height*1.1)),Image.LANCZOS);W3=word('IN JAPAN!',F3,104,W,(255,244,214),0,NV,14,NV,8,700)
YB_=L(lambda d,im:d.text((540,800),'おおみそか',font=J(172),fill=D,stroke_width=13,stroke_fill='white',anchor='mm'))
def spark(d,x,y,r,al):
    p=[(x+(r if i%2==0 else r*.2)*math.cos(math.pi*i/4),y+(r if i%2==0 else r*.2)*math.sin(math.pi*i/4)) for i in range(8)]
    p=[(x+(r if i%2==0 else r*.24)*math.cos(math.pi*i/4),y+(r if i%2==0 else r*.24)*math.sin(math.pi*i/4)) for i in range(8)] if False else [pt for i in range(4) for pt in ((x+r*math.cos(math.pi*i/2),y+r*math.sin(math.pi*i/2)),(x+r*.2*math.cos(math.pi*i/2+math.pi/4),y+r*.2*math.sin(math.pi*i/2+math.pi/4)))]
    d.polygon(p,fill=(255,238,150,int(255*al)))
SP=[(120,305,36,.0),(960,300,42,1.1),(130,632,34,2.1),(955,630,38,3.0),(235,650,20,4.0),(850,290,22,5.0)]
def intro(t):
    im=PA.copy();ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    for k in range(3):   # 鐘の音の輪（まるい波。放射状のしまにしない）
        u=t-.02-k*.28
        if 0<u<1.5:
            r=90+620*u;al=int(150*(1-u/1.5));d.ellipse((540-r,465-r*.62,540+r,465+r*.62),outline=(255,214,110,al),width=max(2,int(9*(1-u/1.5))))
    for x,y,r,p in SP: k=.55+.45*math.sin(t*5+p);spark(d,x,y,r*(.7+.3*k),.35+.65*k)
    o=np.asarray(ov).copy();o[...,3]=np.minimum(o[...,3],np.where(PM>250,255,0));im.alpha_composite(Image.fromarray(o))
    e=min(1,t/.22);z=.86+.14*(1-(1-e)**3)+(.06*math.exp(-(t-.22)/.1)*math.cos((t-.22)*20) if t>.22 else 0)
    sh=5*math.exp(-t*3)*math.sin(t*70)
    put(im,W2,540+sh,470,0,z);put(im,W1,540,310);put(im,W3,540,626);im.alpha_composite(YB_);return im
OV=[(CD,CD+1,L(q(3))),(CD+1,CD+2,L(q(2))),(CD+2,ANS,L(q(1))),(ANS,EX,L(a)),(OC,OC+1.88,L(oc(0))),(OC+1.88,EN,L(oc(1))),(EN,99,L(oc(2)))]
KA=[L(ex(k)) for k in range(len(RU)+1)]
E0=EX+.05;KT=[E0+x for x in(.0,.58,.74,1.12,1.3,1.48,1.56,1.64,1.72,1.86,1.95)]
pop=lambda a,amp,tau=.08: amp*math.exp(-a/tau)*math.cos(a*22) if 0<=a<.6 else 0
def frame0(t):
    if t<CD: b=cam(B1,1.02+.03*t/CD+pop(t-.2,.02),0,0);l=intro(t);z=1+(pop(t-1.68,.04) if t>1.6 else 0)
    elif t<OC: b=cam(B1,1.02+.035*(t-CD)/(OC-CD)+pop(t-ANS,.03),0,3*math.sin(t*5));z=1
    else:
        u=t-OC;s=5 if u<1.88 else 4;b=cam(B2,1.02+.03*u/5+pop(u,.05)+pop(u-1.88,.05),s*math.sin(t*38)*math.exp(-(u%1.88)*1.6),0);z=1
    if t>=CD:
        if EX<=t<OC: l=KA[sum(t>=k for k in KT)];z=1+pop(t-EX,.1)
        else: l,z=next((l,1+pop(t-x,.1)) for x,y,l in OV if x<=t<y)
    o=Image.fromarray(b)
    if abs(z-1)>.004:
        w,h=int(1080*z),int(1100*z);l=l.resize((w,h),Image.BILINEAR);o.paste(l,(540-w//2,int(500-500*z)),l)
    else:o.paste(l,(0,0),l)
    return o
def frame(t):
    f=frame0(t);x=min(1,max(0,(t-(END-.4))/.3));return Image.blend(f,frame0(0),x) if x>0 else f
SR=44100
def seg(f,parts,tempo=1.0,db=-18):
    n=len(parts);fl=';'.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03,apad=pad_dur={g}[s{i}]' for i,(x,y,g) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VD+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
if __name__=='__main__':
    jp=seg('omisoka_w2.wav',[(0,.72,0)])
    en=seg('save_kanjii.wav',[(.72,1.5,.08),(1.88,3.45,0)],1.25) if IG else seg('again_kanjii.wav',[(0,.69,.1),(1.2,2.04,0)],1.05)
    V=[(.12,seg('o0.wav',[(1.24,3.16,0)],1.28)),(1.66,jp),(CD+.12,seg('y1.wav',[(.23,1.19,0)])),(ANS+.06,seg('omisoka_a.wav',[(0,1.22,0)])),(E0,seg('omisoka_e2.wav',[(0,2.24,0)])),(OC+.05,seg('omisoka_ochi.wav',[(0,1.86,.1)],1.1)),(OC+1.9,seg('omisoka_ochi.wav',[(2.2,3.84,0)],1.12)),(EN+.05,en)]
    mix=np.zeros(int(END*SR)+SR,np.float32);last=0
    for t,x in V: print(round(t,2),round(t+len(x)/SR,2),'重なり!' if t<last-.03 else '');i=int(t*SR);mix[i:i+len(x)]+=x;last=t+len(x)/SR
    assert last<END-.03
    def tone(f,d,v,fade=False):
        t=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*f*t)*v/8;return (x*np.clip(1-(t-.05)/.3,0,1) if fade else x).astype(np.float32)
    # 除夜の鐘「ゴーン」（計算で作った音）
    t=np.arange(int(2.6*SR))/SR;gg=sum(am*np.exp(-t/dc)*np.sin(2*np.pi*hz*t+ph) for hz,am,dc,ph in[(118,1,1.3,0),(119.6,.6,1.3,1),(236,.75,1.0,.4),(283,.5,.8,1.2),(352,.42,.6,2),(475,.3,.45,.7),(640,.2,.3,.2),(905,.14,.18,1)])
    gg+=np.random.default_rng(2).normal(0,.5,len(t))*np.exp(-t/.012);gg*=np.minimum(1,t/.003)*np.clip((2.6-t)/.5,0,1);gg*=.26/np.abs(gg).max();mix[:len(gg)]+=gg.astype(np.float32)
    for t,x in [(CD,tone(1050,.07,.35)),(CD+1,tone(1050,.07,.35)),(CD+2,tone(1050,.07,.35)),(ANS,tone(1568,.35,.4,True))]: i=int(t*SR);mix[i:i+len(x)]+=x
    if not IG:
        b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
        b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
    mix=np.clip(mix[:int(END*SR)],-.97,.97);w=wave.open('/tmp/om/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/tmp/om/mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(round(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
