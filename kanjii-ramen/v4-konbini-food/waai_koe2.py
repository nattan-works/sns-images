# わーい！と両手を上げてたまごサンドを持ち上げるかんじい（ためし・BGMだけ）
import re,sys,math,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
s=open('/tmp/motsu.py').read();exec(s[:s.index('cx,top=')])
R='/home/claude/sns-images/kanjii-ramen/'
# --- 背景から前のかんじいを消す
UP2=20;a=cv2.cvtColor(np.array(H.resize((1086,1920),Image.LANCZOS).crop((3,0,1083,1920))),cv2.COLOR_RGB2BGR)
k=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(k,[np.int32([(330,1180),(318,1150),(375,1085),(480,1060),(470,960),(650,960),(655,1050),(745,1080),(760,1170),(750,1300),(712,1400),(728,1530),(690,1560),(690,1632),(370,1632),(365,1560),(328,1530),(340,1440),(345,1400),(326,1300)])],255)
for c in ([(205,1150),(300,1150),(312,1235),(215,1225)],[(765,1190),(855,1185),(858,1265),(775,1268)]): cv2.fillPoly(k,[np.int32(c)],255)
k=cv2.dilate(k,np.ones((17,17),np.uint8))
prot=np.zeros_like(k);cv2.fillPoly(prot,[np.int32([(0,1400),(40,1260),(110,1205),(170,1196),(245,1212),(300,1262),(322,1330),(322,1420),(300,1500),(280,1620),(0,1620)])],255);cv2.fillPoly(prot,[np.int32([(1080,1070),(960,1070),(905,1180),(850,1262),(790,1290),(762,1360),(757,1395),(712,1396),(722,1440),(770,1460),(790,1640),(1080,1640)])],255);k[prot>0]=0
k2=np.zeros_like(k);cv2.fillPoly(k2,[np.int32([(752,1170),(870,1165),(866,1290),(752,1290)])],255);k2[prot>0]=0
org0=a.copy();a=cv2.inpaint(a,k,9,cv2.INPAINT_TELEA);b=cv2.GaussianBlur(a,(0,0),9);kk=cv2.GaussianBlur(k,(0,0),3)[...,None]/255;a=(a*(1-kk)+b*kk).astype(np.uint8)
src=np.roll(org0,(115,0),(0,1));w2=cv2.GaussianBlur(k2,(0,0),2)[...,None]/255;w2[prot>0]=0;a=(a*(1-w2)+src*w2).astype(np.uint8)
bg=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB));BG=Image.new('RGB',(1080,1920));BG.paste(bg.crop((0,UP2,1080,1700)),(0,0));BG.paste(bg.crop((0,1700,1080,1920)).resize((1080,220+UP2)),(0,1700-UP2))
d=ImageDraw.Draw(BG);sh=Image.new('L',BG.size,0);ImageDraw.Draw(sh).ellipse((330,1565,760,1620),fill=120);BG.paste((95,100,115),(0,0),sh.filter(ImageFilter.GaussianBlur(3)))
BG=BG.point([min(255,round(255*(i/255)**.95)) for i in range(256)]*3)
# --- かんじい（k座標：横1000）
K=Image.open(R+'character-v2/kanjii_v2_cut.png').convert('RGBA');K=K.crop(K.getbbox());q=1.533
m=Image.new('L',K.size,0);poly=[(115,-5),(985,-5),(976,240),(962,370),(935,490),(900,590),(850,680),(780,755),(728,792),(726,850),(700,868),(690,935),(752,950),(765,1005),(740,1021),(600,1021),(590,1002),(500,1002),(490,1021),(345,1021),(328,1000),(350,940),(403,935),(405,868),(355,850),(355,790),(290,740),(225,660),(185,580),(150,470),(128,370),(118,240)]
ImageDraw.Draw(m).polygon([(x*q,y*q) for x,y in poly],fill=255)
al=np.minimum(np.array(K.split()[3]),np.array(m.filter(ImageFilter.GaussianBlur(1))));al[int(975*q):int(1021*q),int(498*q):int(592*q)]=0;al[int(998*q):,:int(334*q)]=0;al[int(998*q):,int(754*q):]=0
K.putalpha(Image.fromarray(al))
S=2;OX,OY=120,560;C=Image.new('RGBA',(1240*S,1600*S),(0,0,0,0))
d=ImageDraw.Draw(C);pt=lambda x,y:((x+OX)*S,(y+OY)*S)
def bez(P,n=60): 
    t=np.linspace(0,1,n)[:,None];P=np.array(P,float);return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
def arm(P):
    c=bez(P)
    for w,col,off in[(92,(112,22,14),0),(80,(222,38,24),0),(14,(250,120,100),-18)]:
        rr=range(len(c)) if w>20 else range(14,46)
        for i in rr:
            x,y=pt(*(c[i]+[off,0]));r=w*S/2;d.ellipse((x-r,y-r,x+r,y+r),fill=col)
