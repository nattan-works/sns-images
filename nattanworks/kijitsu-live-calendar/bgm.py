"""自作の曲（歌なし・ほかの曲のメロディーは使っていない）。困っている所はこもった音、LINEに送る所でぱっと明るくなる"""
import numpy as np
from scipy.signal import butter,sosfilt
R=48000;D=8.4;DROP=3.2;END=7.2;B=.4   # 150。全部の場面が拍で切りかわる
rng=np.random.default_rng(3);N=int(D*R)
hz=lambda m:440*2**((m-69)/12)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=R,output='sos'),x)
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=R,output='sos'),x)
def saw(f,n,v=5):
    t=np.arange(n)/R;return sum(2*((f*(1+d)*t+rng.random())%1)-1 for d in np.linspace(-.007,.007,v))/v
def make():
    ch=np.zeros((2,N));dr=np.zeros(N)
    def put(x,t,s,p=0):
        i=int(t*R)
        if i>=N or i<0:return
        s=s[:N-i]
        if x.ndim==1:x[i:i+len(s)]+=s
        else:x[0,i:i+len(s)]+=s*(1-max(0,p));x[1,i:i+len(s)]+=s*(1+min(0,p))
    CH=[(48,(60,64,67,71)),(43,(59,62,67,74)),(45,(60,64,67,72)),(41,(57,60,64,69)),(43,(59,62,65,71))]   # C G Am F G（2拍ずつ）→C
    ME=[(0,84),(.5,83),(1,79),(1.5,83),(2,86),(2.75,83),(3.25,79),(4,84),(4.5,83),(5,81),(5.5,84),(6,88),(6.75,86),(7.25,84),(8,83),(8.5,86),(9,88),(9.5,91)]
    def chord(t,ns,l,v):
        n=int(l*R);e=np.minimum(1,np.arange(n)/200)*np.exp(-np.arange(n)/R*5)
        for k,m in enumerate(ns):put(ch,t,lp(saw(hz(m),n),3800)*e*v,(-.5,.5,-.25,.25)[k%4])
    def bell(t,m,v,p=0):
        n=int(.9*R);x=np.arange(n)/R;f=hz(m);put(ch,t,v*(np.sin(2*np.pi*f*x)*np.exp(-x*5)+.3*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.12*np.sin(6*np.pi*f*x)*np.exp(-x*14))*np.minimum(1,x*500),p)
    kick=lambda:(lambda x:.75*np.sin(2*np.pi*(48*x+9*(1-np.exp(-x*28))))*np.exp(-x*9))(np.arange(int(.35*R))/R)
    def clap():
        x=np.arange(int(.2*R))/R;return hp(rng.normal(size=len(x)),1200)*np.exp(-x*24)*.16
    def hat():
        x=np.arange(int(.05*R))/R;return hp(rng.normal(size=len(x)),7500)*np.exp(-x*90)*.09
    # はじめ：発表のうれしさ
    chord(.8,(60,64,67,72),.45,.34);chord(1.2,(60,64,69,72),.4,.34);put(dr,0,kick());put(dr,.8,kick());put(dr,1.2,clap())
    for q,m in enumerate((84,88,91,96)):bell(.8+q*.2,m,.08,.3)
    # 困っている所：こもった音
    qs=np.zeros((2,N));sv=ch;ch=qs
    for q in range(4):chord((0,.4,1.6,2.0)[q],((57,60,64),(57,60,64),(53,57,60),(56,59,62))[q],.45,.34)
    ch=sv+np.stack([lp(c,700) for c in qs])
    # 巻きもどし：音がかけ上がる
    x=np.arange(int(.8*R))/R;put(ch,2.4,.2*np.sin(2*np.pi*(260*x+1100*x*x))*np.minimum(1,x*60)*(x<.76));put(dr,2.4,hp(rng.normal(size=len(x)),3000)*.1*x/.8)
    # LINEに送ってから：速い4つ打ち
    for bar in range(5):
        root,ns=CH[bar];t0=DROP+bar*2*B
        for s in(0,.75,1.5):chord(t0+s*B,ns,.34,.17)
    for q in range(13):   # 終わりの和音のあとも太鼓は止めず、頭へつなぐ
        t=DROP+q*B;root=CH[min(q//2,4)][0] if q<10 else 48
        put(dr,t,kick());put(dr,t+B/2,hat());put(dr,t+B/4,hat()*.4)
        if q%2:put(dr,t,clap())
        for h in(0,.5):
            n=int(B*.45*R);x=np.arange(n)/R;put(ch,t+h*B,.19*np.sin(2*np.pi*hz(root)*x)*np.exp(-x*4)*np.minimum(1,x*300))
    for s,m in ME:bell(DROP+s*B,m,.12,.25);bell(DROP+(s+.75)*B,m,.03,-.5)
    chord(END,(60,64,67,72,76),.7,.2);chord(END+2*B,(59,62,67,74),.38,.17)
    for q,m in enumerate((84,88,91,96)):bell(END+q*.1,m,.09,.2)
    put(dr,8.2,clap()*.7)
    duck=np.ones(N)   # 太鼓に合わせて少しへこませる
    for q in range(13):
        i=int((DROP+q*B)*R);n=int(B*.6*R);duck[i:i+n]=np.minimum(duck[i:i+n],.45+.55*np.linspace(0,1,n))
    o=ch*duck+dr*.8;o*=np.minimum(1,(D-np.arange(N)/R)/.02)
    return o/np.abs(o).max()
