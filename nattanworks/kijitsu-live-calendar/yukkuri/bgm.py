"""自作の曲（歌なし・ほかの曲のメロディーは使っていない）。困っている所はこもった音、LINEに送る所でぱっと明るくなる"""
import numpy as np
from scipy.signal import butter,sosfilt
R=48000;D=13.9;DROP=4.85;END=12.15;B=(END-DROP)/16   # 1拍 約0.456秒（約131）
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
    CH=[(48,(60,64,67,71)),(47,(59,62,67,74)),(45,(60,64,67,72)),(41,(57,60,64,69))]   # C G/B Am F
    ME=[(0,76),(.75,79),(1.5,84),(2.5,83),(3.25,79),(4,74),(4.75,79),(5.5,83),(6.5,81),(7.25,79),(8,76),(8.75,79),(9.5,84),(10.5,86),(11.25,84),(12,81),(12.75,84),(13.5,88),(14.25,86),(15,84),(15.5,83)]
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
    chord(0,(60,64,67,72),.5,.34);chord(B*1.5,(60,64,69,72),.5,.34)
    for q,m in enumerate((84,88,91)):bell(q*B*.75,m,.07,.3)
    # 困っている所：遠くで低く鳴るだけ
    qs=np.zeros((2,N));sv=ch;ch=qs
    for q in range(4):chord(1.45+q*B*1.8,((57,60,64),(57,60,64),(53,57,60),(55,59,62))[q],.9,.3)
    ch=sv+np.stack([lp(c,650) for c in qs])
    # LINEに送ってから：明るい4つ打ち
    for bar in range(4):
        root,ns=CH[bar];t0=DROP+bar*4*B
        for s in(0,.75,1.5,2.5,3.25):chord(t0+s*B,ns,.42,.17)
        for q in range(8):
            n=int(B*.45*R);x=np.arange(n)/R;put(ch,t0+q*B/2,.19*np.sin(2*np.pi*hz(root-(12 if q%2==0 and root>43 else 0))*x)*np.exp(-x*4)*np.minimum(1,x*300))
        for q in range(4):
            put(dr,t0+q*B,kick());put(dr,t0+(q+.5)*B,hat());put(dr,t0+(q+.25)*B,hat()*.4)
            if q%2:put(dr,t0+q*B,clap())
    for s,m in ME:bell(DROP+s*B,m,.12,.25);bell(DROP+(s+.75)*B,m,.03,-.5)
    chord(END,(48,60,64,67,72,76),1.7,.2);put(dr,END,kick());put(dr,END,clap())
    for q,m in enumerate((84,88,91,96)):bell(END+q*.09,m,.09,.2)
    duck=np.ones(N)   # 太鼓に合わせて少しへこませる
    for q in range(16):
        i=int((DROP+q*B)*R);n=int(B*.6*R);duck[i:i+n]=np.minimum(duck[i:i+n],.45+.55*np.linspace(0,1,n))
    o=ch*duck+dr*.8;o*=np.minimum(1,(D-np.arange(N)/R)/.7)
    return o/np.abs(o).max()
