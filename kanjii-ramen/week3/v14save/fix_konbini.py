# コンビニの例文ページ：題字が左右で切れていたので、英語を描き直して全体を0.86倍にする
import os,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont
s="../frames/1228_konbini"; d="../frames/1228_konbini_v14"
shutil.rmtree(d,ignore_errors=True); os.makedirs(d); shutil.copy(f"{s}/karaoke.json",d)
F="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
T="= convenience store"; f=ImageFont.truetype(F,62)
for n in sorted(os.listdir(s)):
    if not n.startswith("ex"): continue
    im=Image.open(f"{s}/{n}").convert("RGBA"); y0,y1=296,432
    t=Image.new("RGBA",(1240,y1-y0)); t.paste(im.crop((0,y0,441,y1)),(20,0))
    g=ImageDraw.Draw(t); g.text((20+462,410-y0),T,font=f,fill=(255,213,128,255),stroke_width=7,stroke_fill=(38,38,76,255),anchor="ls")
    b=t.getbbox(); t=t.crop((b[0],0,b[2],y1-y0)); k=min(0.9,950/t.width)
    r=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS)
    im.paste((0,0,0,0),(0,y0,1080,y1)); im.paste(r,((1080-r.width)//2,y1-r.height)); im.save(f"{d}/{n}")
print(k,r.size)