arm([(200,560),(20,480),(20,220),(140,20)]);arm([(890,560),(1070,480),(1070,220),(950,20)])
kr=K.resize((1000*S,round(K.height/K.width*1000)*S),Image.LANCZOS);C.alpha_composite(kr,(OX*S,OY*S));d=ImageDraw.Draw(C)
# 開いた口
M=Image.new('RGBA',C.size,(0,0,0,0));e=ImageDraw.Draw(M);mp=np.vstack([bez([(478,556),(515,585),(590,585),(627,556)]),bez([(627,556),(622,720),(484,720),(478,556)])])
mk=Image.new('L',C.size,0);ImageDraw.Draw(mk).polygon([pt(x,y) for x,y in mp],fill=255)
In=Image.new('RGBA',C.size,(122,16,16,255));ImageDraw.Draw(In).ellipse((*pt(495,628),*pt(612,740)),fill=(244,112,118,255));C.paste(In,(0,0),mk)
d.line([pt(x,y) for x,y in mp]+[pt(*mp[0])],fill=(70,14,10),width=6*S,joint='curve')
# たまごサンド＋手
PWk=690;p=pk.resize((PWk*S,int(pk.height*PWk/pk.width)*S),Image.LANCZOS)
pb=12;PK=Image.new('RGBA',C.size,(0,0,0,0))
K0=Image.open(R+'character-v2/kanjii_v2_cut.png').convert('RGBA');K0=K0.crop(K0.getbbox());hm=Image.new('L',K0.size,0)
ImageDraw.Draw(hm).polygon([(x*q,y*q) for x,y in [(0,480),(0,430),(40,412),(110,412),(146,450),(142,500),(132,520),(137,540),(120,566),(82,582),(58,572),(52,558),(20,535)]],fill=255)
K0.putalpha(Image.fromarray(np.minimum(np.array(K0.split()[3]),np.array(hm))));hand=K0.crop((0,int(410*q),int(150*q),int(584*q)));hand=hand.resize((172*S,200*S),Image.LANCZOS)
HA1=hand.transpose(Image.FLIP_LEFT_RIGHT).rotate(-14,Image.BICUBIC,expand=True)
# 上半分（サンド）だけ別の層にして、はねられるように
HL=Image.new('RGBA',C.size,(0,0,0,0));HL.alpha_composite(HA1,tuple(int(v) for v in pt(50,-150)));HL.alpha_composite(HA1.transpose(Image.FLIP_LEFT_RIGHT),tuple(int(v) for v in pt(1040-HA1.width/S,-150)))
Z=.5
def dn(im): return im.resize((int(im.width*Z/S),int(im.height*Z/S)),Image.LANCZOS)
B_,H_=dn(C),dn(HL);PW_=int(PWk*Z);P_=pk.resize((PW_*2,int(pk.height*PW_*2/pk.width)),Image.LANCZOS)
BX,BY=540-int((545+OX)*Z),1090-int(OY*Z)
def scene(s=1.0,dy=0,rot=0,sp=None):
    o=BG.copy()
    if sp is not None: o.paste(sp,(0,0),sp)
    o.paste(B_,(BX,BY+int(dy)),B_)
    p=P_.resize((int(PW_*s),int(P_.height*PW_*s/P_.width)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True)
    x=540-p.width//2;y=1090+int(dy)+4-p.height
    sd=p.split()[3].point(lambda v:v*70//255).filter(ImageFilter.GaussianBlur(9));o.paste((70,60,60),(x+7,y+9),sd)
    o.paste(p,(x,y),p);o.paste(H_,(BX,BY+int(dy)),H_);return o
exec(s[s.index('FX=lambda'):s.index('cx,top=')]);exec(s[s.index('def L(f)'):s.index('def l1')])
def tag(d,t,f,y,hh): 
    w=d.textlength(t,font=f)+60;d.rounded_rectangle((540-w/2,y-hh,540+w/2,y+hh),20,fill=Y,outline=D,width=5);d.text((540,y),t,font=f,fill=D,anchor='mm')
def l1(d): tag(d,'Tourists',FX(94),312,58);tag(d,'LOVE this!',FX(140),460,82)
def l2(n):
    def f(d):
        tag(d,'Tourists go CRAZY for this!',FX(50),290,38);tx(d,395,"What's this in",FX(76));tx(d,500,'JAPANESE?',FX(120),(205,30,30))
        d.ellipse((775,615,1005,845),fill=N,outline='white',width=12);d.text((890,730),str(n),font=FX(160),fill='white',anchor='mm')
    return f
def l3(d):
    tx(d,335,'たまごサンド',J(164));tx(d,465,'tamago sando',FX(80),N)
    d.rounded_rectangle((120,522,960,596),37,fill='white');d.text((540,558),'tamago = egg  /  sando = sandwich',font=FX(41),fill=D,anchor='mm')
IG='ig' in sys.argv
def l4(d): tag(d,'Tourists go CRAZY for this!',FX(50),290,38);tx(d,405,'Tried it yet?',FX(124),(205,30,30));tx(d,520,("Didn't get it? Save & try again!" if IG else "Didn't get it? Watch it again!"),FX(52),N)
IG='ig' in sys.argv
LS=[(0,1.6,None),(1.6,2.6,L(l2(3))),(2.6,3.6,L(l2(2))),(3.6,4.6,L(l2(1))),(4.6,7.05,L(l3)),(7.05,11,L(l4))]
exec(s[s.index('def paste'):s.index('def frame')])
def frame0(t):
    pop=lambda a,amp,tau=.09: amp*math.exp(-a/tau)*math.cos(a*22) if 0<=a<.6 else 0
    j=lambda a:-38*abs(math.sin(a*math.pi/.45))*math.exp(-a*1.1) if a>=0 else 0  # わーい！のジャンプ
    dy=j(t) if t<4.6 else j(t-4.6);o=scene(1+pop(t-4.6,.08),dy,2.2*math.sin(t*5),SP[int(t*10)%3] if t<LS[0][1] else None)
    if t<LS[0][1]:
        q=o.convert('RGBA');put(q,TOP,540,292,4,1+.4*pop(t-.06,.16,.12));put(q,BIG,540,470,4,1+pop(t,.16,.13)+.012*math.sin(t*18));return q.convert('RGB')
    for a,b,l in LS:
        if a<=t<b: paste(o,l,1+pop(t-a,.0 if a==0 else .14,.07))
    return o
_IG=IG;exec(open('/tmp/moji.py').read());IG=_IG
import numpy as np
TOP=word('TOURISTS GO',F2,140,W,(235,235,235),0,K,20,K,12);BIG=word('CRAZY!',F2,300,YT,(255,120,0),0,K,24,R,22,980)
def lines(seed):
    ry=speed((1080,1920),540,430,seed);yy=np.clip(1-(np.arange(1920)-560)/300,0,1)[:,None];ry.putalpha(Image.fromarray((np.array(ry.split()[3])*yy).astype('uint8')));return ry
SP=[lines(3),lines(8),lines(15)]
END=9.9 if 'ig' in sys.argv else 9.6
def frame(t):
    f=frame0(t);x=min(1,max(0,(t-(END-.4))/.3))  # 最後の0.4秒で最初の画面へ戻る
    return Image.blend(f,frame0(0),x) if x>0 else f
if __name__=='__main__':
    sh=Image.new('RGB',(2160,960));[sh.paste(frame(t).resize((540,960),Image.LANCZOS),(i*540,0)) for i,t in enumerate([.0,1.7,5.5,8.0])];sh.save('waai_sheet.png');frame(.0).save('waai_1.png')
    import wave
    SR=44100
    def seg(f,parts,tempo=1.0,db=-18):
        n=len(parts);fl=';'.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-.03:.3f}:d=0.03[s{i}]' for i,(x,y) in enumerate(parts))+';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
        r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/v/'+f,'-filter_complex',fl,'-map','[o]','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
        act=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((act**2).mean()))
    jp=seg('tama.mp3',[(0,.98)]);end=seg('4.wav',[(.46,1.05),(1.72,3.13)],1.08) if IG else seg('3.wav',[(.44,1.06),(2.48,3.58)],1.08)
    V=[(0.02,seg('5.wav',[(.41,1.17),(1.35,2.78)],1.33)),(1.68,seg('1.wav',[(2.78,3.85)],1.0)),(4.65,jp),(5.85,jp),(7.15,seg('2.wav',[(0,.62)])),(7.82,end)]
    mix=np.zeros(int(END*SR)+SR,np.float32);last=0
    for t,x in V:
        assert t>=last-.02,(t,last);i=int(t*SR);mix[i:i+len(x)]+=x;last=t+len(x)/SR;print(round(t,2),round(last,2))
    assert last<END-.05,last
    # 3・2・1のピッ、答えのピーン（build_min.py と同じ音）
    def tone(f,d,v,fade=False):
        t=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*f*t)*v/8
        return (x*np.clip(1-(t-.05)/.3,0,1) if fade else x).astype(np.float32)
    for t,x in [(1.6,tone(1050,.07,.35)),(2.6,tone(1050,.07,.35)),(3.6,tone(1050,.07,.35)),(4.6,tone(1568,.35,.4,True))]:
        i=int(t*SR);mix[i:i+len(x)]+=x
    if not IG:
        b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i','/home/claude/sns-images/scripts/bgm/bgm_kanjii.wav','-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
        b=b[:int(END*SR)];b*=10**(-33/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
    mix=np.clip(mix[:int(END*SR)],-.97,.97);w=wave.open('/tmp/v/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
    out=sys.argv[1]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/tmp/v/mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(round(END*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()
