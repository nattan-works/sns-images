# 2ページ目：おみくじ = paper fortune ／「Me too!」 python3 page2.py 出力.png [塗る文字数]
import sys,os
from PIL import ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_metoo.png').convert('RGB')
o=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
P=lambda x,y:(x*1.05-27,y*1.05-85)
Q=4;S='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';N='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
J=lambda n:ImageFont.truetype(S,n);INK_=(44,32,36)
def kami(cx,cy,w,rot):                                # 紙の字（白い紙にかけ合わせる）
    L=Image.new('RGB',(200*Q,330*Q),'white');d=ImageDraw.Draw(L);c=100*Q
    d.text((c,34*Q),'おみくじ',font=J(int(w*.215*Q)),fill=INK_,anchor='mm');u=int(w*.43*Q);d.line((c-u,54*Q,c+u,54*Q),fill=INK_,width=2*Q)
    d.text((c,(66+w*.37)*Q),'凶',font=J(int(w*.80*Q)),fill=(206,16,30),anchor='mm')
    L=L.rotate(rot,Image.BICUBIC,fillcolor='white').resize((200,330),Image.LANCZOS);x,y=round(cx-100),round(cy)
    b=o.crop((x,y,x+200,y+330)).convert('RGB');o.paste(ImageChops.multiply(b,L),(x,y))
kami(P(313,0)[0],P(0,1178)[1],126,-1);kami(P(927,0)[0],P(0,1073)[1],92,-6)
# ふきだし Me too!
b=Image.new('RGBA',(1080*2,1920*2),(0,0,0,0));d=ImageDraw.Draw(b)
def fuki(g,col):
    d.ellipse((700*2-g,796*2-g,1010*2+g,912*2+g),fill=col);d.polygon([(800*2-g,894*2),(868*2+g,900*2),(818*2,962*2+g*2)],fill=col)
fuki(12,K+(255,));fuki(0,W+(255,));o.alpha_composite(b.resize((1080,1920),Image.LANCZOS))
ImageDraw.Draw(o).text((855,856),'Me too!',font=ImageFont.truetype(F2,82),fill=(206,16,30),anchor='mm')
# 言葉
d=ImageDraw.Draw(o);d.text((540,366),'おみくじ',font=J(206),fill=(206,16,30),stroke_width=20,stroke_fill='white',anchor='mm')
put(o,word('OMIKUJI = PAPER FORTUNE',F2,92,W,W,0,K,15,K,9,880),540,528,0)
# 例文（ふりがなつき・カラオケ）
n=int(sys.argv[2]) if len(sys.argv)>2 else 5
T='おみくじを引きました。';f=J(66);w=d.textlength(T,font=f);x=540-w/2;y=664
d.rounded_rectangle((x-34,y-86,x+w+20,y+96),26,fill=(255,255,255,255),outline=K,width=5)
for i,c in enumerate(T):
    d.text((x,y),c,font=f,fill=(236,110,0) if i<n else INK_,anchor='lm')
    if c=='引':d.text((x+33,y-55),'ひ',font=J(36),fill=(236,110,0) if i<n else INK_,anchor='mm')
    x+=d.textlength(c,font=f)
d.text((540,724),'omikuji o hikimashita',font=ImageFont.truetype(G+'Poppins-Bold.ttf',42),fill=(110,100,110),anchor='mm')
d.text((400,798),'I drew a fortune slip.',font=ImageFont.truetype(G+'Poppins-Bold.ttf',50),fill=(34,58,110),stroke_width=10,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
