# かんじいたちがリアルな（写真ふうの）たまごサンドを持つ＋出だし1秒＋3・2・1（音はBGMだけの試し）
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,subprocess,math,sys
R='/home/claude/sns-images/kanjii-ramen/'
A=Image.open(R+'character-v2/scenes/1228_tamagosando.png').convert('RGB')
H=Image.open(R+'character-v2/scenes/1228_tamagosando_kakushi.png').convert('RGB')
UP=210;k=1086/1520
def fit(im,fill=None):
    im=im.resize((1086,1920),Image.LANCZOS).crop((3,0,1083,1920));o=Image.new(im.mode,(1080,1920))
    o.paste(im.crop((0,UP,1080,1700)),(0,0));o.paste(im.crop((0,1700,1080,1920)).resize((1080,1920-(1700-UP)),Image.LANCZOS),(0,1700-UP));return o
BG=fit(H).point([min(255,round(255*(i/255)**.95)) for i in range(256)]*3)
T=lambda ps:[(440+x/2,1880+y/2) for x,y in ps]
h=Image.new('L',A.size,0);hd=ImageDraw.Draw(h)
hd.polygon(T([(66,430),(80,395),(110,367),(180,368),(204,395),(185,430),(210,462),(207,492),(235,498),(272,522),(281,552),(257,588),(205,604),(140,584),(92,532),(70,460)]),fill=255)
hd.polygon(T([(1157,435),(1145,395),(1110,376),(1050,382),(1010,410),(1012,432),(988,465),(1000,500),(950,508),(923,542),(938,582),(1000,606),(1062,597),(1125,545),(1155,465)]),fill=255)
h=h.filter(ImageFilter.GaussianBlur(.8));HA=fit(A).convert('RGBA');m=fit(h.convert('RGB')).convert('L');HA.putalpha(m)
P0=Image.open('/tmp/pack.png').convert('RGB');pm=Image.new('L',P0.size,0)
ImageDraw.Draw(pm).polygon([(290,556),(520,560),(803,568),(806,615),(822,660),(834,830),(850,1030),(877,1310),(878,1500),(888,1552),(860,1564),(560,1560),(230,1562),(200,1540),(206,1450),(225,1260),(250,1000),(262,810),(282,640)],fill=255)
pk=P0.convert('RGBA');pk.putalpha(pm.filter(ImageFilter.GaussianBlur(1)));pk=pk.crop((196,552,892,1568))
pk=Image.merge('RGBA',[c.point(lambda v:min(255,int(v*1.07))) for c in pk.split()[:3]]+[pk.split()[3]])
PW=420;pk=pk.resize((PW,int(pk.height*PW/pk.width)),Image.LANCZOS)
FX=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
D=(28,24,38);N=(34,58,110);Y=(255,212,59)
cx,top=534,1200
def scene(s=1.0,dy=0):
    o=BG.copy();w=int(pk.width*s);hh=int(pk.height*s);p=pk.resize((w,hh),Image.BILINEAR) if s!=1 else pk
    x=int(cx-w/2);y=int(top+pk.height/2-hh/2+dy)
    sh=p.split()[3].point(lambda v:v*90//255);o.paste((60,20,15),(x+8,y+12),sh.filter(ImageFilter.GaussianBlur(10)))
    o.paste(p,(x,y),p);o.paste(HA,(0,int(dy)),HA);return o
def L(f):
    im=Image.new('RGBA',(1080,1100),(0,0,0,0));f(ImageDraw.Draw(im));return im
def tx(d,y,s,f,c=D): d.text((540,y),s,font=f,fill=c,stroke_width=10,stroke_fill='white',anchor='mm')
def l1(d):
    for i,(s,z) in enumerate([('Tourists',118),('LOVE this!',150)]):
        f=FX(z);w=d.textlength(s,font=f)+70;y=[270,440][i];d.rounded_rectangle((540-w/2,y-[74,92][i],540+w/2,y+[74,92][i]),26,fill=Y,outline=D,width=6);d.text((540,y),s,font=f,fill=D,anchor='mm')
def l2(n):
    def f(d):
        tx(d,250,'Say it in',FX(104));tx(d,375,'JAPANESE!',FX(140),(205,30,30))
        d.ellipse((430,470,650,690),fill=N,outline='white',width=12);d.text((540,580),str(n),font=FX(150),fill='white',anchor='mm')
    return f
def l3(d):
    tx(d,290,'たまごサンド',J(168));tx(d,450,'tamago sando',FX(92),N)
    d.rounded_rectangle((110,540,970,640),50,fill='white');d.text((540,590),'tamago = egg  /  sando = sandwich',font=FX(43),fill=D,anchor='mm')
def l4(d): tx(d,300,'Did you know it?',FX(100));tx(d,430,'Follow for 1 word a day!',FX(64),N)
LS=[(0,1.1,L(l1)),(1.1,2.1,L(l2(3))),(2.1,3.1,L(l2(2))),(3.1,4.1,L(l2(1))),(4.1,7.0,L(l3)),(7.0,8.3,L(l4))]
def paste(o,l,z):
    if abs(z-1)>.004:
        w,hh=int(1080*z),int(1100*z);l=l.resize((w,hh),Image.BILINEAR);o.paste(l,(540-w//2,int(420-420*z)),l)
    else:o.paste(l,(0,0),l)
def frame(t):
    pop=lambda a,amp,tau=.09: amp*math.exp(-a/tau)*math.cos(a*22) if 0<=a<.6 else 0
    s=1+pop(t,.07)+pop(t-4.1,.09)+.012*math.sin(t*4);o=scene(s,5*math.sin(t*4))
    for a,b,l in LS:
        if a<=t<b: paste(o,l,1+pop(t-a,.0 if a==0 else .16,.07))
    return o
if __name__=='__main__':
    sh=Image.new('RGB',(1080*4//2,960));[sh.paste(frame(t).resize((540,960),Image.LANCZOS),(i*540,0)) for i,t in enumerate([.0,1.6,5.5,7.6])];sh.save('motsu_sheet.png');frame(.8).save('motsu_1.png')
    if len(sys.argv)>1:
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -ss 0 -t 8.3 -i /home/claude/sns-images/scripts/bgm/bgm_kanjii.wav -filter:a volume=0.5,afade=t=out:st=7.9:d=0.4 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart tamagosando_tameshi.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(249): p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();p.wait()
