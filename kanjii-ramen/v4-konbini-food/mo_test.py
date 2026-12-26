import sys,numpy as np
s=open('/tmp/moji.py').read();t=open('/tmp/waai_koe.py').read();t=t[:t.index("if __name__=='__main__'")]
sys.argv=['x'];g={};exec(t,g);exec(s,g)
Image=g['Image'];bg=g['scene'](1,0,0).convert('RGBA');sh=Image.new('RGB',(2160,1280))
for i,(f,r) in enumerate([(g['A'],1),(g['B'],0),(g['C'],1)]):
    o=bg.copy()
    if r:
        ry=g['speed']((1080,1920),540,430)
        yy=np.clip(1-(np.arange(1920)-560)/300,0,1)[:,None];ry.putalpha(Image.fromarray((np.array(ry.split()[3])*yy).astype('uint8')));o.alpha_composite(ry)
        P_=g['P_'];p=P_.resize((g['PW_'],int(P_.height*g['PW_']/P_.width)));o.alpha_composite(p,(540-p.width//2,1094-p.height));o.alpha_composite(g['B_'],(g['BX'],g['BY']));o.alpha_composite(g['H_'],(g['BX'],g['BY']))
    o.alpha_composite(f());o.convert('RGB').save(f'/tmp/mo{i}.png');sh.paste(o.convert('RGB').resize((720,1280),Image.LANCZOS),(720*i,0))
from PIL import ImageDraw,ImageFont
d=ImageDraw.Draw(sh)
for i in range(3):
    d.ellipse((720*i+28,1130,720*i+148,1250),fill=(34,58,110),outline='white',width=6);d.text((720*i+88,1190),str(i+1),font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',76),fill='white',anchor='mm')
sh.save('/tmp/mo.png')
