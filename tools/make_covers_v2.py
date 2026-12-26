# 新しいYouTubeバナー(2560x1440)から、X(1500x500)とThreads(1500x1000)用を切り出す
# X：左下は丸いアイコンで隠れるので、白い札を右上に寄せる
import sys
from PIL import Image,ImageDraw
src,xo,to,av=sys.argv[1:5]
b=Image.open(src).convert('RGB')
b.crop((193,455,193+1900,455+633)).resize((1500,500),Image.LANCZOS).save(xo)
b.crop((400,215,400+1760,215+1173)).resize((1500,1000),Image.LANCZOS).save(to)
