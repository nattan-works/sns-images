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
        g=np.clip((l-30)/85,0,1.25)[...,None];n=C*(.42+.68*g);r[...]=r*(1-w)+n.clip(0,255)*w
    return Image.fromarray(A.clip(0,255).astype('uint8'))
HACHI=(214,140,38);KOGE=(136,78,40);SUMIRE=(140,104,190)
P4=[(1100+393/6,2050+420/6,150/6,64/6,95,-280),(1100+1042/6,2050+682/6,142/6,82/6,135,-255)]
if __name__=='__main__':
    a=Image.open('e/0102_omamori_ema.png').convert('RGB');J='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
    from PIL import ImageFont
    o=Image.new('RGB',(1600,1720),'white');d=ImageDraw.Draw(o)
    for i,(n,c) in enumerate([('今（灰色）',None),('A はちみつ色',HACHI),('B こげ茶',KOGE),('C すみれ色',SUMIRE)]):
        b=(iro(a,P4,c) if c else a).crop((1040,1860,1520,2320)).resize((780,748),Image.LANCZOS);x,y=10+i%2*800,80+i//2*860
        o.paste(b,(x,y));d.text((x+390,y-38),n,font=ImageFont.truetype(J,46),fill=(30,30,40),anchor='mm')
    o.save('/home/claude/work/guru_me_no_iro.png')
