import cv2,numpy as np
im=cv2.imread('/home/claude/kanjii-ramen/apps/web/public/character/kanjii-3.png')
im=cv2.resize(im,(1000,1000),interpolation=cv2.INTER_AREA)
f=im.astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2]
yy,xx=np.mgrid[0:1000,0:1000].astype(np.float32)
C=np.array([36,54,196],np.float32)
P=np.array([112,128,242],np.float32)
L=np.array([14,14,62],np.float32)     # outline brown
R=np.array([24,24,200],np.float32)
gr=g/np.maximum(r,1);br=b/np.maximum(r,1)
yel=np.clip((gr-br-.13)/.12,0,1)
red=np.clip((.80-gr)/.25,0,1)*(1-yel)
u=(xx-495)/375;top=399+15*u*u;bot=842-60*u*u
body=np.clip((yy-top)/2,0,1)*(yy<=bot)*((xx>105)&(xx<885))
k=(.13*np.clip(np.abs(u),0,1)**3+.08*np.clip((yy-560)/280,0,1)**2)[...,None]; shade=1-k*np.array([1.6,1.6,1.6],np.float32)
cream=C*shade
def blend(a,c,m): return a*(1-m[...,None])+c*m[...,None]
dark=np.clip((135-r)/40,0,1)
bl=np.clip((gr-.22)/.3,0,1)
face=((xx>225)&(xx<765)&(yy>440)&(yy<665))
bl=bl*cv2.GaussianBlur(face.astype(np.float32),(0,0),6)
tgt=blend(cream,P*shade,bl*.7); tgt=blend(tgt,np.broadcast_to(L,f.shape),dark)
out=blend(f,tgt,red*body)
def poly(p,s=1.5):
    m=np.zeros((1000,1000),np.float32);cv2.fillPoly(m,[np.array(p,np.int32)],1.);return cv2.GaussianBlur(m,(0,0),s)
hl=(gr<.86)&(((xx<232)&(yy>415)&(yy<550)&(xx>135))|((xx<275)&(xx>150)&(yy>635)&(yy<745)&(xx-150<(yy-600))))
hi=np.clip((gr-.3)/.2,0,1)*hl*(1-dark)*(xx<205+70*(yy>630))
out=blend(out,cream,cv2.dilate(hl.astype(np.float32)*(r>150)*body*(xx<205+70*(yy>630)),np.ones((3,3)))*body)
out=blend(out,np.broadcast_to(np.array([120,130,235],np.float32),f.shape),hi*body*.7)
for p in ([(245,515),(318,515),(318,540),(300,562),(245,562)],[(670,515),(745,515),(745,562),(690,562),(670,540)]):
    out=blend(out,cream,poly(p,3))
# eyebrows: lift, clean, put back smaller and brown
bg=np.where((yy<top)[...,None],R,cream)
brows=[]
for x0,x1 in((195,452),(536,790)):
    s=np.s_[384:520,x0:x1]
    a=np.clip((gr-.45)/.25,0,1)[s]*np.clip((r[s]-120)/60,0,1)
    a[:14][:, :]=a[:14]*(yy[s][:14]>390)
    n,l,st,_=cv2.connectedComponentsWithStats((a>.35).astype(np.uint8))
    k=1+np.argmax(st[1:,4]); keep=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3)));a=a*keep
    brows.append((a,f[s].copy(),x0,x1))
    M=np.zeros((1000,1000),np.float32);M[s]=cv2.dilate(keep,np.ones((13,13)))
    M*=(yy>400)|(M>0)
    lim=(yy<474)|((xx<312) if x0<400 else (xx>678))
    out=blend(out,bg,cv2.GaussianBlur(M*lim,(0,0),1.2))
