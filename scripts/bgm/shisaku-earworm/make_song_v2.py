"""頭から離れない曲 v2：曲の組み立ては v1 のまま、音を録音された本物の楽器に置きかえ、ミックスを作り直した版。
音源（別に取りこむ）: VCSL(CC0) / virtuosity_drums(CC0) / jRhodes3d(曲作りに使う人には CC0)"""
import numpy as np, soundfile as sf, soxr, glob, re, os, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, fftconvolve
from pedalboard import *
SR=44100; BPM=120; ST=SR*60/BPM/4; BAR=int(ST*16); bs=ST/SR
S=os.environ.get('SMP','/home/claude/earworm/smp'); rng=np.random.default_rng(11)
SECT=[('hook',8,0),('A',8,0),('B',8,0),('hook2',8,0),('B2',4,0),('last',8,1)]
NB=sum(s[1] for s in SECT); N=NB*BAR; T=2*N+SR*6
hz=lambda m:440*2**((m-69)/12)
def flt(x,f,t,o=2): return sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def load(p,trim=True):
    x,s=sf.read(p,always_2d=True); x=x[:,:2] if x.shape[1]>1 else np.repeat(x,2,1)
    if s!=SR: x=soxr.resample(x,s,SR)
    if trim:
        a=abs(x).max(1); x=x[max(0,np.argmax(a>.03*a.max())-40):]
    return x/abs(x).max()
NOTE={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
def f0(x,g):  # 録音の実際の高さを測る（gの近く±1オクターブ）
    s=x[int(.05*SR):int(.05*SR)+32768].mean(1); s=s*np.hanning(len(s)); X=abs(np.fft.rfft(s,1<<18)); f=np.fft.rfftfreq(1<<18,1/SR)
    best=max((X[(f>hz(g+o)*.96)&(f<hz(g+o)*1.04)].max(),o) for o in(-12,0,12))[1]
    w=(f>hz(g+best)*.96)&(f<hz(g+best)*1.04); return 69+12*np.log2(f[w][X[w].argmax()]/440)
class Inst:
    def __init__(s,pat,rx,num=False,off=0):
        s.z=[];s.c={}
        for p in sorted(glob.glob(pat)):
            m=re.search(rx,os.path.basename(p))
            if not m: continue
            g=int(m[1]) if num else 12*(int(m[1][-1])+1)+NOTE[m[1][:-1]]
            x=load(p); s.z.append((g if num else f0(x,g+off),x))
        print(os.path.basename(os.path.dirname(pat)),[round(a,1) for a,_ in s.z])
    def __call__(s,m,d,rel=.25):
        k=(m,round(d,3))
        if k not in s.c:
            b,x=min(s.z,key=lambda z:abs(z[0]-m)); r=2**((m-b)/12); y=soxr.resample(x[:int((d+rel+.1)*SR*r)+2000],SR*r,SR)
            n=min(len(y),int((d+rel)*SR)); y=y[:n].copy(); q=min(n,int(rel*SR)); y[-q:]*=(np.cos(np.linspace(0,np.pi,q))*.5+.5)[:,None]; s.c[k]=y
        return s.c[k]
V=f'{S}/VCSL/Idiophones/Struck Idiophones'; J=f'{S}/jlearman.jRhodes3d/jRhodes3d-st'
marM=Inst(f'{V}/Marimba/*_med_01.wav',r'_([A-G]#?\d)_'); vib=Inst(f'{V}/Vibraphone/Soft Mallets/*_v2_*.wav',r'soft_([A-G]#?\d)_')
bow=Inst(f'{V}/Vibraphone/Bowed/*.wav',r'bowed_([A-G]#?\d)_')
rhS=Inst(f'{J}/*_2-ST.flac',r'A_(\d+)__',True); rhM=Inst(f'{J}/*_3-ST.flac',r'A_(\d+)__',True); rhL=Inst(f'{J}/*_4-ST.flac',r'A_(\d+)__',True)
for A,Bs in((rhM,(rhL,rhS)),(rhL,(rhM,rhS)),(rhS,(rhM,rhL))):
    for Bz in Bs: A.z+=[z for z in Bz.z if z[0] not in {y[0] for y in A.z}]
marL=Inst(f'{V}/Marimba/*_loud_01.wav',r'_([A-G]#?\d)_')
L=lambda p,n=99:[load(q) for q in sorted(glob.glob(p))[:n]]
claps=L(f'{V}/Claps/Clap_rr*.wav'); hh=f'{S}/virtuosity_drums/Samples/oh/hh/oh_hh_'
hc=L(hh+'closed_vl2_*'); ho=L(hh+'half_vl2_*'); shD=L(f'{V}/Shaker, Small/*HighFaster_Down*'); shU=L(f'{V}/Shaker, Small/*HighFaster_Up*')
cg=f'{S}/VCSL/Membranophones/Struck Membranophones/Conga/'; cN=L(cg+'Conga_HitN_v2*'); qN=L(cg+'Quinto_HitN_v2*'); cM=L(cg+'Conga_HitFM_v1*')
bus={k:np.zeros((T,2)) for k in('kick','clap','hat','shk','cga','bass','chord','pad','lead','amb','fx')}
def add(b,t,x,g=1,p=0.,hum=.004):
    if x.ndim==1: x=np.stack([x,x],1)
    for r in(0,N):
        k=max(0,int(t+r+(rng.normal()*hum*SR if hum else 0))); y=x[:T-k]
        if t<0 and r==0: continue
        bus[b][k:k+len(y)]+=y*g*np.array([np.sqrt((1-p)/2),np.sqrt((1+p)/2)])*1.414
def sw(q): return (q+(.12 if q%2 else 0))*ST       # 少しだけ跳ねさせる
def ramp(n,a,r):
    e=np.ones(n);a=int(a*SR);r=min(int(r*SR),n-a);e[:a]=np.linspace(0,1,a);e[-r:]*=np.cos(np.linspace(0,np.pi,r))*.5+.5;return e
def kick():
    n=int(.42*SR);t=np.arange(n)/SR;f=47+55*np.exp(-t*28)+210*np.exp(-t*130)
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6.5)*ramp(n,.0006,.12); x=np.tanh(x*2.1)/np.tanh(2.1)
    c=qN[0][:n].mean(1);c=np.pad(c,(0,n-len(c)))*np.exp(-t*120); return x+.18*flt(c,1500,'high')
