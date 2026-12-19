import sys
from PIL import Image,ImageDraw,ImageFont
FP='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
src,dst,word=sys.argv[1:4]
im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
bg=im.getpixel((200,130))
d.rectangle((140,100,940,152),fill=bg)
f=ImageFont.truetype(FP,46,index=0)
d.text((540,124),word,font=f,fill='#FFE14D',anchor='mm')
im.save(dst,quality=92)
