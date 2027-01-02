# 1/8 お茶 v4：かんじいのおなかを少し出す（本人 1/2）。python3 onaka.py 文字なし.png 出力.png [強さ]
# うでの下のセーターとカメラだけを切り取って右へふくらませ、机の上に重ねる。0クレジット。座標は3倍の絵（左下480x440）
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from scipy.interpolate import PchipInterpolator as P
o=Image.open(sys.argv[1]).convert('RGB');B=(0,1480,480,1920);k=float(sys.argv[3]) if len(sys.argv)>3 else .85
im=np.array(o.crop(B).resize((1440,1320),Image.LANCZOS)).astype(np.float32);h,w=im.shape[:2]
Y,X=np.mgrid[0:h,0:w].astype(np.float32);ys=np.arange(h)
S=P([0,440,515,600,700,850,1000,1100,1319],[1010,868,842,812,775,718,674,648,648])(ys)      # 今の机のふち
sh=k*P([0,400,450,515,600,700,800,900,1000,1060,1319],[60,80,110,150,190,224,236,210,160,120,120])(ys)
# ふくらみ：左は動かさず、カメラの所は形を保って横へずらす
sh2=sh[:,None];x0,x1=70.,450.
xs=np.linspace(0,1440,1441);u=np.clip((xs-x0)/(x1-x0),0,1);e=u*u*(3-2*u)
mx=np.empty((h,w),np.float32)
for y in range(h): mx[y]=np.interp(np.arange(w),xs+e*sh[y],xs)
Sy=S[:,None].astype(np.float32);mx=np.minimum(mx,Sy-7)
arm=P([0,105,385,500,650,820,845,1065,1190,1439],[300,338,452,478,500,517,515,385,300,120])(np.arange(w))
my=np.maximum(Y,np.where(mx>420,arm[mx.astype(int).clip(0,844)]+12,0)).astype(np.float32);mx=np.minimum(mx,S[my.astype(int).clip(0,h-1)[:, :], ]-7).astype(np.float32)
# カメラは曲げない：先にぬいて、あとで形のまま横へずらして乗せる
cam=Image.new('L',(w,h),0);ImageDraw.Draw(cam).polygon([(452,400),(499,400),(503,514),(514,548),(540,540),(590,528),(588,518),(624,505),(660,470),(780,470),(783,517),(797,628),(775,709),(526,800),(466,772),(444,586),(456,548)],fill=255)
cam=np.array(cam);hole=cv2.dilate(cam,np.ones((13,13)))
fl=cv2.inpaint(im.clip(0,255).astype('uint8'),hole,9,cv2.INPAINT_TELEA).astype(np.float32);fl[hole>0]=cv2.GaussianBlur(fl,(0,0),8)[hole>0]
W=cv2.remap(fl,mx,my,cv2.INTER_CUBIC)
# 形：うでの下の線・すそ・新しいふち
hemx=np.array([0,60,150,240,330,480,570,674]);hemy=np.array([1010,1092,1128,1146,1150,1118,1076,1008])
hem=P(np.r_[hemx,1440],np.r_[hemy,780])
R=(S+sh)[:,None]
m=((Y>arm[None,:]+2)&(Y<hem(np.minimum(mx,673)))&(X<R)).astype(np.float32)
m[:,:75]=0
# 影：おなかの右のふちと、うでの下
d=R-X;sd=np.clip(1-d/95,0,1)**.8*.17+np.clip(1-(Y-arm[None,:])/60,0,1)*np.clip((X-800)/60,0,1)*.15
W=W*(1-sd[:,:,None]*np.array([.75,1.,1.25]))
cs=int(165*k/.85);ca=np.roll(cv2.GaussianBlur(cam.astype(np.float32)/255,(0,0),1.2),cs,1);ci=np.roll(im,cs,1)
csh=np.roll(np.roll(cv2.GaussianBlur(cam.astype(np.float32)/255,(0,0),9),cs+12,1),12,0);W=W*(1-.22*csh[:,:,None]*np.array([.75,1.,1.2]))
ca=ca[:,:,None];W=W*(1-ca)+ci*ca
# 机に落ちる影
sm=cv2.GaussianBlur(np.roll(np.roll(m,26,1),16,0),(0,0),13);tab=((X>S[:,None]+2)&(Y<1140)).astype(np.float32)
out=im*(1-(.30*sm*tab*(Y>arm[None,:]))[:,:,None]*np.array([.7,1.,1.25]))
a=cv2.GaussianBlur(m,(0,0),1.2)[:,:,None];out=out*(1-a)+W*a
# 線
L=Image.new('L',(w*2,h*2),0);D=ImageDraw.Draw(L);pt=[(float(R[y,0]),y) for y in range(440,1320) if y>arm[min(w-1,int(R[y,0]))]+1 and y<hem(673.)+1]
D.line([(x*2,y*2) for x,y in pt],fill=255,width=10,joint='curve')
ex,ey=pt[-1];sx=674+sh[int(ey)]
b=[(x+float(np.interp(x,xs,e))*sh[int(hem(x))],float(hem(x))) for x in range(560,674)]
D.line([(x*2,y*2) for x,y in b]+[(ex*2,ey*2)],fill=255,width=10,joint='curve')
l=np.array(L.resize((w,h),Image.LANCZOS)).astype(np.float32)[:,:,None]/255;out=out*(1-l)+np.array([38,22,18])*l
t=Image.fromarray(out.clip(0,255).astype('uint8')).resize((480,440),Image.LANCZOS)
mk=Image.new('L',(480,440),0);c=np.abs(out-im).max(2)>1.5;c=cv2.dilate(c.astype('uint8')*255,np.ones((9,9)));mk=Image.fromarray(c).resize((480,440)).filter(ImageFilter.GaussianBlur(1))
o.paste(t,B[:2],mk);o.save(sys.argv[2])
