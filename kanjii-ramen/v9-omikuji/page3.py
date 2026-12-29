# 3ページ目：結ぶ／持ち帰る、どちらでもOK。python3 page3.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0102_musubu.png').convert('RGB')
o=s.resize((1134,round(s.height*1134/s.width)),Image.LANCZOS).crop((27,85,1107,2005)).convert('RGBA')
put(o,word('BAD LUCK? NO PROBLEM!',F2,104,W,W,0,K,15,K,9,880),540,330,3)
put(o,word('BOTH OK!',F2,290,YT,YB,0,K,26,K,18,880),540,520,3)
def fuda(t,cx,cy,tip,col):                             # 札と矢印
    f=ImageFont.truetype(F2,66*2);w=ImageDraw.Draw(o).textlength(t,font=f)/2+44;b=Image.new('RGBA',(2160,3840),(0,0,0,0));d=ImageDraw.Draw(b)
    for g,c in((14,K),(5,W),(0,col)):
        d.polygon([((cx-26)*2-g*1.4,(cy+34)*2),((cx+26)*2+g*1.4,(cy+34)*2),(tip[0]*2,tip[1]*2+g*2)],fill=c+(255,))
    for g,c in((14,K),(5,W),(0,col)):
        d.rounded_rectangle(((cx-w/2)*2-g,(cy-42)*2-g,(cx+w/2)*2+g,(cy+42)*2+g),30+g,fill=c+(255,))
    d.polygon([((cx-24)*2,(cy+30)*2),((cx+24)*2,(cy+30)*2),(tip[0]*2,tip[1]*2-14)],fill=col+(255,))
    d.text((cx*2,cy*2+4),t,font=f,fill=W,anchor='mm');o.alpha_composite(b.resize((1080,1920),Image.LANCZOS))
fuda('TAKE IT HOME',250,836,(238,920),(24,108,200));fuda('TIE IT HERE',850,962,(884,1066),(214,18,32))
o.convert('RGB').save(sys.argv[1])
