"""曲と効果音。楽器と仕上げは ../kijitsu-techo/oto.py の関数（FluidR3 GM、MIT）。曲は新しく作ったもの（ト短調→変ロ長調の、そろりと歩くハウス）"""
import numpy as np
from scipy.io import wavfile
s=open('../kijitsu-techo/oto.py').read().replace('D=9.0;','D=18.0;').split("if __name__")[0];exec(s)
CS,T1,TQ,X=(6.3,8.4,10.1),11.8,14.7,1.2   # X＝曲のゆっくりさ（1拍0.6秒＝100BPM）
def fxs():
    o=np.zeros((2,N))
    for q in range(3):lay(o,whoosh(.16),CS[q]-.04,.35,(-1)**q*.4)
    lay(o,whoosh(.25,False),T1-.03,.3)
    f=fx(o,HighpassFilter(150))*.5
    wb=inst(115,[(CS[q]+.16,72-q*3,.2,112) for q in range(3)],hum=0);tk=inst(116,[(CS[q]+.16,50-q*2,.4,110) for q in range(3)]+[(T1+1.1,44,.8,125)],hum=0)
    pz=inst(45,[(T1+1.1,55,.3,115),(T1+1.1,61,.3,110)],hum=0);mb=inst(12,[(0,79,.3,96),(.08,82,.3,100),(T1,79,.3,96),(T1+.08,82,.3,100),(TQ,74,.4,80),(TQ+.5,79,.5,84)],hum=0)
    return f+rms(wb,-25)+rms(tk,-24)+rms(pz,-22)+rms(mb,-23)
def kyoku():
    ep,bs,dr,pl=[],[],[],[];k=np.arange(int(.3*R))/R;kick=np.sin(2*np.pi*(46*k+5*(1-np.exp(-k*40))))*np.exp(-k*11);o=np.zeros((2,N))
    G=[(43,(58,62,65,69)),(39,(58,62,67,70)),(46,(57,62,65,70)),(41,(57,60,65,67))]
    C=[(q,)+c for q,c in enumerate(G*3+[G[0],G[1],(38,(57,60,66,69))])]
    gap=lambda t:T1+.9<t*X<T1+1.7      # 「え、」のあと、いっしゅん止まる
    for t0,r,ms in C:
        for h in(.25,.625,.875):
            t=t0+h
            if t<14.9 and not gap(t):ep+=[(t,m,.13,90) for m in ms]
        for h,z in((0,0),(.25,12),(.5,0),(.75,7)):
            t=t0+h
            if t<14.9 and not gap(t):bs.append((t,r+z,.14,104))
    for b in range(8):
        for h,m in((0,79),(.25,77),(.375,74),(.75,70),(1,72),(1.25,74),(1.625,67)):
            t=b*2+h
            if t<14.9 and not gap(t):pl.append((t,m,.14,98 if b%2==0 else 88))
    for q in range(30):
        t=q*.5
        if not gap(t):lay(o,kick,t*X,.3)
        for h,n,v in((.25,46,70),(.125,42,36),(.375,42,40)):
            if t+h<14.9 and not gap(t+h):dr.append((t+h,n,.1,v))
        if q%2 and not gap(t):dr.append((t,37,.1,100))
    M=lambda p,n,db,pan=64,**kw:rms(inst(p,[(t*X,m,l*X,v) for t,m,l,v in n],pan,**kw),db)
    return o+M(4,ep,-23,58)+M(32,bs,-19)+M(12,pl,-22,76)+M(45,[(t,m-12,l,v) for t,m,l,v in pl],-24,50)+M(0,dr,-24,drum=True)
y=shiage(kyoku(),fxs());wavfile.write('/tmp/oto-pack.wav',R,(y.T*32767).astype('int16'));print('音量',round(pyloudnorm.Meter(R).integrated_loudness(y.T),1))
