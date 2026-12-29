"""頭から離れない曲の試作。120BPM・王道進行(3つ目だけ半音上げ)・無限音階・ドロップ・転調・ループ。"""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=44100; BPM=120; ST=SR*60/BPM/4; BAR=int(ST*16)
rng=np.random.default_rng(7)
SECT=[('hook',8,0),('A',8,0),('B',8,0),('hook2',8,0),('B2',4,0),('last',8,1)]
NB=sum(s[1] for s in SECT); N=NB*BAR; T=N+SR*4
hz=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
bus={k:np.zeros((T,2)) for k in('drum','bass','pad','lead','keys','fx')}
def add(b,t,x,g=1,p=0):
    t=int(t)
    if t<0: t+=N
    x=x[:T-t]; a=(p+1)*np.pi/4
    bus[b][t:t+len(x),0]+=x*g*np.cos(a)*1.414; bus[b][t:t+len(x),1]+=x*g*np.sin(a)*1.414
def env(n,a,r):
    e=np.ones(n); a=int(a*SR); r=min(int(r*SR),n-a); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**1.5; return e
def saw(f,n,ph=0):
    t=np.arange(n)/SR; x=np.zeros(n)
    for k in range(1,min(40,int(12000/f))+1): x+=np.sin(2*np.pi*k*f*t+ph*k)/k
    return x*.6
def pluck(m,d):
    f=hz(m); n=int(d*SR+.35*SR); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t+2.2*np.exp(-t*14)*np.sin(2*np.pi*f*2*t))*np.exp(-t*4.5)
    x+=.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*9)+.16*lp(saw(f*1.003,n)+saw(f*.997,n,1),3200)*np.exp(-t*3)
    return x*env(n,.003,.15)
def rhodes(m,d):
    f=hz(m); n=int(d*SR+.3*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*f*t+.9*np.exp(-t*5)*np.sin(2*np.pi*f*t))*np.exp(-t*1.6)*env(n,.006,.3)
def pad(m,d,c):
    f=hz(m); n=int(d*SR); return lp(sum(saw(f*2**(q/1200),n,i) for i,q in enumerate((-9,0,8)))/3,c)*env(n,.02,.06)
def bass(m,d):
    f=hz(m); n=int(d*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.35*lp(saw(f,n),500)+.12*np.sin(2*np.pi*3*f*t))*env(n,.005,.04)
def kick():
    n=int(.38*SR); t=np.arange(n)/SR; f=46+130*np.exp(-t*38)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)*env(n,.001,.08)+.25*hp(rng.normal(size=n),2000)*np.exp(-t*260)
def clap():
    n=int(.25*SR); t=np.arange(n)/SR; e=sum(np.exp(-np.maximum(t-o,0)*(90 if o<.02 else 22))*(t>=o) for o in(0,.011,.022))
    return hp(lp(rng.normal(size=n),7000),900)*e*.4
def hat(o=0):
    n=int((.22 if o else .05)*SR); t=np.arange(n)/SR; return hp(rng.normal(size=n),7500)*np.exp(-t*(16 if o else 75))*.5
