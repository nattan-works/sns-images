# 1/4 お年玉の動画。python3 douga.py 出力.mp4 [ig]（ig=曲なし） / python3 douga.py -s 0,1.5（見本の画面だけ）
# 冒頭は「CASH!」まで。「...IT WASN'T FOR ME.」は名前が分かったあと（CWの場面）。前の版は douga_a.py
# 英語の声は voice/en_1.wav〜en_4.wav があれば入る（1:冒頭 2:名前 3:お年玉の意味 4:おち）
import sys,os,subprocess,wave,math,json
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/';V=H+'voice/';SR=44100;IG='ig' in sys.argv;T='/tmp/oto/';os.makedirs(T,exist_ok=True)
BGM=H+'../../scripts/bgm/'+next(x['曲'] for x in json.load(open(H+'../../scripts/bgm/used_kanjii.json')) if x['日']=='2027-01-04')
LG=H+'LG.ttf';CJ='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
K=(28,18,24,255);W=(255,255,255,255);R=(214,20,34,255);Y=(255,214,30,255);O=(232,104,0,255);B=(34,58,110,255);G=(24,108,200,255)
YJ=H+'Yuji.ttf';JF=lambda n:ImageFont.truetype(CJ,n);EF=lambda n:ImageFont.truetype(LG,n)
# --- 元の絵（2304幅のまま使う）。袋と札の名前は、AIに描かせずここで書く ---
def load(f): return Image.open(H+'e/'+f).convert('RGB').resize((2304,4096),Image.LANCZOS)
def tate(im,t,cx,y0,n,step,rot):                      # たて書き。座標は1080の画面で
    k=2304/1080;l=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(l);y=y0
    for c in t:
        sm=c in 'ゃゅょ';d.text(((cx+(n*.14 if sm else 0))*k,y*k),c,font=ImageFont.truetype(YJ,int(n*k*(.78 if sm else 1))),fill=(30,24,28,255),stroke_width=max(1,int(n*k*.018)),stroke_fill=(30,24,28,255),anchor='mm');y+=step*(.8 if sm else 1)
    l=l.rotate(rot,Image.BICUBIC,center=(cx*k,(y0+y)/2*k));im.paste(l,(0,0),l);return im
A1=np.array(load('0104_top_kotatsu.png'));A2=np.array(tate(load('0104_namae.png'),'れんげちゃんへ',549,874,39,31,-2.5));A4=np.array(load('0104_arigato.png'));A5=np.array(tate(load('0104_ochi.png'),'かんじいへ',438.5,1129,13.5,10.6,1))
def kesu(im,x0,y0,x1,y1,aka=True):                      # 小さな描きまちがいを消す（1080の座標）
    k=2304/1080;a,b,c,d=[int(v*k) for v in(x0,y0,x1,y1)];p=im[b:d,a:c].copy();h=cv2.cvtColor(p,cv2.COLOR_RGB2HSV);m=(((h[...,0]<8)|(h[...,0]>168))&(h[...,1]>(120 if aka else 40))).astype(np.uint8)*255
    im[b:d,a:c]=cv2.inpaint(p,cv2.dilate(m,np.ones((9,9))),7,cv2.INPAINT_TELEA)
kesu(A5,345,1080,413,1135);kesu(A5,500,1080,550,1128);kesu(A4,735,1630,800,1700,False)
def ue(im,h=520):                                     # 上にぼかした壁を足す（顔を下げて文字の場所を空ける）
    e=np.ones((h+260,im.shape[1],3))*im[:60,:700].mean((0,1));o=cv2.copyMakeBorder(im,h,0,0,0,cv2.BORDER_REPLICATE);m=np.clip((h+230-np.arange(h+260))/230,0,1)[:,None,None];o[:h+260]=(o[:h+260]*(1-m)+e*m).astype(np.uint8);return o
