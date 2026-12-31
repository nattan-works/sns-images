"""曲と効果音（自作。手帳のリールの曲をもとに、効果音を手打ち用に）→ /tmp/oto-minna.wav。楽器の音は FluidR3 GM（MIT）"""
import numpy as np,mido,subprocess,pyloudnorm
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from pedalboard import Pedalboard,Reverb,Compressor,Limiter,HighpassFilter,LowpassFilter,HighShelfFilter,Gain
R=48000;D=11.0;N=int(D*R);rng=np.random.default_rng(7);SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
hz=lambda m:440*2**((m-69)/12)
def inst(prog,notes,pan=64,drum=False,hum=.006):   # notes=(秒,高さ,長さ,強さ)
    ev=[]
    for t,m,l,v in notes:
        t=max(0,t+(rng.uniform(-hum,hum) if t>.02 else 0));v=int(np.clip(v+rng.integers(-5,6),1,127))
        ev+=[(t,1,m,v),(t+l,0,m,0)]
    ev.sort();f=mido.MidiFile(ticks_per_beat=1000);k=mido.MidiTrack();f.tracks.append(k);c=9 if drum else 0
    k.append(mido.MetaMessage('set_tempo',tempo=1000000))
    k.append(mido.Message('program_change',program=prog,channel=c));k.append(mido.Message('control_change',control=10,value=pan,channel=c))
    p=0
    for t,o,m,v in ev:
        i=int(t*1000);k.append(mido.Message('note_on' if o else 'note_off',note=m,velocity=v,time=i-p,channel=c));p=i
    f.save('/tmp/i.mid')
    subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.6','-r',str(R),'-F','/tmp/i.wav',SF,'/tmp/i.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    x=wavfile.read('/tmp/i.wav')[1].astype(np.float32).T/32768
    o=np.zeros((2,N),np.float32);n=min(N,x.shape[1]);o[:,:n]=x[:,:n];return o
def fx(x,*p):return Pedalboard(list(p))(x.astype(np.float32),R)
def rms(x,db):   # 鳴っている所の大きさをそろえる
    e=np.abs(x).max(0);a=x[:,e>e.max()*.05];return x*10**(db/20)/(np.sqrt((a**2).mean())+1e-9)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),x)
def lay(o,x,t,v=1,p=0):
    i=int(t*R);x=x[:max(0,N-i)];o[0,i:i+len(x)]+=x*v*(1-max(0,p));o[1,i:i+len(x)]+=x*v*(1+min(0,p))
# ---- 効果音 ----
def page(l=.26):   # 紙をめくる：こすれる音が左右に流れて、最後に「ぱさっ」
    n=int(l*R);x=np.arange(n)/R;w=rng.normal(size=n)
    k=np.arange(0,n+400,400);g=np.interp(np.arange(n),k,rng.uniform(.25,1,len(k)))
    a=bp(w,1800,9000)*np.sin(np.pi*np.minimum(1,x/l))**1.5*g
    y=np.maximum(0,x-l*.72);return a*.8+bp(rng.normal(size=n),500,4500)*np.exp(-y*60)*(x>l*.72)*.7
def shutter():
    n=int(.2*R);x=np.arange(n)/R;o=np.zeros(n)
    for t,f,v in((0,3200,1),(.012,1900,.6),(.075,2500,.9),(.09,1400,.5)):
        y=np.maximum(0,x-t);o+=bp(rng.normal(size=n),f*.6,f*1.7)*np.exp(-y*140)*(x>=t)*v
    return o
def whoosh(l,up=True):
    n=int(l*R);u=np.arange(n)/n;w=rng.normal(size=n);o=sum(bp(w,f,f*2)*np.exp(-((u-c)/.22)**2) for f,c in((500,.35),(1100,.6),(2400,.85)))
    return o*(u**1.5 if up else (1-u)**1.5)
def koukaon():
    o=np.zeros((2,N))
    for t in(.35,1.2):lay(o,page(.28),t,.5)
    for q in range(9):lay(o,page(.18),2.0+q*.22,.4,(-1)**q*.35)
    s=fx(o,HighpassFilter(150),Reverb(room_size=.12,wet_level=.08,dry_level=1))
    tk=inst(116,[(4.1,46,.6,120)],hum=0)          # 新しい手帳を置く
    wb=inst(115,[(5.32,72,.2,115),(5.47,66,.2,110)],hum=0)
    mb=inst(12,[(6.5+q*.25,m,.3,102) for q,m in enumerate((74,76,78,81))]+[(7.7,81,.3,95),(7.78,86,.3,100)],hum=0)
    gl=inst(9,[(7.7,86,.5,85)],72,hum=0);vb=inst(11,[(4.3,69,.5,85)],60,hum=0)
    return s*.36+rms(tk,-22.5)+rms(wb,-24)+rms(mb,-23)+fx(rms(gl,-29)+rms(vb,-34),Reverb(room_size=.45,wet_level=.22,dry_level=1))