K,C=kick(),clap()
# 和音: Fmaj7 → G7(シとファ) → E7(ファ→ミ、シは残る、ソを半音上げ) → Am7
CH=[(41,[57,60,64,65]),(43,[59,62,65,67]),(40,[59,62,64,68]),(45,[57,60,64,67])]
# 旋律: 半拍早く入り、上がって下がる。(位置,長さ,音)
R=[(-2,4),(3,3),(6,4),(10,2),(12,2)]
M1=[[69,72,76,74,72],[71,74,77,76,74],[68,71,76,74,71],[69,72,76,74,72]]
M2=[[72,76,81,79,76],[74,77,79,77,74],[71,76,80,76,74],[72,76,79,76,74]]
kicks=[]; b=0; mute=[]
for name,L,key in SECT:
    hook=name in('hook','hook2','last')
    for i in range(L):
        t0=(b+i)*BAR; root,ch=CH[i%4]; root+=key; ch=[c+key for c in ch]; lastbar=(b+i==NB-1); bs=ST/SR
        if hook:
            segs=[(0,16,root,ch)]
            if lastbar: segs=[(0,8,root,ch),(8,8,36,[58,60,64,67])]  # C7で頭のFへつなぐ
            for s,l,r,c in segs:
                for m in c: add('pad',t0+s*ST,pad(m,l*bs,2600),.13,(m%5-2)*.3)
                for q in range(s,s+l):
                    if q%4==2: add('bass',t0+q*ST,bass(r,1.8*bs),.6)
                    if q%8==7: add('bass',t0+q*ST,bass(r+12,.9*bs),.35)
                    if q%4==0: add('bass',t0+q*ST,bass(r,1.6*bs),.45)
                for q in(0,3,6,10,14):
                    if s<=q<s+l:
                        for m in c: add('keys',t0+q*ST,rhodes(m+12,.12),.055,(m%3-1)*.5)
            for q in range(4):
                t=t0+q*4*ST; add('drum',t,K,.95); kicks.append(t); add('drum',t+2*ST,hat(1),.3,.2)
                if q%2: add('drum',t,C,.7)
            for q in range(16): add('drum',t0+q*ST,hat(),.16 if q%2 else .24,-.25)
            mel=(M1 if i<4 else M2)[i%4]
            for (s,l),m in zip(R,mel):
                add('lead',t0+s*ST,pluck(m+key,l*bs),.42)
                if name!='hook': add('lead',t0+s*ST,pluck(m+key+12,l*bs),.11,.4)
        elif name=='A':
            for m in ch: add('keys',t0,rhodes(m,3.4*4*bs),.17,(m%5-2)*.3)
            add('bass',t0,bass(root,10*bs),.32)
            if i%2==0:
                for s,m in((4,ch[2]),(7,ch[3]),(10,ch[1]+12)): add('lead',t0+s*ST,pluck(m,2*bs),.2,.3)
            if i>=4:
                for q in range(2,16,4): add('drum',t0+q*ST,hat(),.22,-.2)
                for q in(4,12): add('drum',t0+q*ST,C,.22)
        else:
            u=i/L; r,c=(43+(1 if name=='B2' else 0),[59,62,65,67]) if i>=L-2 else (root,ch)
            if name=='B2' and i>=L-2: c=[x+1 for x in c]
            for q in range(0,16,2):
                for m in c: add('pad',t0+q*ST,pad(m,1.5*bs,500+3500*u),.08+.05*u,(m%5-2)*.3)
            add('bass',t0,bass(r,14*bs),.3)
            step=4 if u<.5 else 2 if u<.85 else 1
            for q in range(0,16,step): add('drum',t0+q*ST,C,.18+.3*(i+q/16)/L)
            if i==L-1: mute.append((t0+12*ST,t0+BAR-2*ST if False else t0+BAR))
    if name in('B','B2'):  # 無限音階: 1オクターブ違いの音を重ねて上げ続ける
        n=int(L*BAR-4*ST); t=np.arange(n)/SR; x=np.zeros(n); rate=1/(4*BAR/SR)
        for k in range(8):
            o=(k+t*rate)%8; x+=np.sin(2*np.pi*np.cumsum(hz(29)*2**o)/SR)*np.exp(-((o-4)/1.5)**2)*np.clip(np.minimum(o,8-o)*4,0,1)
        g=np.linspace(.15,1,n)
        add('fx',b*BAR,x*g,.085); add('fx',b*BAR,hp(rng.normal(size=n),3000)*g**2,.045)
    if hook and b: 
        n=int(1.8*SR); add('fx',b*BAR,hp(rng.normal(size=n),3500)*np.exp(-np.arange(n)/SR*2.6),.16)
    b+=L
# 前後の旋律の食い込み音は止めの間も残す
gate=np.ones(T)
for a,z in mute: gate[int(a):int(z)]=0
gate=np.convolve(gate,np.ones(200)/200,'same')
duck=np.ones(T); d=int(.3*SR); curve=1-.72*(1-np.linspace(0,1,d))**1.6
for k in kicks: k=int(k); duck[k:k+d]=np.minimum(duck[k:k+d],curve)
D=int(3*ST); L=bus['lead']; dl=np.zeros_like(L)
for j in range(1,4): dl[D*j:,j%2]+=L[:-D*j].mean(1)*.32**j*1.3
n=int(1.5*SR); ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*4.2)[:,None]; ir=hp(ir.T,350).T; ir/=np.sqrt((ir**2).sum(0))
send=bus['lead']*.35+bus['keys']*.5+bus['pad']*.25+bus['fx']*.3
rev=np.stack([fftconvolve(send[:,c],ir[:,c])[:T] for c in(0,1)],1)*.5
mix=(bus['pad']+bus['bass']+bus['keys']*.9+rev+dl*.6)*duck[:,None]+bus['fx']
mix=(mix+bus['drum'])*gate[:,None]+L*np.maximum(gate,.55)[:,None]
out=mix[:N].copy(); out[:T-N]+=mix[N:]           # しっぽを頭に重ねて継ぎ目なしに
out=np.tanh(out*.9/np.percentile(abs(out),99.9)*1.1)*.8
wavfile.write('raw.wav',SR,(out*32767).astype(np.int16)); print(N/SR)
at=0
for s,l,k in SECT: print(s,at*2,(at+l)*2,'rms',round(20*np.log10(np.sqrt((out[at*BAR:(at+l)*BAR]**2).mean())),1)); at+=l
print('継ぎ目の段差',abs(out[0]-out[-1]).max())
