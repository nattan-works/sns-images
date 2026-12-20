import sys, json
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
ort = Onnxruntime.load_once(filename="core/onnxruntime/lib/libvoicevox_onnxruntime.so.1.17.3")
syn = Synthesizer(ort, OpenJtalk("core/dict/open_jtalk_dic_utf_8-1.11"))
with VoiceModelFile.open("core/models/vvms/0.vvm") as m: syn.load_voice_model(m)
for out, text, pitch, speed, inton in json.load(open(sys.argv[1])):
    q = syn.create_audio_query(text, 8)
    q.pitch_scale = pitch; q.speed_scale = speed; q.intonation_scale = inton
    q.pre_phoneme_length = 0.05; q.post_phoneme_length = 0.1
    open(out, "wb").write(syn.synthesis(q, 8)); print(out)