K=kick()
def bass(m,d,v=1,br=1.):
    n=int((d+.05)*SR);t=np.arange(n)/SR;f=hz(m);x=np.zeros(n)
    for k in range(1,28):
        if k*f>6000:break
        x+=np.sin(2*np.pi*f*k*t+.3*k)/k**1.15*np.exp(-t*(k-1)*2.6/br)*(1 if k%2 else .75)
    return np.tanh((np.sin(2*np.pi*f*t)*.9+x*.55)*1.3)*ramp(n,.004,.05)*v
def saws(m,d,vo=7,det=11,top=5500):
    f=hz(m);n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for i in range(vo):
        c=(i-(vo-1)/2)/((vo-1)/2);ff=f*2**(c*det/1200);y=np.zeros(n)
        for k in range(1,int(top/ff)+1): y+=np.sin(2*np.pi*(k*ff*t+rng.random()))/k**1.35
        p=c*.8*(-1)**i;o+=np.outer(y,[np.sqrt((1-p)/2),np.sqrt((1+p)/2)])
    return o/vo
# Fmaj9 → G9(ファとシ) → E7(ファ→ミ、シとレは残る、ソ→ソ#) → Am9
CH=[(41,[57,60,64,67]),(43,[53,57,59,62]),(40,[52,56,59,62]),(45,[55,59,60,64])]
R=[(-2,4.6),(3,2.6),(6,3.6),(10,1.8),(12,2.4)]; AC=[1,.72,.95,.7,.8]
M1=[[69,72,76,74,72],[71,74,77,76,74],[68,71,76,74,71],[69,72,76,74,72]]
M2=[[72,76,81,79,76],[74,77,79,77,74],[71,76,80,76,74],[72,76,79,76,74]]
def lead(t,m,l,v,full):
    d=l*bs*1.15
    add('lead',t,marL(m,d,.5),.9*v,-.08,.002); add('lead',t,rhL(m,d,.2),.75*v,.08,.002); add('lead',t,vib(m+12,d,.6),(.2 if full else .1)*v,.3,.002)
    if full: n=saws(m,d,3,6,3000); add('lead',t,n*ramp(len(n),.012,.09)[:,None],.5*v,0,0)
