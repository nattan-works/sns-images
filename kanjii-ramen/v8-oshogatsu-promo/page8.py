# 8点をねらう版のおち：EVERYONE BOWED / BECAUSE OF YOU?!（冒頭と対になる）。python3 page8.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'page3.py').read().replace("__name__=='__main__'","False"))
o=Image.open(H+'e/0101_minna.png').convert('RGB').resize((1080,1920),Image.LANCZOS).convert('RGBA')
put(o,word('EVERYONE BOWED',F3,106,YT,YB,0,K,18,K,10,900),540,250,-2)
put(o,word('BECAUSE OF YOU?!',F3,130,W,W,0,RD,22,RD,12,960),540,384,-2)
o.convert('RGB').save(sys.argv[1])
