# 記念写真のコラージュ。kinen_shashin/ に写真を足して python3 collage.py を動かすだけで、並べ直して壁紙も作り直す
# 写真は番号順でなくてよい（いちばん大きく見える並びを選ぶ）。クレジット不要
import os,glob,sys,math,random,itertools
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/'
fs=sorted(sys.argv[2:] or [f for f in glob.glob(D+'kinen_shashin/*') if f.lower().endswith(('.png','.jpg','.jpeg'))])
OUT=sys.argv[1] if len(sys.argv)>1 else ''      # 試し用の出力先（空なら本番）
X,Y,W,H=502,398,345,400                          # 壁紙(2560x1440)の中の額の場所と大きさ。左はX=500より左に出さない（ノートPCでアイコンの文字に重なる）
S=6;w,h=W*S,H*S;FR=15*S;PAD=9*S;GAP=7*S
ph=[Image.open(f).convert('RGB') for f in fs];n=len(ph);ar=[p.width/p.height for p in ph]
aw,ah=w-2*(FR+PAD),h-2*(FR+PAD)
B=max(.014*aw,.03*aw/math.sqrt(n))               # 写真の白いふち
def rows(o,cuts):
    r=[];a=0
    for c in (*cuts,n): r.append(o[a:c]);a=c
    return r
def rh(r,g): return (g-GAP*(len(r)-1)-2*B*len(r))/sum(ar[i] for i in r)
best=None
orders=itertools.permutations(range(n)) if n<=6 else [tuple(range(n))]
for o in orders:
    for k in range(n):
        for c in itertools.combinations(range(1,n),k):
            R=rows(o,c);hs=[rh(r,aw) for r in R]
            if min(hs)<=0: continue
            tot=sum(hs)+len(R)*3.2*B+GAP*(len(R)-1);s=min(1,ah/tot)
            area=[ar[i]*(q*s)**2 for r,q in zip(R,hs) for i in r]
            sc=sum(area)/(aw*ah)+.5*min(area)/(sum(area)/n)
            if best is None or sc>best[0]+1e-9: best=(sc,R,hs,s)
_,R,hs,s=best
rng=np.random.default_rng(5);random.seed(4)
# コルクの板
z=np.zeros((h,w,3),np.float32)+[236,205,164]
for sg,am in((2,9),(9,7)):
    t=np.asarray(Image.fromarray(np.clip(128+rng.normal(0,1,(h//2,w//2))*42,0,255).astype(np.uint8)).resize((w,h)).filter(ImageFilter.GaussianBlur(sg))).astype(np.float32);t-=t.mean();z+=(t/t.std()*am*.6)[...,None]
bd=Image.fromarray(np.clip(z,0,255).astype(np.uint8)).convert('RGBA')
def paste(im,cx,cy,sh=True):
    x,y=round(cx-im.width/2),round(cy-im.height/2)
    if sh:
        l=Image.new('L',(w,h));l.paste(im.getchannel('A').point(lambda v:v*80//255),(x+2*S//2,y+2*S));l=l.filter(ImageFilter.GaussianBlur(1.6*S))
        bd.paste(Image.new('RGBA',(w,h),(95,55,25,255)),(0,0),l)
    bd.alpha_composite(im,(max(x,0),max(y,0)))
tot=sum(q*s for q in hs)+len(R)*3.2*B
gy=min((ah-tot)/max(1,len(R)),GAP*2);y=FR+PAD+(ah-tot-gy*(len(R)-1))/2;k=0;pins=[]
for r,q in zip(R,hs):
    q*=s;cw=[ar[i]*q+2*B for i in r];g=GAP;x=FR+PAD+(aw-sum(cw)-g*(len(r)-1))/2
    for i,c in zip(r,cw):
        c_=Image.new('RGBA',(round(c),round(q+3.2*B)),(255,253,248,255))
        c_.paste(ph[i].resize((round(ar[i]*q),round(q)),Image.LANCZOS),(round(B),round(B)))
        ImageDraw.Draw(c_).rectangle((0,0,c_.width-1,c_.height-1),outline=(190,160,130,255),width=S//2)
        big=Image.new('RGBA',(c_.width+40,c_.height+40));big.paste(c_,(20,20))
        a=(1.6,-1.8,1.3,-1.2)[k%4]*(1 if len(r)>1 else .7);k+=1
        paste(big.rotate(a,Image.BICUBIC,expand=True),x+c/2,y+c_.height/2)
        pins.append((x+c/2,y+B*.7));x+=c+g
    y+=q+3.2*B+gy
d=ImageDraw.Draw(bd)
for j,(px,py) in enumerate(pins):
    r_=3.4*S;co=((222,75,62),(240,170,70),(120,175,160))[j%3]
    d.ellipse((px-r_+S,py-r_+S*1.4,px+r_+S,py+r_+S*1.4),fill=(150,115,85,255))
    d.ellipse((px-r_,py-r_,px+r_,py+r_),fill=co+(255,),outline=tuple(int(v*.62) for v in co)+(255,),width=S//2)
    d.ellipse((px-r_*.5,py-r_*.6,px,py-r_*.1),fill=(255,240,230,255))
# 木の額
a=np.asarray(bd.convert('RGB')).astype(np.float32).copy()
yy,xx=np.mgrid[:h,:w];e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))
in_=np.clip((e-FR)/(7*S),0,1);a*=(.80+.20*in_)[...,None]
m=e<FR;gr=np.asarray(Image.fromarray(rng.normal(0,1,(h,24)).astype(np.float32)).resize((w,h)));wd=(np.array([224,166,108])+gr[...,None]*4)*(1.07-.2*np.abs(e/FR-.35))[...,None]
a[m]=wd[m];im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);L=(128,82,48)
d.rectangle((0,0,w-1,h-1),outline=L,width=int(1.6*S));d.rectangle((FR,FR,w-FR,h-FR),outline=L,width=S)
for p in(((0,0),(FR,FR)),((w,0),(w-FR,FR)),((0,h),(FR,h-FR)),((w,h),(w-FR,h-FR))): d.line(p,fill=L,width=S)
# 壁に掛ける（ほかの額は元の絵のまま）。壁の日ざしを額にも重ねる
b=np.asarray(Image.open(D+'wallpaper_hitotema_2560x1440.png').convert('RGB')).astype(np.float32).copy()
l=Image.new('L',(2560,1440));ImageDraw.Draw(l).rectangle((X-6,Y+8,X+W-8,Y+H+8),fill=255)
sh=np.asarray(l.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)[...,None]/255*.24
wall=b[Y:Y+H,X:X+W].mean(2,keepdims=True);wall=np.clip(wall/wall.max(),.8,1)
b*=1-sh*np.array([.6,.85,1.])
b[Y:Y+H,X:X+W]=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)*wall
o=Image.fromarray(np.clip(b,0,255).astype(np.uint8));P=OUT or D
im.save(P+'collage.png');o.save(P+'wallpaper_collage_2560x1440.png');o.resize((1920,1080),Image.LANCZOS).save(P+'wallpaper_collage_1920x1080.png')
print(n,'枚',[[os.path.basename(fs[i]) for i in r] for r in R])
if not OUT: import runpy;runpy.run_path(D+'sumaho_collage.py')   # スマホ用も作り直す
