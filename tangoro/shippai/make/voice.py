# たんごろうの声（VOICEVOX:白上虎太郎、無料）。使い方: python3 voice.py VOICEVOX一式のフォルダ（voicevox_core の wheel を入れ、onnxruntime・open_jtalk 辞書・9.vvm を置く。どれも GitHub から）
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
import glob,wave,sys
D=sys.argv[1]
syn=Synthesizer(Onnxruntime.load_once(filename=glob.glob(D+"/**/libvoicevox_onnxruntime.so*",recursive=True)[0]),OpenJtalk(glob.glob(D+"/open_jtalk_dic*1.11")[0]))
with VoiceModelFile.open(D+"/9.vvm") as m: syn.load_voice_model(m)
for n,t,st,s in [("hook","昨日覚えたのに、出てこない！",12,1.3),("q","覚えている、を、英語でさがせ！",12,1.25),("end","覚えられた！",32,1.1)]:
    q=syn.create_audio_query(t,st);q.speed_scale=s;q.pitch_scale=.05;q.intonation_scale=1.25;q.pre_phoneme_length=.03;q.post_phoneme_length=.08
    p=f"../voice/{n}.wav";open(p,"wb").write(syn.synthesis(q,st));w=wave.open(p);print(n,round(w.getnframes()/w.getframerate(),2),q.kana)
