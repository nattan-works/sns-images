# ノートの写真：両端が削られていた鉛筆の、上の先だけを消し、丸い端をつける
from PIL import Image, ImageFilter, ImageDraw
im=Image.open('e/note.png').convert('RGB')
x0,x1,y0,y1=896,962,1360,1417;h=y1-y0
src=im.crop((x0,y0-h,x1,y0))
m=Image.new('L',src.size,0);ImageDraw.Draw(m).rectangle((5,5,x1-x0-6,h-1),fill=255);m=m.filter(ImageFilter.GaussianBlur(2.2))
ImageDraw.Draw(m).rectangle((0,h-2,x1-x0,h),fill=0)
im.paste(src,(x0,y0),m)
S=8;W,H=60,30;o=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(o)
d.ellipse((13*S,8*S,47*S,21*S),fill=(196,142,100,255));d.ellipse((15*S,9*S,45*S,19*S),fill=(222,178,138,255));d.ellipse((26*S,11.5*S,34*S,16.5*S),fill=(70,64,62,255))
o=o.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8));im.paste(o,(896,1403),o)
im.save('e/note-naoshi.png')
