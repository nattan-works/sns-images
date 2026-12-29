# 1/1 初もうで：3ページ目「1 鳥居の前でおじぎ」。python3 page3.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
P=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',n)
INK=(28,24,38);RD=(214,20,34)
def badge(o,n,cx,cy,r=74):                              # 手順の番号（3・4・5・6ページ共通）
    l=Image.new('RGBA',(r*4+40,)*2,(0,0,0,0));d=ImageDraw.Draw(l);c=r*2+20
    d.ellipse((c-2*r,c-2*r,c+2*r,c+2*r),fill=INK+(255,));d.ellipse((c-2*r+18,c-2*r+18,c+2*r-18,c+2*r-18),fill=RD+(255,))
    l=l.resize((l.width//2,)*2,Image.LANCZOS);ImageDraw.Draw(l).text((l.width/2,l.height/2+2),str(n),font=ImageFont.truetype(F3,int(r*1.25)),fill='white',anchor='mm')
    o.alpha_composite(l,(int(cx-l.width/2),int(cy-l.height/2)))
def sub(o,t,cy,f=46):
    d=ImageDraw.Draw(o);w=d.textlength(t,font=P(f));d.rounded_rectangle((540-w/2-38,cy-f*.92,540+w/2+38,cy+f*.92),int(f*.92),fill=(255,222,40),outline=INK,width=7);d.text((540,cy),t,font=P(f),fill=INK,anchor='mm')
if __name__=='__main__' and sys.argv[0].endswith('page3.py'):
    o=Image.open(H+'e/0101_ojigi_torii.png').convert('RGB').resize((1080,1920),Image.LANCZOS).convert('RGBA')
    put(o,word('BOW AT THE GATE',F3,96,W,W,0,K,20,K,11,790),592,316,0);badge(o,1,122,316)
    J=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',n)
    d=ImageDraw.Draw(o);d.rounded_rectangle((60,408,1020,526),40,fill='white',outline=INK,width=8)      # えしゃく（会釈）= a light bow
    T=[('えしゃく',J(76),RD),('（会釈）',J(46),INK),('= a light bow',P(48),INK)];ws=[d.textlength(t,font=f) for t,f,_ in T];x=540-(sum(ws)-16)/2
    for (t,f,c),w in zip(T,ws): d.text((x,492),t,font=f,fill=c,anchor='ls');x+=w-8
    o.convert('RGB').save(sys.argv[1])
