from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1280,670
src=Image.open('background-illustration.jpg').convert('RGB')
sw,sh=src.size
# scale to width W, crop vertically (keep a bit more of the bottom floor)
s=W*1.045/sw; im=src.resize((round(sw*s),round(sh*s)),Image.LANCZOS)
top=(im.height-H)//2+10
im=im.crop((30,top,30+W,top+H))
def f(path,size,idx=0): return ImageFont.truetype(path,size,index=idx)
BLK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
MED='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
import os
if not os.path.exists(MED): MED='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
assert 'JP' in f(BLK,10).getname()[0], f(BLK,10).getname()
# panel on the right
px0,py0,px1,py1=672,92,1232,578
shadow=Image.new('L',(W,H),0); ImageDraw.Draw(shadow).rounded_rectangle((px0+6,py0+14,px1+6,py1+14),28,fill=90)
shadow=shadow.filter(ImageFilter.GaussianBlur(18))
im.paste(Image.new('RGB',(W,H),(60,40,20)),(0,0),shadow)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
d.rounded_rectangle((px0,py0,px1,py1),28,fill=(251,245,236,252))
im=Image.alpha_composite(im.convert('RGBA'),ov)
d=ImageDraw.Draw(im)
ink=(30,27,24); sub=(74,67,60); accent=(184,50,42)
x=px0+52
# badge
bf=f(BLD,24); label='なったんのこれまで'
d.text((x,py0+50),label,font=bf,fill=accent)
lw=d.textlength(label,font=bf)
nf=f(BLK,26); num='3'
nw=d.textlength(num,font=nf)
bx=x+lw+16; d.rounded_rectangle((bx,py0+44,bx+nw+32,py0+44+44),22,fill=accent)
d.text((bx+16,py0+46),num,font=nf,fill=(251,245,236))
# title
tf=f(BLK,50); y=py0+122
for line in ['「もう外では','通用しない」']:
    d.text((x-(22 if line[0]=='「' else 0),y),line,font=tf,fill=ink); y+=80
# subline
sf=f(BLD,36)
for i,t in enumerate(['と思っていたわたしが、','簿記3級を始めた']): d.text((x,y+4+i*52),t,font=sf,fill=ink)
# author
af=f(BLD,20); a='なったん'
aw=d.textlength(a,font=af)
d.rounded_rectangle((x,py1-74,x+aw+36,py1-34),20,fill=ink)
d.text((x+18,py1-71),a,font=af,fill=(251,245,236))
d.text((x+aw+52,py1-70),'なったんワークス',font=af,fill=sub)
im=im.convert('RGB')
im.save('note-3-header.png')
im.save('note-3-header.jpg',quality=92)
# previews: center-square crop and small thumb
im.crop(((W-H)//2,0,(W+H)//2,H)).resize((300,300)).save('/tmp/chk_square.jpg')
im.resize((320,167)).save('/tmp/chk_small.jpg')
print('ok')
