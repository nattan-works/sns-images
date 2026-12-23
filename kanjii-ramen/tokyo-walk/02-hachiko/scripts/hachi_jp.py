from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
ort = Onnxruntime.load_once(filename="core/onnxruntime/lib/libvoicevox_onnxruntime.so.1.17.3")
syn = Synthesizer(ort, OpenJtalk("core/dict/open_jtalk_dic_utf_8-1.11"))
with VoiceModelFile.open("core/models/vvms/0.vvm") as m: syn.load_voice_model(m)
for out,text,sp in [("hj1.wav","待つ",.75),("hj2.wav","信号を待つ",.85)]:
    q=syn.create_audio_query(text,8);q.speed_scale=sp;q.pre_phoneme_length=.05;q.post_phoneme_length=.1
    print(out,q.kana if hasattr(q,'kana') else '')
    open(out,"wb").write(syn.synthesis(q,8))
