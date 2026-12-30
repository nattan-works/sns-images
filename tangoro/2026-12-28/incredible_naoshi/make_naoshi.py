import numpy as np,os,sys,asyncio
from PIL import Image
from playwright.sync_api import sync_playwright
L=lambda i:np.asarray(Image.open(f'f/{i:04d}.png').convert('RGB')).astype(np.float32)
z=L(1)
Y0,Y1=333,701;X0,X1=0,1080
# 模様：下のきれいな所から、位相を合わせて写す（題のすぐ下の行で合わせる）
ref=z[712:760,130:900];ref=ref-ref.mean((1,),keepdims=True)
best=None
for y in range(1240,1430):
  for x in range(0,1):
    c=z[y:y+48,130:900];c=c-c.mean((1,),keepdims=True);e=np.abs(c-ref).mean()
    if best is None or e<best[0]: best=(e,y)
print(best); yb=best[1]
P=[(np.abs((z[1190:1390,130:900]-z[1190:1390,130:900].mean(1,keepdims=True))-(z[1190+d:1390+d,130:900]-z[1190+d:1390+d,130:900].mean(1,keepdims=True))).mean(),d) for d in range(20,190)];P.sort();print(P[:4]);per=[d for e,d in P if e<P[0][0]*1.3];per=min(per)
bg=z.copy()
lo,hi=z[300:316,130:320].mean((0,1)),z[712:760,130:900].mean((0,1))
for y in range(Y0,Y1):
  s=yb+(y-712); 
  while s<1240:s+=per
  row=z[s,X0:X1].copy();m=z[s,130:900].mean(0);k=(y-Y0)/(Y1-Y0);bg[y]=row;bg[y,48:1032]+=(lo*(1-k)+hi*k)-m
Image.fromarray(bg.clip(0,255).astype(np.uint8)).save('bg.png')
F='/home/claude/w/node_modules/@fontsource/mochiy-pop-one/'
html=f'''<base href="file://{F}"><link rel=stylesheet href="index.css"><body style="margin:0;background:transparent"><div style="position:absolute;top:338px;width:1080px;text-align:center;font:400 118px/1.38 'Mochiy Pop One';color:#fff;-webkit-text-stroke:34px #14142b;paint-order:stroke fill;white-space:nowrap">知ってる単語に、<br><span style="color:#ffe600">何か付いてる。</span></div>'''
open('t.html','w').write(html)
with sync_playwright() as p:
  b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920));g.goto('file:///tmp/i/t.html');g.evaluate("document.fonts.load('40px \"Mochiy Pop One\"','知ってる単語に、何か付いてる。')");g.wait_for_timeout(800);g.screenshot(path='t.png',omit_background=True)
t=np.asarray(Image.open('t.png')).astype(np.float32);a=t[...,3:]/255;print('文字の範囲',np.argwhere(a[...,0]>.1).min(0),np.argwhere(a[...,0]>.1).max(0))
new=bg*(1-a)+t[...,:3]*a
D=new-z;D[:Y0]=0;D[Y1:]=0;
os.makedirs('o',exist_ok=True);R=(slice(330,690),slice(60,1000));N=342;e0=L(323)
sv=lambda i,x:Image.fromarray(x.clip(0,255).astype(np.uint8)).save(f'o/{i:04d}.png')
f35=L(35)+D
for i in range(1,N+1):
  f=L(i)
  if i<=35: f=f+D
  elif i<=39: f=f35
  elif i>=324:
    d=(z-e0)[R];k=float(((f-e0)[R]*d).sum()/(d*d).sum());k=min(1,max(0,k));f=f+D*k
  sv(i,f)
