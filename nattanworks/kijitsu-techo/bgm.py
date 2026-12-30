"""自作の曲（歌なし・ほかの曲のメロディーは使っていない）。お正月らしい、はじく弦の音＋明るい4つ打ち。1拍0.5秒"""
import numpy as np
from scipy.signal import butter,sosfilt
R=48000;D=9.0;B=.5;N=int(D*R);rng=np.random.default_rng(5);hz=lambda m:440*2**((m-69)/12)
f2=lambda x,f,k:sosfilt(butter(2,f,k,fs=R,output='sos'),x)
def string(m,l=.9):   # 弦をはじく音
    p=int(R/hz(m));n=int(l*R);b=rng.uniform(-1,1,p);b=np.convolve(b,[.25,.5,.25],'same');o=np.empty(n)
    for i in range(0,n,p):o[i:i+p]=b[:min(p,n-i)];b=.497*(b+np.roll(b,1))
    return o*np.minimum(1,np.arange(n)/60)*np.exp(-np.arange(n)/R*2.2)
def make():
    ch=np.zeros((2,N));dr=np.zeros(N)
    def put(x,t,s,p=0):
        i=int(t*R)
        if i>=N:return
        s=s[:N-i]
        if x.ndim==1:x[i:i+len(s)]+=s
        else:x[0,i:i+len(s)]+=s*(1-max(0,p));x[1,i:i+len(s)]+=s*(1+min(0,p))
    x=np.arange(int(.35*R))/R;kick=.75*np.sin(2*np.pi*(48*x+9*(1-np.exp(-x*28))))*np.exp(-x*9)
    def ns(l,f,d,v):y=np.arange(int(l*R))/R;return f2(rng.normal(size=len(y)),f,'high')*np.exp(-y*d)*v
    for i,m in enumerate((62,66,69,74,78,81)):put(ch,i*.06,string(m)*.5,(-1)**i*.3)
    put(ch,.5,string(86)*.5);put(ch,.75,string(81)*.5)
    for i,m in enumerate((81,78,74)):put(ch,1+i*.25,string(m)*.4)          # めくって、だんだん下がる
    for i in range(10):put(ch,1.7+i*.085,string(86-i*2,.25)*.28)
    for i,m in enumerate((57,56,54)):put(ch,2.5+i*.2,string(m)*.55);put(dr,2.64+i*.2,kick*.6)
    put(ch,3.5,sum(string(m,1.1) for m in(50,62,66,69,74))*.4);put(dr,3.5,kick)
    y=np.arange(int(.5*R))/R;put(dr,4.0,f2(rng.normal(size=len(y)),2500,'high')*.14*(y/.5)**2)
    CH=[(50,(62,66,69)),(45,(61,64,69)),(47,(62,66,71)),(43,(62,67,71)),(50,(62,66,69))]
    for q in range(9):
        t=4.5+q*B;r,ns3=CH[min(q//2,4)];put(dr,t,kick);put(dr,t+B/2,ns(.05,7500,90,.1));put(dr,t+B/4,ns(.05,7500,90,.04))
        if q%2:put(dr,t,ns(.2,1200,24,.17))
        for h in(0,.5):
            n=int(B*.45*R);z=np.arange(n)/R;put(ch,t+h*B,.24*np.sin(2*np.pi*hz(r)*z)*np.exp(-z*4)*np.minimum(1,z*300))
        for h in(.5,.75):
            for k,m in enumerate(ns3):put(ch,t+h*B,string(m,.35)*.2,(-.4,0,.4)[k])
    for s,m in[(0,81),(.5,86),(1,88),(1.5,86),(2,85),(2.75,81),(3.25,83),(4,86),(4.5,90),(5,88),(5.5,86),(6,88),(6.5,90),(7,93),(7.5,90),(8,86),(8.5,81)]:
        put(ch,4.5+s*B,string(m)*.5,.2);put(ch,4.5+(s+.75)*B,string(m,.4)*.12,-.5)
    o=ch+dr*.8;o*=np.minimum(1,(D-np.arange(N)/R)/.02);return o/np.abs(o).max()
