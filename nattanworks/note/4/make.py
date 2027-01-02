from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1280,670
im=Image.open('background-illustration.jpg').convert('RGB')
s=W*1.06/im.width; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
L=im.width-W; T=im.height-H-12          # 左を切って人物を左へ、下の机を残す
im=im.crop((L,T,L+W,T+H))
def f(w,size): return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',size)
px0,py0,px1,py1=858,48,1246,622          # 右のたて長の札
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((px0+6,py0+14,px1+6,py1+14),28,fill=80)
im.paste(Image.new('RGB',(W,H),(60,40,20)),(0,0),sh.filter(ImageFilter.GaussianBlur(18)))
d=ImageDraw.Draw(im); d.rounded_rectangle((px0,py0,px1,py1),28,fill=(251,245,236))
ink=(30,27,24); sub=(74,67,60); accent=(184,50,42); paper=(251,245,236)
x=px0+34
bf=f('Bold',24); t='なったんのこれまで'; d.text((x,py0+42),t,font=bf,fill=accent)
bx=x+d.textlength(t,font=bf)+14; d.rounded_rectangle((bx,py0+37,bx+48,py0+81),22,fill=accent)
d.text((bx+24,py0+59),'4',font=f('Black',26),fill=paper,anchor='mm')
y=py0+112
for t in ['宅建を','取ったのに、']: d.text((x-2,y),t,font=f('Black',54),fill=ink); y+=78
y+=16
for t in ['自分の性格的に、','まるで','活かせなかった']: d.text((x,y),t,font=f('Bold',38),fill=ink); y+=56
af=f('Bold',20); a='なったん'; aw=d.textlength(a,font=af)
d.rounded_rectangle((x,py1-72,x+aw+32,py1-32),20,fill=ink); d.text((x+16,py1-69),a,font=af,fill=paper)
d.text((x+aw+44,py1-68),'なったんワークス',font=f('Bold',19),fill=sub)
im.save('note-4-header.png'); im.save('note-4-header.jpg',quality=92)