for a,c,x0,x1 in brows:
    w,h=int((x1-x0)*.62),int(136*.55)
    a2=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);c2=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA)
    lum=c2.mean(-1,keepdims=True)/235
    col=np.array([36,52,86],np.float32)*np.clip(lum,.6,1.05)**1.6
    cx=(x0+x1)//2+(18 if x0<400 else -18);X=cx-w//2;Y=418
    out[Y:Y+h,X:X+w]=blend(out[Y:Y+h,X:X+w],col,a2)
# beard off
pb=poly([(436,650),(560,650),(585,672),(612,690),(618,800),(570,1000),(415,1000),(368,800),(362,690),(405,672)],1.2)
fill=out.copy()
fill[:]=cream
for y in range(800,1000):
    l0,r0=405,612
    t=np.clip((np.arange(1000)-l0)/(r0-l0),0,1)
    sag=5*(1-(2*t-1)**2)
    ys=np.clip(y-sag,0,999).astype(int)
    row=out[ys,l0]*(1-t)[:,None]+out[ys,r0]*t[:,None]
    use=(y>bot[y])[:,None]
    fill[y]=np.where(use,row,cream[y])
nob=blend(out,fill,pb)
cv2.imwrite('A.png',np.clip(nob,0,255).astype(np.uint8))

s=np.s_[645:985,362:618]
al=(np.clip((gr-.5)/.2,0,1)*np.clip((gr-br-.05)/.1,0,1)*pb)[s]; al=al*(cv2.GaussianBlur(al,(0,0),4)>.3)
H=125;W=190
al2=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA);c2=cv2.resize(f[s],(W,H),interpolation=cv2.INTER_AREA)
X=498-W//2;Y=648
pass
# cream band with raimon (square spiral), wrapped round the bowl
S=4;T=100*S;n=22
tex=np.zeros((T,T*n),np.uint8)
sp=[(12,88),(12,12),(88,12),(88,72),(34,72),(34,34),(66,34),(66,52)]
for i in range(n):
    p=[((x if i%2==0 else 100-x)*S+i*T,y*S) for x,y in sp]
    cv2.polylines(tex,[np.array(p,np.int32)],False,255,10*S,cv2.LINE_8)
tex=cv2.GaussianBlur(tex,(0,0),4)
y0=334+13*u*u;y1=397+15*u*u
v=(yy-y0)/(y1-y0)
a=np.arcsin(np.clip(u*.985,-1,1))/np.pi+.5
pv=(v-.17)/.66
pat=cv2.remap(tex,(a*(T*n-1)).astype(np.float32),(pv*(T-1)).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255
inside=((xx>121)&(xx<870)).astype(np.float32)
bm=np.clip((yy-y0)/1.5,0,1)*np.clip((y1-yy)/1.5,0,1)*cv2.GaussianBlur(inside,(0,0),.8)
cr=np.array([218,236,247],np.float32)*(1-.16*np.abs(u)**3)[...,None]
band=blend(cr,np.array([30,32,176],np.float32)+0*f,pat)
D=blend(nob,band,bm)
# eyebrows sit in front of the band edge is not needed: they start lower

# white lip and white foot, as on the real bowls
def whiten(D,zone):
    r2=D[...,2];q=D[...,1]/np.maximum(r2,1);qb=D[...,0]/np.maximum(r2,1)
    m=np.clip((.72-q)/.2,0,1)*(np.abs(q-qb)<.14)*zone
    sh=np.clip(r2/205,.5,1.05)[...,None]**.5
    w=np.array([216,233,245],np.float32)*sh
    dk=np.clip((125-r2)/35,0,1)
    w=blend(w,np.broadcast_to(np.array([52,72,112],np.float32),D.shape),dk)
    return blend(D,w,m)
D=whiten(D,(yy<y0+3)&(yy>296)&(xx>108)&(xx<884))
D=whiten(D,(yy>bot-3)&(yy<905)&(xx>310)&(xx<668)&(yy>815))
D=np.clip(D,0,255).astype(np.uint8)
cv2.imwrite('ref_face.png',D)
