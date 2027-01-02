# 1/8 お茶：冒頭の言葉だけをくらべる見本（絵は 0108_top_v3 のまま、0クレジット）。python3 hook_dotchi.py
import os,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(H)
s=open(P+'/top.py',encoding='utf8').read().replace("os.path.dirname(os.path.abspath(__file__))+'/'",repr(P+'/'))
i=s.index("if 'nomoji' not in sys.argv:");j=s.index("o.convert('RGB').save")
V={'kyo':"word('I TRIED TO WASH MY HANDS.',800,(255,255,255),(240,240,240),[(K,12)],540,282);word('EVERYONE SCREAMED.',880,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,694,2)",
'nitaku':"word('WASH HANDS?',620,(255,255,255),(240,240,240),[(K,16)],540,300);word('OR MAKE TEA?',800,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,694,2)",
'kumiawase':"word('WASH HANDS OR MAKE TEA?',820,(255,255,255),(240,240,240),[(K,12)],540,288);word('EVERYONE SCREAMED.',880,(255,240,70),(255,166,0),[(K,21),((214,18,32),13)],540,694,2)"}
k=s[i:j]
body=s[:i]+"base=o.copy()\n"
for n,c in V.items(): body+=f"o=base.copy();{c};o.convert('RGB').save({(H+'/0108_'+n+'.jpg')!r},quality=90)\n"
exec(compile(body,'x','exec'))