A2u=ue(A2)
def cam(im,z,cx,cy,dy=0,up=0):                             # cx,cy（1080の画面）が動かない拡大。dy=下へずらす
    k=2304/1080;M=np.float32([[z/k,0,cx-cx*z],[0,z/k,cy-cy*z+dy-up*z/k]]);return cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_AREA if z<k else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# --- 文字の板 ---
def new(): return Image.new('RGBA',(1080,1920),(0,0,0,0))
def word(o,t,w,fill,ring,outer,a,cy,cx=540):
    S=3;f=EF(300);b=f.getbbox(t);f=EF(int(300*w*S/(b[2]-b[0])));b=f.getbbox(t);p=60*S
    im=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p),(0,0,0,0));d=ImageDraw.Draw(im);x,y=p-b[0],p-b[1]
    for dy in(6*S,0):d.text((x,y+dy),t,font=f,fill=outer,stroke_width=20*S,stroke_fill=outer)
    d.text((x,y),t,font=f,fill=ring,stroke_width=9*S,stroke_fill=ring);d.text((x,y),t,font=f,fill=fill)
    im=im.rotate(a,Image.BICUBIC,expand=True);im=im.resize((im.width//S,im.height//S),Image.LANCZOS);o.alpha_composite(im,(cx-im.width//2,cy-im.height//2));return o
def arr(o):
    a=np.array(o);ys,xs=np.nonzero(a[...,3]);return a,((xs.min()+xs.max())/2,(ys.min()+ys.max())/2)
def midashi(a,b,c=None):
    o=new()
    if c:word(o,a,740,W,R,K,2,336);word(o,b,530,Y,K,W,2,457);word(o,c,690,W,K,K,2,576)
    else:word(o,a,800,W,R,K,2,350);word(o,b,640,Y,K,W,2,505)
    return arr(o)
def kara(t,k,ro,en,y0,n,furi=()):                      # カラオケ。k文字目まで色がつく
    o=new();d=ImageDraw.Draw(o);f=JF(n);w=d.textlength(t,font=f);h=(50 if furi else 14)+n+66+74+34
    d.rounded_rectangle((70,y0,1010,y0+h),36,fill=W,outline=K,width=7);x=540-w/2;y=y0+(50 if furi else 14)+n*.62
    for i,c in enumerate(t):
        q=O if i<k else K;cw=d.textlength(c,font=f);d.text((x,y),c,font=f,fill=q,anchor='lm')
        for a,b_,s in furi:
            if a==i:d.text((x+(b_*cw)/2,y-n*.5-20),s,font=JF(36),fill=q,anchor='mm')
        x+=cw
    y+=n*.5+48;d.text((540,y),ro,font=JF(46),fill=(110,100,110,255),anchor='mm');d.text((540,y+68),en,font=EF(56 if len(en)<29 else 50),fill=B,anchor='mm');return arr(o)
L1=midashi('GRANDMA GAVE ME','CASH!');L5=midashi('GRANDMA GAVE ME','FRUIT!','...IT WAS FOR ME!')
L2=arr(word(new(),'WAIT... A NAME?!',780,W,G,K,-2,366))
F_=[(1,2,'としだま')]
KN=[kara('れんげちゃんへ',k,'Renge-chan e','= TO RENGE!',272,104) for k in range(8)]
KO=[kara('お年玉',k,'otoshidama',"= NEW YEAR'S MONEY FOR KIDS!",272,150,F_) for k in range(4)]
KA=[kara('お年玉、ありがとう！',k,'Otoshidama, arigatou!',"THANK YOU FOR THE OTOSHIDAMA!",280,88,F_) for k in range(11)]
LW=arr(word(new(),"...IT WASN'T FOR ME.",860,W,K,K,-2,400))
LM=arr(word(new(),'...AND ME?',640,W,G,K,-3,400))
def fuda(t,x,y,x2,y2):                                 # 小さい札と、指す三角
    o=new();d=ImageDraw.Draw(o);f=EF(46);w=d.textlength(t,font=f)/2+26;d.polygon([(x-22,y),(x+22,y),(x2,y2)],fill=R);d.rounded_rectangle((x-w,y-38,x+w,y+38),20,fill=R,outline=W,width=6);d.text((x,y),t,font=f,fill=W,anchor='mm');return arr(o)
LR=fuda("THAT'S ME!",832,612,850,700)
KK=[kara('かんじいへ',k,'Kanjii e','= TO KANJII!',272,120) for k in range(6)]
# --- 時刻 ---
C2,CW,C3,TA,TM,C5,E5,END=2.2,4.9,5.7,7.35,9.25,10.15,11.65,14.0
tN,tO,tA,tK=3.62,5.8,7.48,10.35
qN=[.05,.18,.27,.39,.47,.55,.63];qO=[.05,.13,.34];qA=[.05,.13,.34,.62,1.14,1.21,1.33,1.48,1.61,1.75];qK=[.05,.23,.34,.47,.58]
# --- 音 ---
mix=np.zeros(int((END+2)*SR),np.float32)
def rd(f,db=-18):
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy();a=r[np.abs(r)>.01];return r*(10**(db/20)/np.sqrt((a**2).mean()))
def add(a,x): i=int(max(0,a)*SR);mix[i:i+len(x)]+=x.astype(np.float32)
add(tN,rd(V+'rengechan_e.wav'));add(tO,rd(V+'otoshidama.wav'));add(tA,rd(V+'arigato_renge.wav',-20));add(tA+.03,rd(V+'arigato_guru.wav',-21));add(tK,rd(V+'kanjii_e.wav'))
for i,a in((1,.15),(2,C2+.05),(3,6.54),(4,TM+.08),(5,E5+.1)):
    if os.path.exists(V+f'en_{i}.wav'):add(a,rd(V+f'en_{i}.wav'))
q_=lambda d:np.arange(int(d*SR))/SR
def pon(f=1050,d=.09,v=.11): q=q_(d);return v*np.sin(2*np.pi*f*q)*np.exp(-q/(d*.35))
def suzu(v=.07): q=q_(.9);return v*sum(np.sin(2*np.pi*f*q+p)*np.exp(-q/.22) for f,p in((2210,0),(2790,1),(3560,2)))/1.6
add(.02,suzu(.06));add(C2,pon(520,.2,.16));add(C2+.12,pon(390,.3,.14));add(tN-.12,pon());add(CW,pon(440,.2,.16));add(CW+.16,pon(330,.2,.15));add(CW+.32,pon(262,.4,.15));add(C3+.05,suzu());add(TA,pon(880,.12,.12));add(TM,pon(440,.2,.16));add(TM+.16,pon(330,.35,.15));add(C5+.05,pon(700,.1,.1));[add(E5+.07*k,pon(f,.3,.13)) for k,f in enumerate((1047,1319,1568,2093))]
if not IG:
    b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-i',BGM,'-t',str(END),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()[:int(END*SR)]
    b*=10**(-31/20)/np.sqrt((b**2).mean());f=int(.25*SR);b[-f:]*=np.linspace(1,0,f);mix[:len(b)]+=b
mix=np.clip(mix[:int(END*SR)],-.97,.97)
# --- 動き ---
ease=lambda x:1-(1-min(1,max(0,x)))**3
def pop(u,d=.2): return 0 if u<=0 else ease(u/d)+(.07*math.exp(-(u-d)/.09)*math.cos((u-d)*22) if u>d else 0)
def lay(fr,L,z=1,dx=0,al=1):
    if z<=.02 or al<=0:return fr
    a,(cx,cy)=L
    if abs(z-1)>.002 or dx:a=cv2.warpAffine(a,np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z]]),(1080,1920))
    m=a[...,3:].astype(np.float32)/255*al;return (fr*(1-m)+a[...,:3]*m).astype(np.uint8)
