s=open('bgm21.py').read()
s=s.replace("put(bell(n)*.13,22+o,.1)","put(bell(n)*.13,16+o,.1)").replace("for b in (17.2,18.67,20.33)","for b in (11,12.67,14.33)").replace("bgm_walk_21s.wav","bgm_hachi_21s.wav")
exec(s)
