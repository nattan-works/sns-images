# かんじい「お茶のいれ方」：パワーワード → お茶 → 手順3つ（カラオケ）→ オチ → 最初に戻る（2026-12-27）
# 使い方: python3 ocha_make.py out.mp4 [ig] ／ still 秒 out.png
import sys,os,math,subprocess,wave,json
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/';R0=H+'../../../';IG='ig' in sys.argv
FD=H+'../../v4-konbini-food/fonts/'
LG=lambda s:ImageFont.truetype(FD+'luckiest-guy.ttf',s)
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
N=(18,38,84);Y=(255,214,40);RD=(214,38,34);BK=(24,20,28);W=(255,255,255)
RV,S1,S2,S3,OC,EN=2.4,4.5,6.2,7.95,9.75,12.4;END=15.3 if IG else 14.4
def cuts(fn):
    b=cv2.imread(H+fn);bi=b.astype(np.int16)
    fg=((bi[:,:,0]-np.maximum(bi[:,:,1],bi[:,:,2]))<70).astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(fg);out=[]
    for i in sorted([i for i in range(1,n) if st[i][4]>60000],key=lambda i:st[i][0]):
        x,y,w,h,_=st[i];p=30;s=np.s_[max(0,y-p):y+h+p,max(0,x-p):x+w+p];m=(lab[s]==i).astype(np.uint8)*255;c=b[s].copy()
        e=cv2.erode(m,np.ones((3,3),np.uint8));lim=np.maximum(c[:,:,1],c[:,:,2]);c[:,:,0]=np.minimum(c[:,:,0],np.clip(lim.astype(int)+12,0,255).astype(np.uint8))
        o=cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))),(3,3),0);a=cv2.GaussianBlur(e,(3,3),0)[:,:,None]/255.
        out.append(np.dstack([(c*a+255*(1-a)).astype(np.uint8)[:,:,::-1],o]))
    return out
G,K,R=cuts('ch2.png');KP,_,KD=cuts('ch3.png');GO,KO,RO=cuts('ch4.png')
h,w=KP.shape[:2];r=KP[int(h*.8):int(h*.93),int(w*.45):int(w*.65),:3];hv=cv2.cvtColor(r.copy(),cv2.COLOR_RGB2HSV);m=(hv[:,:,0]>4)&(hv[:,:,0]<24)&(hv[:,:,1]>140);hv[:,:,0][m]=1;hv[:,:,2][m]=np.minimum(hv[:,:,2][m],222);r[:]=cv2.cvtColor(hv,cv2.COLOR_HSV2RGB)
def ch(a,HH):
    s=Image.fromarray(a);return s.resize((round(s.width*HH/s.height),HH),Image.LANCZOS)
