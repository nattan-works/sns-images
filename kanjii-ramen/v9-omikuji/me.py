# ぐるちゃんの目の色を変える（黒目の中の黒い点・光・ふちはそのまま）
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
def iro(im,es,col):
    S=6;A=np.array(im.convert('RGB')).astype(float);C=np.array(col,float)
    for cx,cy,a,b,lx,ly in es:               # 中心、長い半径、短い半径、長い向き
        t=math.atan2(ly,lx);R=int(a+4);x0,y0=int(cx)-R,int(cy)-R;L=Image.new('L',(2*R*S,2*R*S),0)
        P=[((cx-x0+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t))*S,(cy-y0+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t))*S) for u in np.linspace(0,2*math.pi,90)]
        ImageDraw.Draw(L).polygon(P,fill=255);m=np.array(L.resize((2*R,2*R),Image.LANCZOS))/255.
        r=A[y0:y0+2*R,x0:x0+2*R];l=r.mean(2)
        dark=np.clip((l-32)/26,0,1);hi=1-np.clip((l-150)/40,0,1);w=(m*dark*hi)[...,None]
        g=np.clip((l-30)/85,0,1.08)[...,None];n=C*(.42+.68*g);r[...]=r*(1-w)+n.clip(0,255)*w
    return Image.fromarray(A.clip(0,255).astype('uint8'))
HACHI=(212,124,36);KOGE=(136,78,40);SUMIRE=(140,104,190)
P4=[(1100+393/6,2050+420/6,150/6,64/6,95,-280),(1100+1042/6,2050+682/6,142/6,82/6,135,-255)]
Z=lambda x0,y0,l:[(x0+cx/5,y0+cy/5,a/5,b/5,lx,ly) for cx,cy,a,b,lx,ly in l]
P1=Z(1100,1720,[(297,452,104,48,-12,207),(818,625,104,57,-32,210)])
P2=Z(200,2050,[(412,578,146,68,110,265),(784,340,142,42,90,272)])
P3=Z(310,2140,[(412,450,138,60,140,233),(690,260,130,41,118,240)])
if __name__=='__main__':      # はちみつ色に決定（12/29 本人）。1つの絵に1回だけ
    for f,p in(('0102_top',P1),('0102_metoo',P2),('0102_musubu',P3),('0102_omamori_ema',P4)):
        iro(Image.open(f'e/{f}.png').convert('RGB'),p,HACHI).save(f'e/{f}.png')
