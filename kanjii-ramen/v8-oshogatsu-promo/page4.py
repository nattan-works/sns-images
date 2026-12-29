# 1/1 初もうで：4ページ目「2 手を清める」。python3 page4.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'page3.py').read().replace("__name__=='__main__'","False"))
o=Image.open(H+'e/0101_temizu.png').convert('RGB').resize((1080,1920),Image.LANCZOS).convert('RGBA')
put(o,word('RINSE YOUR HANDS',F3,96,W,W,0,K,20,K,11,790),592,290,0);badge(o,2,122,290)
d=ImageDraw.Draw(o);t='Left hand → Right hand'
f=P(48);a,b,c='Left hand','Right hand',90;wa,wb=d.textlength(a,font=f),d.textlength(b,font=f);w=wa+wb+c+30;x=600-w/2;y=412
d.rounded_rectangle((x-40,y-44,x+w+40,y+44),42,fill=(255,222,40),outline=INK,width=7);d.text((x,y),a,font=f,fill=INK,anchor='lm')
q=x+wa+22;d.line((q,y+2,q+62,y+2),fill=RD,width=12);d.polygon([(q+54,y-20),(q+54,y+24),(q+88,y+2)],fill=RD);d.text((x+wa+c+30,y),b,font=f,fill=INK,anchor='lm')
put(o,word('OHH...!',F3,58,(255,255,255),(150,215,255),0,(20,60,130),12,(20,60,130),6,300),112,1010,12)
o.convert('RGB').save(sys.argv[1])
