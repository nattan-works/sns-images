# 1/8「間」の画面の見本。top.py の絵に文字だけ変えて乗せる（0クレジット）
import sys,os
H=os.path.dirname(os.path.abspath(__file__));T=H+'/../top.py'
s=open(T).read().replace("H=os.path.dirname(os.path.abspath(__file__))+'/'","H=%r"%(H+'/../'))
a,b=s.split("if 'nomoji' not in sys.argv:");sys.argv=['top.py',H+'/0108_ma_mihon.jpg']
exec(a+"""
word('WHY?',330,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,262,-2)
word('COMMENT YOUR GUESS!',820,(255,255,255),(240,240,240),[(K,12)],540,690)
d=ImageDraw.Draw(o);d.rounded_rectangle((140,765,940,799),17,fill=K);d.rounded_rectangle((146,771,660,793),11,fill=(255,200,0))
o.convert('RGB').save(sys.argv[1],quality=88)
""")
