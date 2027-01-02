# 1/6「間＋コメントで答えてね」の画面の見本（12/31 midnight の画面に足しただけ。単語は仮）
from PIL import Image,ImageDraw,ImageFont
import subprocess,os
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..'
subprocess.run(['ffmpeg','-v','error','-y','-ss','3.8','-i',R+'/tangoro/2026-12-28/kansei/1231_yt.mp4','-frames:v','1','/tmp/m.png'],check=True)
im=Image.open('/tmp/m.png').convert('RGB').resize((1080,1920));d=ImageDraw.Draw(im)
P=subprocess.run(['fc-match','-f','%{file}|%{index}','Noto Sans CJK JP:weight=210'],capture_output=True,text=True).stdout.split('|')
F=lambda s:ImageFont.truetype(P[0],s,index=int(P[1])&0xffff)
d.rectangle((420,900,1050,1275),fill=(8,8,40))
for i,w in enumerate(['midnight','tonight','minute']):
    y=955+i*125;d.ellipse((445,y-42,529,y+42),fill=(255,226,0));d.text((487,y),str(i+1),font=F(58),fill=(20,20,50),anchor='mm');d.text((560,y),w,font=F(70),fill='white',anchor='lm')
d.rounded_rectangle((50,1310,1030,1430),60,fill=(255,226,0),outline=(20,20,50),width=8)
d.text((540,1368),'何番？ コメントで答えてね',font=F(68),fill=(20,20,50),anchor='mm')
im.save(H+'/0106_ma_mihon.jpg',quality=88)
