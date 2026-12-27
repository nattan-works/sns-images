import sys
from PIL import Image,ImageOps,ImageFilter
def fit(src,out,dy=150):
    m=Image.open(src).convert("RGB").resize((1080,1890),Image.LANCZOS);W=Image.new("RGB",(1080,1920));W.paste(ImageOps.flip(m.crop((0,0,1080,dy))).filter(ImageFilter.GaussianBlur(26)),(0,0));W.paste(m,(0,dy));W.save(out,quality=94)
for a,b,d in zip(sys.argv[1::3],sys.argv[2::3],sys.argv[3::3]): fit(a,b,int(d))
