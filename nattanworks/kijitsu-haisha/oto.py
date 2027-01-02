"""曲と効果音。楽器と仕上げは ../kijitsu-techo/oto.py の関数（FluidR3 GM、MIT）。曲は新しく作ったもの（イ短調→ハ長調、しのび足のベースとマリンバ、1拍0.5秒）"""
import numpy as np
from scipy.io import wavfile
s=open('../kijitsu-techo/oto.py').read().replace('D=9.0;','D=16.2;').split("if __name__")[0];exec(s)
T1,T2,T3,T4=2.6,5.0,7.8,15.8;TQ=11.9
def buru():   # スマホのブルッ
    n=int(.42*R);x=np.arange(n)/R;return np.sign(np.sin(2*np.pi*165*x))*np.minimum(1,x*60)*np.minimum(1,(.42-x)*30)*(.7+.3*np.sin(2*np.pi*24*x))
def fxs():
    o=np.zeros((2,N))
    for t in(.05,1.0,T3+.18):lay(o,bp(buru(),120,900),t,.5)
    for t in(T1,T2):lay(o,whoosh(.2),t-.08,.3)
    f=fx(o,HighpassFilter(110))*.42
    gl=inst(9,[(t,m,.5,110) for a in(.05,T3+.18) for t,m in((a,81),(a+.13,88))],72,hum=0)
    wb=inst(115,[(TQ+.3,79,.2,110),(TQ+1.2,83,.2,104),(T1+.3,76,.2,108),(T2+.08,79,.2,112)],hum=0);mb=inst(12,[(T2+.08,84,.3,104),(T2+.18,88,.3,110)],hum=0)
    tk=inst(116,[(T3+1.2,42,1.2,125)],hum=0);pz=inst(45,[(T3+1.2,45,.5,118),(T3+1.2,51,.5,112)],hum=0)
    bk=inst(115,[(TQ+1.1,70,.15,90),(TQ+2.7,67,.15,84),(T3+2.3,70,.15,90),(T3+3.0,67,.15,84)],hum=0)
    return f+rms(gl,-25)+rms(wb,-25)+rms(mb,-25)+rms(tk,-21)+rms(pz,-23)+rms(bk,-28)
def kyoku():
    bs,mr,ep,dr=[],[],[],[]
    C=[(0,45,(60,64,69)),(2,43,(59,62,67)),(4,41,(60,65,69)),(5,48,(64,67,72)),(7,43,(62,67,71)),(8,45,(60,64,69)),(10.5,41,(60,65,69)),(12,48,(64,67,72)),(14,41,(60,65,69)),(15,40,(59,62,68))]
    c=lambda t:[x for x in C if x[0]<=t+1e-6][-1]
    stop=lambda t:T3+1.05<t<T3+2
    for q in range(66):
        t=q*.25
        if stop(t) or t>=T4:continue
        _,r,m=c(t);mae=T2<=t<T3
        if q%4==0:bs.append((t,r,.18,108));dr.append((t,36,.1,92))
        if q%4==2:bs.append((t,r+7,.15,94));dr.append((t,37,.1,86))
        if q%2:dr.append((t,42,.08,46))
        if q%4 in((1,3) if not mae else (0,1,3)):mr.append((t,m[(q//2)%3]+(12 if mae else 0),.18,92))
        if mae and q%4==2:ep+=[(t,x,.2,84) for x in m]
    M=lambda p,n,db,pan=64,**k:rms(inst(p,n,pan,**k),db)
    return M(32,bs,-19)+M(12,mr,-22,76)+M(4,ep,-25,54)+M(0,dr,-24,drum=True)
y=shiage(kyoku(),fxs());wavfile.write('/tmp/oto-haisha.wav',R,(y.T*32767).astype('int16'));print('音量',round(pyloudnorm.Meter(R).integrated_loudness(y.T),1))