def futari(u):                                         # 子ども2人の顔を左右にならべる
    k=2304/1080;o=np.zeros((1920,1080,3),np.uint8)
    for x,cx,cy,z in((0,146,985,1.9),(540,950,985,2.1)):
        z*=1+.03*ease(u/.3)+.012*u;M=np.float32([[z/k,0,270-cx*z],[0,z/k,1000-cy*z]]);o[:,x:x+540]=cv2.warpAffine(A4,M,(540,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    o[:285,455:534]=o[:285,454:455];o[:285,546:680]=cv2.blur(o[:285,672:688],(15,121))[:,8:9]   # 上のすみに残る帽子と髪の切れはしを、となりの色で消す
    o[:,534:546]=255;p=pop(u-.35)                         # しょんぼりのかんじいを丸で出す（話が止まらないように）
    if p>.02:
        z=1.3*p;c=(540,1500+int(5*math.sin(u*9)));q=int(200*p);M=np.float32([[z/k,0,c[0]-414*z],[0,z/k,c[1]-672*z]]);f=cv2.warpAffine(A4,M,(1080,1920),flags=cv2.INTER_LINEAR)
        m=np.zeros((1920,1080),np.uint8);cv2.circle(o,c,q+13,(28,18,24),-1,cv2.LINE_AA);cv2.circle(o,c,q+8,(255,255,255),-1,cv2.LINE_AA);cv2.circle(m,c,q,255,-1,cv2.LINE_AA);m=m[...,None]/255;o=(o*(1-m)+f*m).astype(np.uint8)
    return o
def frame(t):
    if t<C2:
        fr=cam(A1,1+.02*t,370,840);return lay(fr,L1,1+.012*math.sin(t*8)*(t>.1))
    if t<CW:
        u=t-C2;q=t-tN;z=1+(.10*ease((q+.3)/.4) if q>-.3 else 0)+.012*u;fr=cam(A2u,z,560,1000,130,520)
        if q<-.12:return lay(fr,L2,pop(u+.04),7*math.exp(-u/.2)*math.sin(u*60))
        return lay(lay(fr,KN[sum(q>=x for x in qN)],.75+.25*pop(q+.14)),LR,pop(q-.45))
    if t<C3:                                              # しょんぼり「...IT WASN'T FOR ME.」
        u=t-CW;z=1.22-.07*ease(u/.5);return lay(cam(A4,z,540,1000,150),LW,pop(u+.05))   # 4人とも映す（直前に名のったれんげを消さない）
    if t<C5:                                              # お年玉 → ありがとう → かんじいに寄って「...AND ME?」
        u=t-C3;g=ease((t-TM+.05)/.3);z=1.15+.012*u+.45*g;fr=cam(A4,z,540-340*g,1000-60*g,150+20*g)
        if t<TA-.02:return lay(fr,KO[sum(t-tO>=x for x in qO)],.7+.3*pop(u+.08))
        return lay(futari(t-TA+.02),KA[sum(t-tA>=x for x in qA)],.8+.2*pop(t-TA+.08)) if t<TM-.03 else lay(fr,LM,pop(t-TM+.05))
    if t<E5:
        u=t-C5;q=t-tK;return lay(cam(A5,1.55+.04*u,620,1150,10),KK[sum(q>=x for x in qK)],.7+.3*pop(u+.08))
    u=t-E5;e=ease(u/.4);x=(t-(END-.45))/.15;fr=lay(cam(A5,1.095+.5*(1-e)+.006*u,620-120*e,1150+800*e,10*(1-e)),L5,pop(u+.05)+(.012*math.sin(u*8) if u>.4 else 0))
    return cv2.addWeighted(fr,1-min(1,x),frame(0),min(1,x),0) if x>0 else fr
if '-s' in sys.argv:
    for k in map(float,sys.argv[sys.argv.index('-s')+1].split(',')):Image.fromarray(frame(k)).save(T+f's_{k:05.2f}.png')
    sys.exit()
with wave.open(T+'mix.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',T+'mix.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for i in range(int(END*30)):p.stdin.write(frame(i/30).tobytes())
p.stdin.close();p.wait()
