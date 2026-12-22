# 2番の頭に入った小さな雑音を切る
from scipy.io import wavfile
sr,a=wavfile.read('voice/t2.wav');wavfile.write('voice/t2.wav',sr,a[int(.24*sr):])
