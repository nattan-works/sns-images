import numpy as np
from scipy.io import wavfile
# 最後の声「Want to know where? Just ask!」を外し、同じ曲でつなぐ
sr,m=wavfile.read('mo.wav');m=m/32768;g=wavfile.read('/home/claude/sns-images/kanjii-ramen/tokyo-walk/01-shibuya/bgm_walk_21s.wav')[1]/32768;n=21*sr
m=m[:n];g=g[:n];t=np.arange(n)/sr
gain=np.interp(t,[18.74,19.15],[.47,.59]);x=np.interp(t,[18.74,18.81],[0,1])[:,None];o=m*(1-x)+g*gain[:,None]*x
wavfile.write('mix9.wav',sr,(np.clip(o,-1,1)*32767).astype(np.int16));print(abs(o).max())
