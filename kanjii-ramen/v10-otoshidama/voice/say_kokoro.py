# 無料の英語の声（Kokoro, Apache-2.0）。python3 say.py
from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L={'kanjii':("Grandma gave me cash!",['am_fenrir','am_onyx','bm_george','am_santa']),
'renge':("Wait! It has my name on it!",['af_nova','af_sky','af_bella']),
'guru':("New Year's money, for kids!",['bf_emma','bf_isabella','bf_lily'])}
for w,(t,vs) in L.items():
    for v in vs:
        a,r=k.create(t,voice=v,speed=1.05,lang='en-gb' if v[0]=='b' else 'en-us');sf.write(f'{w}_{v}.wav',a,r);print(w,v,round(len(a)/r,2))
