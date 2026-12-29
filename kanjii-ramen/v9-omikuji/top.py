# 1/2 おみくじ：最初の1枚。python3 top.py 出力.png [nomoji]
import sys,os
import numpy as np
from PIL import ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_top.png').convert('RGB')
k=s.width/1080*1/1.05;w=round(1080*s.width/1080)
B=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
Q=4;big=(1080*Q,1920*Q)
def soft(im):return im.resize((1080,1920),Image.LANCZOS)
# 1) 黒目を正面（カメラ）へ。拡大図の座標（370,1060 から4倍）で書く
E=lambda x,y:((x-720)/4+370,y/4+1060)
o=B.copy()
for (bx0,by0,bx1,by1),(dx,dy) in(((976,226,1064,342),(-62,-14)),((1288,146,1366,254),(34,-26))):
    p0,p1=E(bx0,by0),E(bx1,by1);box=tuple(map(round,p0+p1))
    pu=B.crop(box);m=Image.new('L',(pu.width*4,pu.height*4),0);ImageDraw.Draw(m).ellipse((14,10,pu.width*4-14,pu.height*4-10),fill=255);m=m.resize(pu.size,Image.LANCZOS)
    L=Image.new('L',big,0);x0,y0,x1,y1=[v*Q for v in box];ImageDraw.Draw(L).ellipse((x0,y0,x1-(9 if dx<0 else 0),y1),fill=255);L=soft(L).filter(ImageFilter.GaussianBlur(.6))
    wh=Image.new('RGBA',o.size,(229,216,206,255));o.paste(wh,(0,0),L)
    o.paste(pu,(round(box[0]+dx/4),round(box[1]+dy/4)),m)
# 2) おみくじの紙。指のうしろまで通す（拡大図の座標 600,950 から3倍）
Z=lambda x,y:((x/3+600)*Q,(y/3+950)*Q)
T=[(68,45),(528,32),(504,1106),(470,1086),(400,1068),(340,1059),(290,1060),(262,1070),(249,1090),(250,1118),(262,1138),(200,1150),(187,1170),(184,1195),(192,1222),(205,1236),(192,1255),(190,1285),(205,1308),(212,1318),(60,1332)]
pm=Image.new('L',big,0);ImageDraw.Draw(pm).polygon([Z(*p) for p in T],fill=255)
rng=np.random.default_rng(2);gy,gx=np.mgrid[0:1920,0:1080];g=1-.05*np.clip((gy-960)/420,0,1)-.03*np.clip((gx-618)/150,0,1)
pa=np.stack([(np.full(g.shape,c)*g+rng.normal(0,1.5,g.shape)) for c in(252,248,238)],2).clip(0,255).astype('uint8')
paper=Image.fromarray(pa).convert('RGBA')
sh=Image.new('L',big,0);ImageDraw.Draw(sh).line([Z(*p) for p in T[2:20]],fill=150,width=34*Q//4,joint='curve');sh=soft(sh).filter(ImageFilter.GaussianBlur(5))
paper.paste((120,80,60,255),(-3,-4),sh)            # 指の影
o.paste(paper,(0,0),soft(pm))
l=Image.new('RGBA',big,(0,0,0,0));d=ImageDraw.Draw(l);ln=dict(fill=(62,44,40,255),width=int(2.4*Q),joint='curve')
d.line([Z(*p) for p in[T[20],T[0],T[1],T[2]]],**ln);d.line([Z(*T[19]),Z(*T[20])],**ln)
N='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc';S='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
f=lambda p,n:ImageFont.truetype(p,int(n*Q));INK_=(44,32,36,255)
t=Image.new('RGBA',big,(0,0,0,0));dt=ImageDraw.Draw(t)
dt.text(Z(296,160),'おみくじ',font=f(S,33),fill=INK_,anchor='mm');dt.line([Z(96,226),Z(496,226)],fill=INK_,width=2*Q)
dt.text(Z(296,428),'凶',font=f(S,122),fill=(206,16,30,255),anchor='mm')
for i,h in enumerate(['願望','旅行','待人','商売','健康','失物']):          # 本物の紙らしく、小さい字をたてに
    x=452-i*66
    for j,c in enumerate(h):dt.text(Z(x,866+j*40),c,font=f(N,12.5),fill=INK_,anchor='mm')
    n=[4,4,3,8,9,9][i]
    for j in range(n):
        if x>230 and 866+88+j*22>1030:break
        dt.line([Z(x+(-6 if j%3 else 5),948+j*22),Z(x+(7 if j%2 else 2),956+j*22)],fill=(90,74,72,255),width=int(1.4*Q))
l.alpha_composite(t.rotate(1.1,Image.BICUBIC,center=Z(296,500)));o.alpha_composite(soft(l))
if 'nomoji' not in sys.argv:
    # 紙と言葉をつなぐ札
    tag=Image.new('RGBA',(300*Q,90*Q),(0,0,0,0));dg=ImageDraw.Draw(tag);dg.rounded_rectangle((10*Q,12*Q,290*Q,78*Q),16*Q,fill=(214,18,32,255),outline=W+(255,),width=5*Q)
    dg.text((150*Q,47*Q),'= BAD LUCK',font=ImageFont.truetype(F2,52*Q),fill=W,anchor='mm')
    tag=tag.rotate(4,Image.BICUBIC,expand=True).resize((236,round(236*tag.rotate(4,expand=True).height/tag.rotate(4,expand=True).width)),Image.LANCZOS)
    o.alpha_composite(tag,(700-tag.width//2,1194-tag.height//2))
    put(o,word('POV: YOU SMILED',F2,138,W,W,0,K,17,K,10,860),540,322,3)
    put(o,word('FOR A PHOTO... WITH YOUR',F2,100,YT,YB,0,K,15,K,9,860),540,452,3)
    put(o,word('BAD LUCK',F2,300,(255,58,52),(206,10,26),14,W,34,K,20,900),540,646,3)
o.convert('RGB').save(sys.argv[1])
