# オチ：今あるコンビニのオチの絵のおにぎりを、たまごサンドに置きかえる（クレジットなしの下絵）
from PIL import Image,ImageDraw,ImageFilter
import random
S='/home/claude/sns-images/kanjii-ramen/character-v2/scenes/'
A=Image.open(S+'1228_tamagosando.png').convert('RGB');B=Image.open(S+'1228_konbini_ochi_machi.png').convert('RGB')
t=lambda ps:[(440+x/2,1880+y/2) for x,y in ps]
m=Image.new('L',A.size,0);ImageDraw.Draw(m).polygon(t([(387,118),(560,165),(720,237),(860,310),(1000,405),(1003,432),(985,462),(988,492),(945,508),(918,548),(760,578),(560,582),(290,558),(275,520),(240,497),(207,485),(207,455),(196,432),(235,330),(300,220)]),fill=255)
bx=m.getbbox();c=A.convert('RGBA');c.putalpha(m);c=c.crop(bx)
k=3;C=B.crop((300,1120,780,1500)).resize((1440,1140),Image.LANCZOS);org=C.copy()
def put(cx,cy,w,r,fl):
    global C
    s=c.transpose(Image.FLIP_LEFT_RIGHT) if fl else c
    s=s.resize((w,int(s.height*w/s.width)),Image.LANCZOS);P=Image.new('RGBA',(w*2,w*2),(0,0,0,0));P.paste(s,(w//2,w-s.height//2),s);P=P.rotate(r,Image.BICUBIC)
    a=P.split()[3];o=a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1))
    C.paste((112,62,34),(cx-w,cy-w),o);C.paste(P,(cx-w,cy-w),P)
d=ImageDraw.Draw(C)
pile=[(150,360),(165,215),(235,160),(330,200),(380,245),(470,200),(540,235),(610,215),(690,260),(850,210),(940,280),(1070,275),(1140,330),(1150,430),(1185,520),(1130,620),(1050,680),(880,760),(800,815),(480,820),(420,650),(240,640),(130,500)]
d.polygon(pile,fill=(150,95,50))
random.seed(4)
P=[(255,270),(455,300),(640,310),(850,310),(1045,360),(235,420),(430,425),(640,440),(850,430),(1070,480),(290,545),(490,560),(710,560),(910,580),(1040,590),(560,700),(770,710)]
for i,(x,y) in enumerate(P): put(x,y,290 if i<15 else 310,random.choice([18,24,12]) if i%2==0 else -random.choice([18,24,12]),i%2==1)
# 手と腕、顔は元の絵を上に戻す
h=Image.new('L',C.size,0);q=ImageDraw.Draw(h)
q.polygon([(185,755),(188,690),(225,640),(265,622),(310,632),(405,636),(432,660),(425,692),(400,702),(455,722),(482,755),(470,795),(474,825),(430,860),(385,864),(300,835),(240,812),(200,800)],fill=255)
q.polygon([(1110,765),(1098,715),(1060,678),(1020,668),(985,682),(890,682),(862,710),(880,742),(908,752),(830,765),(798,795),(808,832),(815,862),(850,895),(905,904),(990,880),(1045,858),(1095,825)],fill=255)
q.polygon([(40,560),(60,460),(155,370),(135,500),(175,545),(240,632),(190,690),(185,750),(60,660)],fill=255)
q.polygon([(1150,400),(1250,480),(1275,590),(1220,700),(1112,790),(1095,710),(1055,675),(1130,625),(1190,530)],fill=255)
q.polygon([(290,110),(600,0),(1100,180),(1090,215),(1040,262),(960,262),(860,205),(810,150),(790,215),(700,238),(620,205),(595,130),(500,205),(370,205),(310,165)],fill=255)
C.paste(org,(0,0),h.filter(ImageFilter.GaussianBlur(1)))
B.paste(C.resize((480,380),Image.LANCZOS),(300,1120));B.save('ochi_tamago.png');C.save('c4.png')
