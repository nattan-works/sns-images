import sys,glob;sys.path.insert(0,'py')
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
syn=Synthesizer(Onnxruntime.load_once(filename=glob.glob("voicevox_onnx*/**/libvoicevox_onnxruntime.so*",recursive=True)[0]),OpenJtalk(glob.glob("open_jtalk_dic*1.11")[0]))
with VoiceModelFile.open("9.vvm") as m: syn.load_voice_model(m)
L=[("h","なぜ、ここに、逃げる？",1.35),("q","じゃあ、逃げるは、英語で？",1.3),("o","エスケープで、ござるー！",1.2)]
for n,t,s in L:
    q=syn.create_audio_query(t,12);q.speed_scale=s;q.pitch_scale=.05;q.intonation_scale=1.3;q.pre_phoneme_length=.03;q.post_phoneme_length=.08
    if n=='h': q.accent_phrases[1].pause_mora['vowel_length']+=.14
    open(f"out/{n}.wav","wb").write(syn.synthesis(q,12));print(n,q.kana)
