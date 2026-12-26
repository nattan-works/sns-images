# かんじい 12/29「やばい」：3択＋例文カラオケ＋オチ（2026-12-26）。使い方: python3 yabai_make.py out.mp4 [ig]
import sys,math,subprocess,wave,random
import numpy as np,cv2
exec(open('/tmp/moji.py').read())
IG='ig' in sys.argv;SC='/home/claude/sns-images/kanjii-ramen/character-v2/scenes/';BGM='/home/claude/sns-images/scripts/bgm/bgm_kanjii_04.wav'
FX=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
D=(28,24,38);N=(34,58,110);RD=(205,30,30);YL=(255,212,59)
CD,ANS,EX,OC,EN,END=2.25,5.25,7.65,9.2,11.45,13.5 if IG else 13.3
def bg(f):
    im=cv2.imread(SC+f);im=cv2.resize(im,(1086,1920),interpolation=cv2.INTER_AREA)[:,3:1083];return cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
B1,B2=bg('1229_yabai_living.png'),bg('1229_yabai_ochi_living.png')
def cam(im,z,dx=0,dy=0): return cv2.warpAffine(im,np.float32([[z,0,540-540*z+dx],[0,z,1350-1350*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def L(f):
    im=Image.new('RGBA',(1080,1100),(0,0,0,0));f(ImageDraw.Draw(im),im);return im
def tx(d,y,s,f,c=D,sw=10,x=540): d.text((x,y),s,font=f,fill=c,stroke_width=sw,stroke_fill='white',anchor='mm')
def tag(d,t,f,y,hh):
    w=d.textlength(t,font=f)+60;d.rounded_rectangle((540-w/2,y-hh,540+w/2,y+hh),20,fill=YL,outline=D,width=5);d.text((540,y),t,font=f,fill=D,anchor='mm')
PWR=lambda d:tag(d,'Anime characters SCREAM this!',FX(48),288,37)
def ch(d,on=None):
    for i,t in enumerate(['Awesome! / Oh no!','Thank you','Good morning']):
        y=650+i*94;off=on is not None and i!=on;hit=i==on
        d.rounded_rectangle((180,y-41,900,y+41),41,fill=N if hit else (224,224,228) if off else 'white',outline=None if off or hit else D,width=4)
        d.ellipse((192,y-30,252,y+30),fill='white' if hit else (160,160,165) if off else D);d.text((222,y),'ABC'[i],font=FX(34),fill=N if hit else 'white',anchor='mm')
        d.text((280,y),t,font=FX(48),fill='white' if hit else (130,130,136) if off else D,anchor='lm')
def q(n):
    def f(d,im):
        PWR(d);tx(d,425,'やばい',J(170),sw=11);tx(d,553,'What does it mean?',FX(58));ch(d)
        d.ellipse((848,345,1008,505),fill=N,outline='white',width=10);d.text((928,425),str(n),font=FX(112),fill='white',anchor='mm')
    return f
def a(d,im): PWR(d);tx(d,425,'やばい',J(170),sw=11);tx(d,553,'= awesome! / oh no!',FX(62),N);ch(d,0)
def ex(k):
    def f(d,im):
        tx(d,330,'やばい',J(120),sw=9);d.rounded_rectangle((70,430,1010,660),28,fill=(252,249,240))
        t='このケーキ、やばい！';ft=J(80);x=540-d.textlength(t,font=ft)/2
        for i,c in enumerate(t): d.text((x,520),c,font=ft,fill=RD if i<k else D,anchor='lm');x+=d.textlength(c,font=ft)
        d.text((540,614),'This cake is amazing!',font=FX(48),fill=(90,90,105),anchor='mm')
    return f
def oc(s):
    def f(d,im):
        d.rounded_rectangle((90,265,990,265+(560 if s==2 else 390 if s else 190)),32,fill=(255,255,255,245))
        d.text((540,325),'I ate',font=FX(66),fill=D,anchor='mm');d.text((540,405),'the WHOLE cake...',font=FX(66),fill=D,anchor='mm')
        if s: d.text((540,545),'やばい！',font=J(150),fill=RD,anchor='mm')
        if s==2:
            d.text((540,690),"Didn't get it?",font=FX(56),fill=N,anchor='mm');d.text((540,765),'Save it & review!' if IG else 'Watch it again!',font=FX(66),fill=N,anchor='mm')
    return f
def burst(sx,sy,col,seed=7):
    random.seed(seed);S=2;im=Image.new('RGBA',(1080*S,1100*S),(0,0,0,0));p=[]
    for i in range(34):
        r=random.uniform(.95,1.05) if i%2 else .8;t=math.pi*i/17;p.append(((540+sx*r*math.cos(t))*S,(445+sy*r*math.sin(t))*S))
    ImageDraw.Draw(im).polygon(p,fill=col);return im.resize((1080,1100),Image.LANCZOS)
BU=burst(518,232,K+(255,));BU.alpha_composite(burst(497,214,(255,214,20,255)))
W1=word('ANIME CHARACTERS',F1,104,W,W,0,K,17,K,10,760);W2=word('SCREAM THIS!',F1,190,W,(255,236,236),0,(205,10,20),22,(222,18,28),18,790)
YB_=L(lambda d,im:d.text((540,790),'やばい',font=J(200),fill=D,stroke_width=12,stroke_fill='white',anchor='mm'))
def intro(t):   # 冒頭：ブルブルふるえる
    am=9*math.exp(-t*1.1)+2.5;r=random.Random(int(t*30));jx,jy=(r.uniform(-am,am),r.uniform(-am,am)) if t>0 else (0,0)
    im=Image.new('RGBA',(1080,1100),(0,0,0,0));im.alpha_composite(BU)
    put(im,W1,540+jx*.5,360+jy*.5,-3);put(im,W2,540+jx,503+jy,-3+jx*.12);im.alpha_composite(YB_);return im
OV=[(CD,CD+1,L(q(3))),(CD+1,CD+2,L(q(2))),(CD+2,ANS,L(q(1))),(ANS,EX,L(a)),(OC,OC+1.72,L(oc(0))),(OC+1.72,EN,L(oc(1))),(EN,99,L(oc(2)))]
KA=[L(ex(k)) for k in range(11)]
E0=EX+.05;KT=[E0+x for x in(.0,.14,.28,.42,.55)]+[E0+.62]+[E0+x for x in(.93,1.05,1.17)]+[E0+1.25]
pop=lambda a,amp,tau=.08: amp*math.exp(-a/tau)*math.cos(a*22) if 0<=a<.6 else 0
def frame0(t):
    if t<CD:
        r=random.Random(int(t*30)+99);am=5*math.exp(-t*1.5) if t>0 else 0;b=cam(B1,1.03+.012*math.sin(t*9)*(t>0),r.uniform(-am,am),r.uniform(-am,am));l=intro(t);z=1+(pop(t-1.85,.05) if t>1.8 else 0)
    elif t<OC: b=cam(B1,1.02+.035*(t-CD)/(OC-CD)+pop(t-ANS,.03),0,3*math.sin(t*5));z=1
    else:
        u=t-OC;s=6 if u<1.72 else 4;b=cam(B2,1.02+.03*u/4+pop(u,.05)+pop(u-1.72,.05),s*math.sin(t*38)*math.exp(-(u%1.72)*1.6),0);z=1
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
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/y/'+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
if __name__=='__main__':
    jp=seg('yabai_a.wav',[(3.13,3.6,0)])
    en=seg('save_kanjii.wav',[(.72,1.5,.08),(1.88,3.45,0)],1.25) if IG else seg('again_kanjii.wav',[(0,.69,.1),(1.2,2.04,0)],1.05)
    V=[(.02,seg('y0.wav',[(.47,2.29,.02),(2.62,3.36,0)],1.42)),(1.85,jp),(2.4,seg('y1.wav',[(.23,1.19,0)])),(ANS+.05,seg('yabai_a.wav',[(0,1.3,.1),(1.5,2.72,0)],1.12)),(E0,seg('yabai_e.wav',[(.12,.85,.2),(1.4,1.86,0)])),(OC+.05,seg('yabai_ochi.wav',[(.95,2.66,0)],1.04)),(OC+1.74,jp),(EN+.03,en)]
    mix=np.zeros(int(END*SR)+SR,np.float32);last=0
    for t,x in V: print(round(t,2),round(t+len(x)/SR,2),'重なり!' if t<last-.03 else '');i=int(t*SR);mix[i:i+len(x)]+=x;last=t+len(x)/SR
    assert last<END-.03
    def tone(f,d,v,fade=False):
        t=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*f*t)*v/8;return (x*np.clip(1-(t-.05)/.3,0,1) if fade else x).astype(np.float32)
    for t,x in [(CD,tone(1050,.07,.35)),(CD+1,tone(1050,.07,.35)),(CD+2,tone(1050,.07,.35)),(ANS,tone(1568,.35,.4,True))]: i=int(t*SR);mix[i:i+len(x)]+=x
    if not IG:
        b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
        b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
    mix=np.clip(mix[:int(END*SR)],-.97,.97);w=wave.open('/tmp/y/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/tmp/y/mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(round(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