g1,k1,r1=ch(G,300),ch(K,520),ch(R,370);gs=ch(G,400);kp=ch(KP,560);g3,k3,r3=ch(G,290),ch(KD,440),ch(R,390);go,ko,ro=ch(GO,310),ch(KO,500),ch(RO,400)
B={k:Image.open(H+f).convert('RGB').resize((1080,1920),Image.LANCZOS) for k,f in dict(a='bg.png',s1='p1.png',s3='p4.png',o='p5.png').items()}
B={k:np.array(v) for k,v in B.items()}
def cam(b,z=1,dx=0,dy=0): return Image.fromarray(cv2.warpAffine(b,np.float32([[z,0,540-540*z+dx],[0,z,1300-1300*z+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)) if (z,dx,dy)!=(1,0,0) else Image.fromarray(b.copy())
def put(im,s,cx,by): im.paste(s,(round(cx-s.width/2),round(by-s.height)),s)
def cen(im,s,cx,cy,z=1,rot=0):
    if z!=1: s=s.resize((max(1,round(s.width*z)),max(1,round(s.height*z))),Image.BILINEAR)
    if rot: s=s.rotate(rot,Image.BICUBIC,expand=True)
    im.paste(s,(round(cx-s.width/2),round(cy-s.height/2)),s)
ease=lambda x:1-(1-min(1,max(0,x)))**3
pop=lambda u,a: a*math.sin(math.pi*u/.22) if 0<u<.22 else 0
hop=lambda u,a=22: abs(math.sin(u*math.pi*2.2))*a*max(0,1-u/1.4) if u>0 else 0
def label(t,f,c,sw,sc):
    d=ImageDraw.Draw(Image.new('L',(1,1)));x0,y0,x1,y1=d.textbbox((0,0),t,font=f,stroke_width=sw)
    im=Image.new('RGBA',(math.ceil(x1-x0)+12,math.ceil(y1-y0)+12));ImageDraw.Draw(im).text((6-x0,6-y0),t,font=f,fill=c,stroke_width=sw,stroke_fill=sc);return im
def fit(t,mx,s):
    while LG(s).getlength(t)>mx: s-=2
    return LG(s)
HK1=label('WAIT... IS THIS',fit('WAIT... IS THIS',860,170),W,15,BK);HK2=label('A SINK?!',LG(228),Y,17,BK)
OCHA=label('お茶',J(170),N,14,W);NOPE=label("NOPE! IT'S FOR",fit("NOPE! IT'S FOR",860,150),W,14,BK);OC2=label('お茶',J(270),RD,18,W);TEA=label('ocha = tea',P(84),N,12,W)
HOT=Image.new('RGBA',(560,96));_d=ImageDraw.Draw(HOT);_d.rounded_rectangle((3,3,556,92),44,fill=RD,outline='white',width=6);_d.text((280,47),"Careful, it's HOT!",font=P(50),fill='white',anchor='mm')
FREE=Image.new('RGBA',(620,104));_d=ImageDraw.Draw(FREE);_d.rounded_rectangle((3,3,616,100),48,fill=(20,130,70),outline='white',width=6);_d.text((310,51),"And the tea is FREE!",font=P(50),fill='white',anchor='mm')
ST={1:label('ADD TEA POWDER',fit('ADD TEA POWDER',880,150),Y,14,BK),2:label('PUSH THE CUP!',fit('PUSH THE CUP!',880,150),Y,14,BK),3:label('ENJOY!',LG(165),Y,14,BK)}
AH=label('AHH...',LG(190),W,16,BK);IR=label('BEST BATH EVER!',fit('BEST BATH EVER!',900,170),Y,16,BK)
def kar(im,parts,t0,t,en=None):  # parts: 文字, ふりがな, 声の始まり（秒）
    d=ImageDraw.Draw(im);f=J(96);rf=J(38,'Bold');W_=sum(d.textlength(c,font=f) for c,_,_ in parts);x=540-W_/2
    d.rounded_rectangle((540-W_/2-44,612,540+W_/2+44,812),34,fill='white',outline=N,width=6)
    for c,r,s in parts:
        wd=d.textlength(c,font=f);on=t>=t0+s;y=-12*math.sin(math.pi*min(1,(t-t0-s)/.2)) if on else 0;col=RD if on else N
        d.text((x,742+y),c,font=f,fill=col,anchor='lm')
        if r: d.text((x+wd/2,664+y),r,font=rf,fill=col,anchor='mm')
        x+=wd
def num(im,n,u):
    s=Image.new('RGBA',(160,160));d=ImageDraw.Draw(s);d.ellipse((8,8,152,152),fill=RD,outline='white',width=9);d.text((80,84),str(n),font=LG(100),fill='white',anchor='mm');cen(im,s,540,335,1+pop(u,.25))
V1,V2,V3=S1+.25,S2+.2,S3+.15
A1=[('粉','こな',.05),('茶','ちゃ',.27),('を','',.42),('入','い',.54),('れ','',.62),('ま','',.72),('す','',.85)]
A2=[('お','',.05),('湯','ゆ',.12),('を','',.25),('入','い',.39),('れ','',.48),('ま','',.57),('す','',.7)]
A3=[('い','',.05),('た','',.15),('だ','',.26),('き','',.40),('ま','',.49),('す','',.63)]
def frame0(t):
    if t<RV:
        im=cam(B['a']);q=1 if t<.5 or 1.55<t<2.05 else 0  # 文字がふるえる
        cen(im,HK1,540+q*7*math.sin(t*70),400);cen(im,HK2,540-q*9*math.sin(t*64),585,1+pop(t-1.55,.12));cen(im,OCHA,540,800)
        put(im,k1,265,1700);put(im,g1,560,1880);put(im,r1,875,1890)
    elif t<S1:
        u=t-RV;v=t-(RV+1.3);im=cam(B['a'],1+.06*ease(u/.5));cen(im,NOPE,540,350,1+pop(u,.2))
        if v>-.08:
            cen(im,OC2,540,575,.5+.5*ease((v+.08)/.16)+pop(v-.08,.1));cen(im,TEA,540,775)
        put(im,k1,265,1700-hop(v));put(im,g1,560,1880-hop(v-.08));put(im,r1,875,1890-hop(v-.16))
    elif t<S2:
        u=t-S1;im=cam(B['s1']);num(im,1,u);cen(im,ST[1],540,500);kar(im,A1,V1,t);put(im,gs,270-420*(1-ease(u/.3)),1800-6*abs(math.sin(u*7)))
    elif t<S3:
        u=t-S2;im=cam(B['a']);num(im,2,u);cen(im,ST[2],540,500);kar(im,A2,V2,t);x=math.sin(math.pi*min(1,max(0,(u-.25)/.35)))
        put(im,kp,300-70*(1-ease(u/.25))+14*x,1690);cen(im,HOT,540,888,1+pop(u-1.0,.18))
    elif t<OC:
        u=t-S3;im=cam(B['s3']);num(im,3,u);cen(im,ST[3],540,500);kar(im,A3,V3,t);put(im,g3,170,1860-hop(u-.1));put(im,k3,540,1880-hop(u));put(im,r3,905,1865-hop(u-.2))
        if u>.55: cen(im,FREE,540,892,.6+.4*ease((u-.55)/.12)+pop(u-.67,.12))
    else:
        u=t-OC;v=t-(OC+1.1);sh=22*math.exp(-v/.16)*math.sin(v*62) if 0<=v else 0;im=cam(B['o'],1,sh)
        put(im,ko,605+sh,1715-520*(1-ease(u/.28))*0-(1-ease(u/.28))*300)
        put(im,go,170,1850-hop(u-.3,14));put(im,ro,925,1860-hop(u-.4,14))
        if t<EN:
            if v<-.05: cen(im,AH,540,470,1+.03*math.sin(u*6))
            else: cen(im,AH,540,380);cen(im,IR,540,590,1+.35*max(0,1-(v+.05)/.12)+pop(v-.08,.08))
        else:
            z=t-EN;cen(im,IR,540,330,.8);d=ImageDraw.Draw(im);d.rounded_rectangle((130,440,950,690),34,fill='white',outline=N,width=6);d.text((540,512),"Didn't get it?",font=P(58),fill=N,anchor='mm')
            L=label('Save & try again!' if IG else 'Watch it again!',P(76),RD,0,W);cen(im,L,540,610,1+.04*math.sin(z*9))
    return im
def frame(t):
    x=min(1,max(0,(t-(END-.3))/.22));f=frame0(t);return Image.blend(f,frame0(0),x) if x>0 else f
SR=44100;VD=H+'voice/'
def seg(f,parts,tempo=1.0,db=-18):
    n=len(parts);fl=f'[0:a]asplit={n}'+''.join(f'[i{i}]' for i in range(n))+';'+';'.join(f'[i{i}]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03,apad=pad_dur={g}[s{i}]' for i,(x,y,g) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VD+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
if __name__=='__main__':
    if sys.argv[1]=='still': frame(float(sys.argv[2])).save(sys.argv[3]);sys.exit()
    o=.025 # mp3 の頭のずれ
    en=seg('save_kanjii.wav',[(.72,1.5,.08),(1.88,3.5,0)],1.1) if IG else seg('again_kanjii.wav',[(0,.69,.1),(1.2,2.05,0)])
    V=[(.05,seg('q.wav',[(.4,1.16,.1),(1.97,2.84,.02),(3.04,3.92,0)],1.15)),(RV+.05,seg('a.wav',[(.47,.85,.06),(1.25,2.0,0)])),(RV+1.3,seg('ocha_ja.mp3',[(o,.565+o,0)])),
       (V1,seg('ocha_ja.mp3',[(1.565+o,2.696+o,0)])),(V2,seg('ocha_ja.mp3',[(3.696+o,4.699+o,0)])),(V3,seg('ocha_ja.mp3',[(5.699+o,6.637+o,0)])),
       (OC+.12,seg('ochi_bath.wav',[(.45,1.42,0)])),(OC+1.1,seg('ochi_bath.wav',[(2.1,3.82,0)],1.12)),(EN+.05,en)]
    mix=np.zeros(int(END*SR)+SR,np.float32);last=0
    for t,x in V: print(round(t,2),round(t+len(x)/SR,2),'重なり!' if t<last-.03 else '');i=int(t*SR);mix[i:i+len(x)]+=x;last=t+len(x)/SR
    assert last<END-.03
    def tone(f,d,v):
        t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)*v/8*np.clip(1-(t-.05)/.3,0,1)).astype(np.float32)
    for t in (RV+1.22,): x=tone(1568,.35,.4);i=int(t*SR);mix[i:i+len(x)]+=x
    if not IG:
        bgm=R0+'scripts/bgm/'+next(x['曲'] for x in json.load(open(R0+'scripts/bgm/used_kanjii.json')) if x['日']=='2027-01-08')
        b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',bgm,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
        b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
    mix=np.clip(mix[:int(END*SR)],-.97,.97);wv=f'/tmp/ocha_mix_{int(IG)}.wav';w=wave.open(wv,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',wv,'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(round(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
