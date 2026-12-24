# 12/25・12/26 のたんごろうの声（VOICEVOX:白上虎太郎、無料）。使い方: python3 voice.py VOICEVOX一式のフォルダ
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
import glob,wave,sys
D=sys.argv[1]
syn=Synthesizer(Onnxruntime.load_once(filename=glob.glob(D+"/**/libvoicevox_onnxruntime.so*",recursive=True)[0]),OpenJtalk(glob.glob(D+"/open_jtalk_dic*1.11")[0]))
with VoiceModelFile.open(D+"/9.vvm") as m: syn.load_voice_model(m)
for n,t,st,s in [("1225_hook","冬休みって、英語で言える？",12,1.3),("1225_q","休み、を、英語でさがせ！",12,1.25),("1225_end","楽しいと、覚えられる！",32,1.15),
                 ("1226_hook","勉強は、明日から！",12,1.2),("1226_q","始めるって、英語で言える？",12,1.25),("1226_end","英単語って、楽しい！",32,1.15)]:
    q=syn.create_audio_query(t,st);q.speed_scale=s;q.pitch_scale=.05;q.intonation_scale=1.25;q.pre_phoneme_length=.03;q.post_phoneme_length=.08
    p=f"../voice/{n}.wav";open(p,"wb").write(syn.synthesis(q,st));w=wave.open(p);print(n,round(w.getnframes()/w.getframerate(),2),q.kana)
