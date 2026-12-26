# 答えを隠す：棚を元のコンビニの棚に戻し、たまごサンドを「?」の箱でかくす（クレジットなし）
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cv2,numpy as np
S='/home/claude/sns-images/kanjii-ramen/character-v2/scenes/'
im=Image.open(S+'1228_tamagosando.png').convert('RGB');n=Image.open(S+'1228_konbini_naka.png').convert('RGB')
m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(-9,1120),(392,1200),(392,1525),(200,1634),(130,1664),(60,1700),(-9,1726)],fill=255)
im.paste(n,(0,0),m.filter(ImageFilter.GaussianBlur(3)))
org=im.copy();T=lambda ps:[(440+x/2,1880+y/2) for x,y in ps]
# 箱の上に出る角を赤い体で埋める
a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);k=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(k,[np.int32(T([(385,105),(290,200),(210,360),(180,400),(200,430),(1015,430),(1010,395),(700,225),(450,120)]))],255);a=cv2.inpaint(a,k,7,cv2.INPAINT_TELEA)
im=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
q=4;L=Image.new('RGBA',(620*q,420*q),(0,0,0,0));d=ImageDraw.Draw(L);R=lambda b:[v*q//2 for v in b]
O=(92,28,20)
d.rounded_rectangle(R((185,235,1020,592)),20*q,fill=(255,212,59),outline=O,width=4*q)
d.rounded_rectangle(R((160,195,1045,285)),14*q,fill=(255,226,110),outline=O,width=4*q)
f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',150*q)
d.text((602*q//2,436*q//2),'?',font=f,fill='white',stroke_width=5*q,stroke_fill=O,anchor='mm')
L=L.resize((620,420),Image.LANCZOS);im.paste(L,(440,1880),L)
h=Image.new('L',im.size,0);hd=ImageDraw.Draw(h)
hd.polygon(T([(66,430),(80,395),(110,367),(180,368),(204,395),(185,430),(210,462),(207,492),(235,498),(272,522),(281,552),(257,588),(205,604),(140,584),(92,532),(70,460)]),fill=255)
hd.polygon(T([(1157,435),(1145,395),(1110,376),(1050,382),(1010,410),(1012,432),(988,465),(1000,500),(950,508),(923,542),(938,582),(1000,606),(1062,597),(1125,545),(1155,465)]),fill=255)
im.paste(org,(0,0),h.filter(ImageFilter.GaussianBlur(.8)))
im.save('tamago_kakushi.png')
im=im.resize((1086,1920),Image.LANCZOS).crop((3,0,1083,1920)).point([min(255,round(255*(i/255)**.95)) for i in range(256)]*3)
d=ImageDraw.Draw(im);P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',160);D=(28,24,38)
t='Tourists go CRAZY for this!';f=P(60);w=d.textlength(t,font=f)+64
d.rounded_rectangle((540-w/2,180,540+w/2,268),18,fill=(255,212,59),outline=D,width=5);d.text((540,224),t,font=f,fill=D,anchor='mm')
t='3-sec quiz';f=P(40);w=d.textlength(t,font=f)+60
d.rounded_rectangle((540-w/2,292,540+w/2,360),34,fill=(34,58,110));d.text((540,326),t,font=f,fill='white',anchor='mm')
d.text((540,480),'たまごサンド',font=J,fill=D,stroke_width=9,stroke_fill='white',anchor='mm')
im.save('tamagosando_kakushi_1byoume.png')
