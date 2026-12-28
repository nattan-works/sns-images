# たんごろうの声（VOICEVOX:白上虎太郎、無料）。~/vv で動かす。L を書きかえる
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
import glob
syn=Synthesizer(Onnxruntime.load_once(filename=glob.glob("voicevox_onnx*/**/libvoicevox_onnxruntime.so*",recursive=True)[0]),OpenJtalk(glob.glob("open_jtalk_dic*1.11")[0]))
with VoiceModelFile.open("9.vvm") as m: syn.load_voice_model(m)
L=[("1231_q","じゃあ、今夜の、れいじは？",12,1.2),("1231_a","書くときは、ミド、ニグ、ヒト！",12,1.2),("1231_end","ミドニグヒトで、覚えられた！",32,1.15),
("0103_q","じゃあ、今年の約束は？",12,1.2),("0103_a","書くときは、プロ、ミセ！",12,1.2),("0103_end","プロミセで、覚えられた！",32,1.15)]
for n,t,st,s in L:
    q=syn.create_audio_query(t,st);q.speed_scale=s;q.pitch_scale=.05;q.intonation_scale=1.25;q.pre_phoneme_length=.03;q.post_phoneme_length=.08
    open(f"out/{n}.wav","wb").write(syn.synthesis(q,st))
# 冒頭の変な読みは、音ごとに切って作らず、ひと息で（12/28 本人「声が変」）。書く動きのほうを声に合わせる
for n,kana in (("1231_h","ウェドネスデ'イ"),("0103_h","フリエ'ンド")):
    q=syn.create_audio_query_from_kana(kana,12);q.speed_scale=.7;q.pitch_scale=.05;q.intonation_scale=1.1;q.pre_phoneme_length=.03;q.post_phoneme_length=.1
    open(f"out/{n}.wav","wb").write(syn.synthesis(q,12))
