# アプリの表示で隠れる範囲（1080x1920）を半透明の赤で重ねる。YouTube・インスタ・TikTokのいちばん広い範囲
import sys
from PIL import Image, ImageDraw
Z=[(0,0,1080,250),(0,1480,1080,1920),(920,700,1080,1480),(0,0,60,1920),(1020,0,1080,1920)]
def ov(src,dst):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
    for z in Z: d.rectangle(z,fill=(255,0,0,90))
    Image.alpha_composite(im,o).convert('RGB').resize((540,960)).save(dst,quality=80)
if __name__=='__main__':
    for a in sys.argv[1:]: s,d=a.split(':'); ov(s,d)
