import sys,glob;sys.path.insert(0,'py')
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
syn=Synthesizer(Onnxruntime.load_once(filename=glob.glob("voicevox_onnx*/**/libvoicevox_onnxruntime.so*",recursive=True)[0]),OpenJtalk(glob.glob("open_jtalk_dic*1.11")[0]))
for v in("9.vvm","0.vvm"):
    with VoiceModelFile.open(v) as m: syn.load_voice_model(m)
def go(n,q,st,s,p=.05,i=1.25):
    q.speed_scale=s;q.pitch_scale=p;q.intonation_scale=i;q.pre_phoneme_length=.03;q.post_phoneme_length=.08;open(f"out/{n}.wav","wb").write(syn.synthesis(q,st));print(n,q.kana)
go("h",syn.create_audio_query_from_kana("アナ'タオ、ス'ウツスル",12),12,1.15)
go("q",syn.create_audio_query_from_kana("ス'ウツジャ/ナ'イ、ド'ンナ/イ'ミ？",12),12,1.3)
T="やりたくなくても、いっこ覚えちゃったホー！"
for n,st in(("ho_hau",10),("ho_zunda",3)): go(n,syn.create_audio_query(T,st),st,1.3,.04,1.2)