kicks=[];stops=[];b=0
for name,Ln,key in SECT:
    hook=name in('hook','hook2','last'); full=name in('hook2','last')
    for i in range(Ln):
        t0=(b+i)*BAR; r0,c0=CH[i%4]; r0+=key; c0=[c+key for c in c0]; lb=b+i==NB-1
        if hook:
            segs=[(0,8,r0,c0),(8,8,36,[52,55,58,62])] if lb else [(0,16,r0,c0)]   # 最後だけC9で頭のFへ
            for s,l,r,c in segs:
                for m in c:
                    add('pad',t0+s*ST,saws(m,l*bs+.12,7,11,2600 if full else 1800)*ramp(int((l*bs+.12)*SR),.05,.12)[:,None],1,0,0)
                for q,d,v in((0,2.4,.95),(3,1.2,.7),(6,2.6,.9),(10,1.4,.75),(13,1.6,.6)):
                    if s<=q<s+l:
                        for j,m in enumerate(c): add('chord',t0+sw(q)+j*90,(rhM if v>.8 else rhS)(m,d*bs,.18),v,(j-1.5)*.25,.002)
                for q,o,d,v in((0,0,1.5,.55),(2,0,1.6,1),(6,0,1.5,.95),(7,12,.8,.55),(10,0,1.6,1),(13,12,.8,.6),(14,0,1.6,.95)):
                    if s<=q<s+l: add('bass',t0+sw(q),bass(r+o,d*bs,v),1,0,0)
            for q in range(0,16,4):
                add('kick',t0+q*ST,K,1,0,0); kicks.append(t0+q*ST)
                add('hat',t0+(q+2)*ST,ho[(q//4+i)%4][:int(.2*SR)]*ramp(int(.2*SR),.0005,.09)[:,None],1,.12)
                if q%8==4: add('clap',t0+q*ST,claps[i%6],1,-.15,0); add('clap',t0+q*ST+280,claps[(i+3)%6],.7,.25,0)
            for q in range(16):
                add('hat',t0+sw(q),hc[(q*3+i)%4],(.42,.2,.3,.24)[q%4]*rng.uniform(.85,1.1),.12)
                add('shk',t0+sw(q)-260,(shU if q%2 else shD)[(q//2+i)%2],(1,.45,.8,.5)[q%4]*rng.uniform(.85,1.1),-.45)
            for q,x,v,p in((3,qN,.6,.5),(6,cN,.75,.35),(7,cM,.4,.35),(11,qN,.65,.5),(14,cN,.8,.35)): add('cga',t0+sw(q),x[i%2],v,p)
            for (s,l),v,m in zip(R,AC,(M1 if i<4 else M2)[i%4]): lead(t0+(sw(s) if s>0 else s*ST),m+key,l,v,full)
        elif name=='A':
            for j,m in enumerate(c0): add('chord',t0+j*300,rhS(m,3.8*4*bs,.4),.8,(j-1.5)*.3); add('amb',t0,bow(m+12,3.6*4*bs,.6)*np.minimum(1,np.arange(len(bow(m+12,3.6*4*bs,.6)))/SR)[:,None],.35,(j-1.5)*.4)
            add('bass',t0,bass(r0,11*bs,.5,.5),1,0,0)
            for s,m in ((4,c0[2]+12),(7,c0[3]+12),(10,c0[1]+12)) if i%2==0 else ((6,c0[3]+12),):
                add('lead',t0+sw(s),marM(m,.6,.6),.45,.25); add('lead',t0+sw(s),vib(m,.9,.8),.3,-.25)
            if i>=2:
                for q in range(16): add('shk',t0+sw(q)-260,(shU if q%2 else shD)[(q//2)%2],(.7,.3,.55,.35)[q%4],-.45)
            if i>=4:
                for q,x,v,p in((3,qN,.5,.5),(6,cN,.7,.35),(11,qN,.5,.5),(14,cN,.7,.35)): add('cga',t0+sw(q),x[i%2],v,p)
                add('kick',t0,K*.7,1,0,0)
        else:
            u=i/Ln; end=i>=Ln-2; k2=1 if name=='B2' else 0
            r,c=(43+k2,[x+k2 for x in CH[1][1]]) if end else (r0,c0); last=i==Ln-1; w=12 if last else 16
            for q in range(0,w,2):
                for j,m in enumerate(c): add('chord',t0+sw(q),(rhM if u>.5 else rhS)(m,1.3*bs,.12),.4+.45*(i+q/16)/Ln,(j-1.5)*.25,.002)
            for m in c: d=w*bs; add('pad',t0,saws(m,d,7,11,1200+2600*u)*ramp(int(d*SR),.05,.03)[:,None],.6+.6*u,0,0)
            add('bass',t0,bass(r,(w-1)*bs,.55,.6),1,0,0)
            for q in range(w): add('shk',t0+sw(q)-260,(shU if q%2 else shD)[(q//2)%2],(.7,.35,.6,.4)[q%4]*(.7+.6*u),-.45)
            for q in range(0,w,4 if u<.5 else 2 if not last else 1): add('clap',t0+q*ST,claps[(q+i)%6]*np.exp(-np.arange(len(claps[(q+i)%6]))/SR*9)[:,None],.22+.5*(i+q/16)/Ln,0,.001)
            if last: stops.append((t0+12*ST,t0+BAR))
    if name in('B','B2'):    # 無限音階：やわらかい音にして奥へ
        n=int(Ln*BAR-4*ST);t=np.arange(n)/SR;x=np.zeros((n,2))
        for k in range(8):
            o=(k+t*SR/(4*BAR))%8; a=np.exp(-((o-4)/1.25)**2)
            for c,(dt,p) in enumerate(((1.004,-.7),(.996,.7))):
                y=np.sin(2*np.pi*np.cumsum(hz(29)*2**o*dt)/SR); y=np.tanh(y*1.2)*a; x+=np.outer(y,[np.sqrt((1-p)/2),np.sqrt((1+p)/2)])
        g=np.linspace(.2,1,n)[:,None]; add('fx',b*BAR,x*g*.5,1,0,0)
        nz=flt(rng.normal(size=(n,2)),[1500,9000],'band'); add('fx',b*BAR,nz*g**2.5*.5,1,0,0)
    if full:
        n=int(2.5*SR);add('fx',b*BAR,flt(rng.normal(size=(n,2)),[2500,11000],'band')*np.exp(-np.arange(n)/SR*2)[:,None]*.7,1,0,0)
    b+=Ln
pb=lambda x,*f: Pedalboard(list(f))(x.T.astype(np.float32),SR).T.astype(float)
bus['kick']=pb(bus['kick'],HighpassFilter(28),PeakFilter(300,-3,.8))
bus['clap']=pb(bus['clap'],HighpassFilter(350),HighShelfFilter(7000,-2),Compressor(-16,3,5,80))
bus['hat']=pb(bus['hat'],HighpassFilter(500),HighpassFilter(500),HighShelfFilter(11000,-3))
bus['shk']=pb(bus['shk'],HighpassFilter(1200),HighShelfFilter(10000,-2)); bus['cga']=pb(bus['cga'],HighpassFilter(150),Compressor(-18,2.5,8,90))
bus['bass']=pb(bus['bass'],HighpassFilter(32),PeakFilter(250,-2,1),Compressor(-16,3,10,90))
bus['chord']=pb(bus['chord'],HighpassFilter(170),PeakFilter(380,-2,1),PeakFilter(2600,3.5,.7),Chorus(.7,.18,6,0,.3),Compressor(-18,2.2,15,120))
bus['pad']=pb(bus['pad'],HighpassFilter(220),Chorus(.35,.25,9,0,.4),LowpassFilter(5500))
bus['lead']=pb(bus['lead'],HighpassFilter(250),PeakFilter(2600,5,.7),HighShelfFilter(7000,4),Compressor(-18,2.5,12,120))
bus['amb']=pb(bus['amb'],HighpassFilter(300)); bus['fx']=pb(bus['fx'],HighpassFilter(250),LowpassFilter(9000))
mt=pyln.Meter(SR); at=0; W={}
for n,l,_ in SECT: W[n]=slice(N+at*BAR,N+(at+l)*BAR); at+=l
TG=dict(kick=('hook2',-18.5),clap=('hook2',-21.5),hat=('hook2',-26),shk=('hook2',-28),cga=('hook2',-28.5),bass=('hook2',-20.5),chord=('hook2',-21.5),pad=('hook2',-26.5),lead=('hook2',-17.5),amb=('A',-30),fx=('B',-26.5))
for k,(w,g) in TG.items(): bus[k]*=10**((g-mt.integrated_loudness(bus[k][W[w]]))/20)
auto=np.ones(T)              # Aメロだけ低音を少し引く
def sc(depth,len_):          # キックに合わせて沈ませる
    d=np.ones(T);n=int(len_*SR);c=1-depth*(np.cos(np.linspace(0,np.pi,n))*.5+.5)
    for k in kicks:
        for r in(0,N): k0=int(k+r); d[k0:k0+n]=np.minimum(d[k0:k0+n],c)
    return np.convolve(d,np.ones(90)/90,'same')[:,None]
def ir(sec,lo,hi):
    n=int(sec*1.6*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for f1,f2,q in((lo,700,1.),(700,3000,.8),(3000,hi,.45)): o+=flt(rng.normal(size=(n,2)),[f1,f2],'band')*np.exp(-6.9*t/(sec*q))[:,None]
    o*=np.minimum(1,t/.012)[:,None]; return o/np.sqrt((o**2).sum(0))
def rv(x,h,pre=.02): y=np.stack([fftconvolve(x[:,c],h[:,c])[:T] for c in(0,1)],1); z=int(pre*SR); return np.vstack([np.zeros((z,2)),y[:-z]])
D=int(3*ST); src=flt(flt(bus['lead'],500,'high'),3800,'low'); dl=np.zeros((T,2))
for j in range(1,5): dl[D*j:,j%2]+=src[:-D*j].mean(1)*.42**j*1.5
plate=rv(bus['lead']*.5+bus['chord']*.4+bus['amb']*1.1+bus['fx']*.5+bus['pad']*.4+dl*.3,ir(2.2,250,9000),.03)
room=rv(bus['clap']*.5+bus['cga']*.6+bus['hat']*.2+bus['shk']*.25,ir(.6,300,8000),.008)
gate=np.ones(T)
for a,z in stops:
    for r in(0,N): gate[int(a+r):int(z+r)]=0
gate=np.convolve(gate,np.ones(700)/700,'same')[:,None]
mus=(bus['chord']+bus['pad']+plate*.55+dl*.35)*sc(.5,.26)+bus['bass']*sc(.8,.2)+bus['amb']+bus['fx']
mix=(mus+bus['kick']+bus['clap']+bus['hat']+bus['shk']+bus['cga']+room*.6)*np.maximum(gate,.0)+bus['lead']*sc(.12,.15)
mix=pb(mix,Compressor(-15,1.8,25,160),LowShelfFilter(90,.5),PeakFilter(320,-1,.8),HighShelfFilter(6000,2))
lvl=np.concatenate([np.full(l*BAR,dict(A=-3.,B=-2.,B2=-2.).get(n,0.)) for n,l,_ in SECT]);lvl=10**(np.convolve(np.concatenate([lvl,lvl,np.zeros(T-2*N)]),np.ones(1500)/1500,'same')/20);mix*=lvl[:,None]
pre=mt.integrated_loudness(mix[N:2*N]); mix*=10**((-13.6-pre)/20); mix=pb(mix,Limiter(-1.6,120))
out=mix[N:2*N]; out*=10**((-14-mt.integrated_loudness(out))/20)
sf.write('v2.wav',out,SR,subtype='PCM_24')
F=np.fft.rfftfreq(65536,1/SR)
def bands(x):
    P=np.mean([abs(np.fft.rfft(x[i:i+65536].mean(1)*np.hanning(65536)))**2 for i in range(0,len(x)-65536,65536)],0); tot=P.sum()
    return [float(round(10*np.log10(P[(F>=a)&(F<z)].sum()/tot),1)) for a,z in((25,60),(60,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,16000))]
for n,w in W.items():
    x=out[w.start-N:w.stop-N]; print(n,'LUFS',round(mt.integrated_loudness(x),1),bands(x))
x=out; print('peak dB',round(20*np.log10(abs(x).max()),2),'crest',round(20*np.log10(abs(x).max()/np.sqrt((x**2).mean())),1),'左右の似かた',round(np.corrcoef(x.T)[0,1],2),'継ぎ目',abs(x[0]-x[-1]).max().round(4))

print({k:round(float(mt.integrated_loudness(v[W['hook']])),1) for k,v in bus.items() if abs(v[W['hook']]).max()>1e-6})