# ---- 曲 ----
CH=[(4,38,(66,69,74)),(5,37,(64,69,73)),(6,35,(66,71,74)),(7,43,(67,71,74)),(8,43,(67,71,74)),(8.5,45,(64,69,73))]
at=lambda t:[c for c in CH if c[0]<=t+1e-6][-1]
def kyoku_b():
    ep=[];bs=[];dr=[];pl=[]
    A=[(0,38,(66,69,73,76)),(1,35,(62,66,69,73)),(2,43,(66,69,71,74)),(3,45,(64,67,71,73))]
    C=[(4,38,(66,69,73,76)),(5,45,(64,67,71,73)),(6,35,(62,66,69,73)),(7,43,(66,69,71,74)),(8,43,(66,69,71,74)),(8.5,45,(64,67,71,76)),(9,45,(64,67,71,73)),(9.5,45,(64,67,71,76)),(10,43,(66,69,71,74)),(10.5,45,(64,67,71,76))]
    for t0,r,ms in A:
        for h in(0,.375,.625):
            if t0+h<3.95:ep+=[(t0+h,m,.2,92) for m in ms]
    for t0,r,ms in C:
        L=.5 if t0>=8 else 1
        for h in(0,.375,.75):
            if h<L:ep+=[(t0+h,m,.22,96) for m in ms]
        for h,z in((.125,0),(.25,12),(.375,0),(.625,0),(.75,12),(.875,7)):
            if h<L:bs.append((t0+h,r,.11,105) if z==0 else (t0+h,r+z,.1,95))
    for t,m in((4,85),(4.375,81),(4.75,78),(5.0,76),(5.375,81),(6,85),(6.25,86),(7,83),(7.375,81),(7.75,78),(8,83),(8.25,86),(8.5,88),(9,85),(9.5,81),(10,83),(10.25,86),(10.5,88)):pl.append((t,m,.3,98))
    k=np.arange(int(.32*R))/R;kick=np.sin(2*np.pi*(47*k+5.5*(1-np.exp(-k*38))))*np.exp(-k*10);o=np.zeros((2,N));duck=np.ones(N)
    ks=[0,.5,1,1.5,2,2.5,3,3.5]+[4+q*.5 for q in range(14)]
    for t in ks:
        lay(o,kick,t,.42 if t>=4 else .26);i=int(t*R);d=1-.55*np.exp(-np.arange(int(.4*R))/R*11);d=d[:N-i];duck[i:i+len(d)]=np.minimum(duck[i:i+len(d)],d)
    for q in range(14):
        t=4+q*.5;dr+=[(t+.25,46,.12,84),(t+.125,42,.1,42),(t+.375,42,.1,46),(t+.25,70,.1,50)]
        if q%2:dr+=[(t,39,.2,112)]
    dr+=[(4,49,1.5,90)]+[(t+.25,42,.1,60) for t in(0,.5,1,1.5,2,2.5,3)]+[(10.75+q*.0625,39,.1,60+q*12) for q in range(4)]
    M=lambda p,n,db,pan=64,**kw:rms(inst(p,n,pan,**kw),db)
    e=M(4,ep,-19);i=int(4*R);e[:,:i]=fx(e,LowpassFilter(1400))[:,:i]*1.2      # はじめはこもった音→手帳を飛ばすと、ぱっと開く
    return o+(e+M(38,bs,-19.5)+fx(M(11,pl,-20,74),Reverb(room_size=.4,wet_level=.2,dry_level=.9)))*duck+M(0,dr,-21,drum=True)
def shiage(k,f):
    k=fx(k,HighpassFilter(35),Reverb(room_size=.22,wet_level=.07,dry_level=.95),Compressor(-18,2.5,8,120))
    e=np.abs(f).max(0);n=int(.03*R);e=np.convolve(e,np.ones(n)/n,'same');k=k*(1-.45*np.clip(e/.08,0,1))   # 効果音のとき、曲を少し下げる
    o=k*.8+f;o*=np.minimum(1,(D-np.arange(N)/R)/.015)
    m=pyloudnorm.Meter(R);g=-18-m.integrated_loudness(o.T)
    for _ in range(4):
        y=fx(o,HighShelfFilter(7000,1.5),Gain(g),Limiter(-2.5,80));g+=-18-m.integrated_loudness(y.T)
    return np.clip(y,-.8,.8)
if __name__=='__main__':
    f=koukaon()
    for n,k in(('minna',kyoku_b),):
        b=k();y=shiage(b,f);a=int(3.5*R);c=int(4*R);e=int(.01*R);w=np.linspace(0,1,e);y=np.concatenate([y[:,:a-e],y[:,a-e:a]*(1-w)+y[:,c-e:c]*w,y[:,c:]],1);wavfile.write(f'/tmp/oto-{n}.wav',R,(y.T*32767).astype('int16'))
        print(n,'音量',round(pyloudnorm.Meter(R).integrated_loudness(y.T),1),'最大',round(float(np.abs(y).max()),2),'0.5秒ごと',[int(20*np.log10(np.sqrt((y[:,int(s*R):int((s+.5)*R)]**2).mean())+1e-6)) for s in np.arange(0,9.5,.5)],'曲/効果音',round(float(20*np.log10(b.std()/f.std())),1))
