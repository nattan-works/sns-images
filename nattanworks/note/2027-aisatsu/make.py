# 2027年の新年のあいさつの見出し画像。字と日の丸だけ（クレジットなし）
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import random
S=2; W,H=1280*S,670*S
D='/usr/share/fonts/opentype/noto/'
def f(n,s): return ImageFont.truetype(D+n,s*S,index=0)
assert 'JP' in f('NotoSerifCJK-Bold.ttc',10).getname()[0]
# 朝焼けのグラデーション
top=(250,226,196); bot=(253,246,233)
g=Image.new('RGB',(1,H))
for y in range(H):
    t=y/H; g.putpixel((0,y),tuple(round(a+(b-a)*t) for a,b in zip(top,bot)))
im=g.resize((W,H))
cx,cy,r=W//2,H//2-6*S,292*S
glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((cx-r-30*S,cy-r-30*S,cx+r+30*S,cy+r+30*S),fill=120)
im.paste(Image.new('RGB',(W,H),(246,170,120)),(0,0),glow.filter(ImageFilter.GaussianBlur(50*S)))
# 日の出
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255)
sg=Image.new('RGB',(1,H))
for y in range(H):
    t=min(1,max(0,(y-cy+r)/(2*r))); sg.putpixel((0,y),tuple(round(a+(b-a)*t) for a,b in zip((196,42,36),(222,84,52))))
im.paste(sg.resize((W,H)),(0,0),m)
# 左右のかすみ
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
def kasumi(x0,x1,y,h,a): d.rounded_rectangle((x0*S,y*S,x1*S,(y+h)*S),h*S//2,fill=(255,252,245,a))
for x0,x1,y,h,a in [(-60,300,176,30,235),(40,350,206,30,235),(-60,210,236,30,235),(960,1340,412,30,235),(900,1230,442,30,235),(1050,1340,472,30,235)]: kasumi(x0,x1,y,h,a)
im=Image.alpha_composite(im.convert('RGBA'),ov); d=ImageDraw.Draw(im)
def c(y,t,font,fill,dx=0):
    d.text((W/2+dx*S,y*S),t,font=font,fill=fill,anchor='mm')
w=(255,250,240)
c(128,'2027',f('NotoSerifCJK-Bold.ttc',30),(255,222,170))
B=f('NotoSerifCJK-Bold.ttc',76)
c(228,'やってはやめ、',B,w,16); c(326,'やってはやめ。',B,w,16)
M=f('NotoSansCJK-Bold.ttc',32)
c(428,'そんなわたしの、',M,w,8); c(478,'あけましておめでとう',M,w)
c(560,'なったん',f('NotoSansCJK-Bold.ttc',20),(255,222,170))
im=im.convert('RGB').resize((1280,670),Image.LANCZOS)
im.save('header.png'); im.save('header.jpg',quality=93)
