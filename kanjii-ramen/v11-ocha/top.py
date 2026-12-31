# 1/8 お茶：最初の1枚 v3。python3 top.py 出力.png [nomoji]
# 店内と後ろのお客さん＝写真（0108_shashin_moto）、かんじいたち3人だけマンガ（0108_sannin_moto。たて0.815倍で、のびを戻す）
import sys,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
D=Image.open(H+'e/0108_shashin_moto.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
F=Image.open(H+'e/0108_sannin_moto.png').convert('RGB').resize((2160,3130),Image.LANCZOS)
M=Image.open(H+'e/0108_sannin_mask.png').convert('L')
def poly(size,pts,blur=1,S=2):
    m=Image.new('L',(size[0]*S,size[1]*S),0);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
# 1) セーターの顔を、腕にかくれない高さへ（全部見える前の絵から切り取り）
z=lambda x,y:((x-1060)/2+250,y/2+1650)
box=(346,1760,620,2010);P=lambda pts:[(a-box[0],b-box[1]) for a,b in (z(*p) for p in pts)];sz=(box[2]-box[0],box[3]-box[1])
r=np.array(F.crop(box));old=np.array(poly(sz,P([(1268,470),(1318,366),(1400,360),(1496,370),(1496,300),(1600,278),(1662,302),(1674,372),(1698,400),(1712,480),(1722,700),(1600,706),(1578,664),(1430,650),(1320,552)]),0))
chest=np.array(poly(sz,P([(1240,440),(1276,496),(1320,540),(1432,644),(1566,650),(1604,698),(1740,684),(1716,520),(1686,400),(1640,190),(1240,190)]),.8)).astype(float)/255
tl=np.array(F.crop(tuple(map(round,(*z(1330,272),*z(1480,352)))))).astype(float);tl=np.concatenate([tl,tl[::-1]],0);tl=np.concatenate([tl,tl[:,::-1]],1)   # セーターの編み目をならべる
fill=np.tile(tl,(8,4,1))[:sz[1],:sz[0]]
k=((old/255.)*chest)[:,:,None];r=r*(1-k)+fill*k
A=Image.open(H+'e/0108_top_moto.png').convert('RGB').resize((2160,3840),Image.LANCZOS);a=lambda x,y:((x-1060)*360/560+280,(y-905)*380/590+2520)
q=[a(*p) for p in [(1148,1112),(1172,1068),(1178,1022),(1212,1003),(1262,1026),(1296,1046),(1316,1020),(1314,955),(1385,930),(1434,948),(1432,1008),(1452,1014),(1464,1050),(1487,1180),(1482,1260),(1456,1340),(1420,1392),(1290,1392),(1240,1340),(1188,1240)]]
x0,y0=min(p[0] for p in q)-6,min(p[1] for p in q)-6;x1,y1=max(p[0] for p in q)+6,max(p[1] for p in q)+6;b=tuple(map(round,(x0,y0,x1,y1)))
bowl=A.crop(b);bm=poly(bowl.size,[(p[0]-b[0],p[1]-b[1]) for p in q],.8);s=.74;ns=(round(bowl.width*s),round(bowl.height*s));bowl=bowl.resize(ns,Image.LANCZOS);bm=bm.resize(ns,Image.LANCZOS)
cx,by=z(1492,696);ox,oy=round(cx-box[0]-ns[0]/2),round(by-box[1]-ns[1])
L=Image.fromarray(r.clip(0,255).astype('uint8'));B=L.copy();B.paste(bowl,(ox,oy),bm);bb=np.array(B).astype(float);l=np.array(L).astype(float);r=l*(1-chest[:,:,None])+bb*chest[:,:,None]
F.paste(Image.fromarray(r.clip(0,255).astype('uint8')),box[:2])
# 2) 下半分：3人の絵。かべと蛇口は写真に入れかえる
OF=490;f=F.resize((1080,1565),Image.LANCZOS);m=M.resize((1080,1565),Image.LANCZOS)
o=Image.new('RGB',(1080,1920));o.paste(f,(0,OF))
k=.706;px=426-483*k;py=(660*.815+OF)-760*k      # 蛇口の板をぴったり重ねる
w=D.resize((round(1080*k),round(1920*k)),Image.LANCZOS)
# しずくを消す
dr=tuple(round(v*k) for v in (640,972,664,1030));pp=w.crop((dr[0]+22,dr[1],dr[2]+22,dr[3]));w.paste(pp,dr[:2],Image.new('L',pp.size,255).filter(ImageFilter.GaussianBlur(1)))
wl=Image.new('RGB',o.size);wl.paste(w,(round(px),round(py)))
reg=Image.new('L',o.size,0);ImageDraw.Draw(reg).rectangle((round(px)+24,0,round(px)+w.width-24,1100*.815+OF),fill=255);reg=np.array(reg.filter(ImageFilter.GaussianBlur(9))).astype(float)/255
pr=Image.new('L',o.size,0);pr.paste(m,(0,OF));pr=ImageChops.lighter(pr,poly(o.size,[(573,1402),(571,1364),(576,1354),(586,1353),(593,1361),(596,1402)],.6));pr=np.array(pr).astype(float)/255;pr=np.clip((pr-.12)/.6,0,1)
al=(reg*(1-pr))[:,:,None];o=Image.fromarray((np.array(o)*(1-al)+np.array(wl)*al).astype('uint8'))
# 湯のみと粉茶も写真に
s=.58;bx=(462,1622,792,1832);src=(596-(546-bx[0])/s,1810-(1789-bx[1])/s);cup=D.crop((round(src[0]),round(src[1]),round(src[0]+(bx[2]-bx[0])/s),round(src[1]+(bx[3]-bx[1])/s))).resize((bx[2]-bx[0],bx[3]-bx[1]),Image.LANCZOS)
g=np.array(o)[:,:,::-1].copy();mk=np.zeros((cup.height,cup.width),'uint8');cv2.rectangle(mk,(4,4),(cup.width-5,cup.height-5),255,-1)
o=Image.fromarray(cv2.seamlessClone(np.array(cup)[:,:,::-1].copy(),g,mk,((bx[0]+bx[2])//2,(bx[1]+bx[3])//2),cv2.NORMAL_CLONE)[:,:,::-1])
# 3) 上半分：写真のお客さんとレーン
U,CU=320,676
top=np.array(D.crop((0,0,1080,CU)));e=np.array(o);keep=e.copy()
wall=np.median(top[2:8,300:440],axis=(0,1));right=np.median(top[2:8,1040:1078],axis=(0,1))
gx=np.linspace(0,1,1080)[None,:,None];gy=np.linspace(1.03,1,U+10)[:,None,None];ext=(wall*(1-gx)+right*gx)*gy;ext=ext+np.random.default_rng(1).normal(0,1.6,ext.shape[:2])[:,:,None]
e[:U+10]=ext.clip(0,255)
t=top.astype(float);ramp=np.clip((np.arange(CU)-3)/16,0,1)[:,None,None];dk=(t.mean(2)<150)[:,:,None];ramp=np.where(dk,1,ramp)
base=np.vstack([ext[U:U+10],np.repeat(ext[-1:],CU-10,0)]);e[U:U+CU]=(base*(1-ramp)+t*ramp).clip(0,255)
yy=np.clip((np.arange(1920)-(U+CU-5))/5,0,1)[:,None,None];hat=pr.copy();hat[:,400:]=0;kk=np.maximum(yy,hat[:,:,None]);o=Image.fromarray((e*(1-kk)+keep*kk).astype('uint8')).convert('RGBA')
def word(t,w,top,bot,rings,cx,cy,rot=0):
    S=3;f0=ImageFont.truetype(H+'Anton.ttf',300);bb=f0.getbbox(t);f=ImageFont.truetype(H+'Anton.ttf',int(300*w*S/(bb[2]-bb[0])));bb=f.getbbox(t);p=50*S
    im=Image.new('RGBA',(bb[2]-bb[0]+2*p,bb[3]-bb[1]+2*p),(0,0,0,0));d=ImageDraw.Draw(im);xy=(p-bb[0],p-bb[1])
    for col,n in rings:
        d.text((xy[0],xy[1]+4*S),t,font=f,fill=col,stroke_width=n*S,stroke_fill=col);d.text(xy,t,font=f,fill=col,stroke_width=n*S,stroke_fill=col)
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text(xy,t,font=f,fill=255);h=im.height-2*p;g=np.clip((np.arange(im.height)-p)/h,0,1)[:,None,None]*np.ones((1,im.width,1));g=np.array(top)*(1-g)+np.array(bot)*g
    im.paste(Image.fromarray(g.astype('uint8')),(0,0),m);im=im.rotate(rot,Image.BICUBIC,expand=True);im=im.resize((im.width//S,im.height//S),Image.LANCZOS)
    o.alpha_composite(im,(round(cx-im.width/2),round(cy-im.height/2)))
K=(22,16,24)
if 'nomoji' not in sys.argv:
    word('I TRIED TO WASH MY HANDS.',800,(255,255,255),(240,240,240),[(K,12)],540,282)
    word('EVERYONE SCREAMED.',880,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,694,2)
o.convert('RGB').save(sys.argv[1])
