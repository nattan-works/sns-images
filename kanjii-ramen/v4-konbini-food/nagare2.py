# 写真を見せて「日本語で言える？」→ 答えを日本語で出す形（2026-12-26 本人の案）の下書き
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/home/claude/sns-images/kanjii-ramen/character-v2/'
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
D=(28,24,38);N=(34,58,110);Y=(255,212,59);W='white'
A=Image.open(S+'scenes/1228_tamagosando.png').convert('RGB');t=lambda ps:[(440+x/2,1880+y/2) for x,y in ps]
m=Image.new('L',A.size,0);ImageDraw.Draw(m).polygon(t([(387,118),(560,165),(720,237),(860,310),(1000,405),(1003,432),(985,462),(988,492),(945,508),(918,548),(760,578),(560,582),(290,558),(275,520),(240,497),(207,485),(207,455),(196,432),(235,330),(300,220)]),fill=255)
c=A.convert('RGBA');c.putalpha(m);c=c.crop(m.getbbox());c=c.resize((940,int(c.height*940/c.width)),Image.LANCZOS)
K=Image.open(S+'kanjii_v2_cut.png').convert('RGBA');K=K.crop(K.getbbox());K=K.resize((int(K.width*330/K.height),330),Image.LANCZOS)
def base(kan=True):
    o=Image.open('/home/claude/sns-images/kanjii-ramen/v4-konbini-food/1228_tamagosando_photo.png').convert('RGB').resize((1086,1920),Image.LANCZOS).crop((3,0,1083,1920))
    b=Image.new('RGB',(1080,1920));b.paste(o.crop((0,0,1080,300)).resize((1080,450),Image.LANCZOS),(0,0));b.paste(o.crop((0,300,1080,1770)),(0,450));o=b
    if kan:o.paste(K,(60,1530),K)
    return o,ImageDraw.Draw(o)
def tx(d,y,s,f,col=D): d.text((540,y),s,font=f,fill=col,stroke_width=8,stroke_fill=W,anchor='mm')
def pw(d,l):
    for i,s in enumerate(l):
        f=P(84);w=d.textlength(s,font=f)+60;y=260+i*124;d.rounded_rectangle((540-w/2,y-58,540+w/2,y+58),20,fill=Y,outline=D,width=5);d.text((540,y),s,font=f,fill=D,anchor='mm')
F=[]
o,d=base(False);pw(d,['Tourists in Japan','LOVE this!']);F.append(o)
o,d=base();tx(d,270,'Can you say it',P(92));tx(d,385,'in Japanese?',P(92));d.ellipse((455,470,625,640),fill=W,outline=N,width=14);d.text((540,555),'3',font=P(110),fill=N,anchor='mm');F.append(o)
o,d=base();tx(d,300,'たまごサンド',J(165));tx(d,455,'tamago sando',P(84),N)
d.rounded_rectangle((120,540,960,636),50,fill=W);d.text((540,588),'tamago = egg  /  sando = sandwich',font=P(42),fill=D,anchor='mm');F.append(o)
o,d=base();tx(d,300,'Did you know it?',P(92));tx(d,430,'Follow for 1 word a day!',P(62),N);F.append(o)
w,h=480,853;cap=170;g=24;T=Image.new('RGB',(2*w+3*g,2*(h+cap)+3*g),(246,245,241));d=ImageDraw.Draw(T)
for i,(a,b,e) in enumerate([('0〜2秒','写真をドンと見せる','日本に来た人に大人気！'),('2〜5秒','日本語で言える？','3・2・1'),('5〜8秒','答えを日本語で','声でも読む'),('8〜9秒','ひとこと','知ってた？')]):
    x=g+i%2*(w+g);y=g+i//2*(h+cap+g);T.paste(F[i].resize((w,h),Image.LANCZOS),(x,y))
    f=J(28);d.rounded_rectangle((x,y+h+10,x+d.textlength(a,font=f)+34,y+h+52),21,fill=N);d.text((x+17,y+h+31),a,font=f,fill=W,anchor='lm')
    d.text((x,y+h+82),b,font=J(40),fill=D,anchor='lm');d.text((x,y+h+130),e,font=J(29,'Bold'),fill=(90,90,105),anchor='lm')
T.save('tamagosando_shashin_nagare.png')

F[0].save('tamagosando_shashin_1byoume.png')
