s=open('bgm21.py').read()
s=s.replace("put(bell(n)*.13,22+o,.1)","put(bell(n)*.13,15+o,.1)").replace("for b in (17.2,18.67,20.33)","for b in (10.2,11.9,13.6)").replace("bgm_walk_21s.wav","bgm_hachi_21s_v7.wav")
exec(s)
