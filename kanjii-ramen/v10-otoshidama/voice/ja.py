# 日本語の声：VOICEVOX 春日部つむぎ（style 8）
import sys,glob
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
ort=Onnxruntime.load_once(filename=glob.glob('/home/claude/vv/**/libvoicevox_onnxruntime.so*',recursive=True)[0])
s=Synthesizer(ort,OpenJtalk('/home/claude/vv/open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open('/home/claude/vv/0.vvm') as m:s.load_voice_model(m)
for out,t,p,inton in (('otoshidama','お年玉',0,1.1),('rengechan_e','れんげちゃんえ',0,1.1),('kanjii_e','かんじいえ',0,1.1),('arigato_renge','お年玉、ありがとう！',0,1.25),('arigato_guru','お年玉、ありがとう！',.05,1.15)):
    q=s.create_audio_query(t,8);q.pitch_scale=p;q.intonation_scale=inton;q.speed_scale=1.0;q.pre_phoneme_length=.05;q.post_phoneme_length=.12
    open(out+'.wav','wb').write(s.synthesis(q,8));T=.05;r=[]
    for a in q.accent_phrases:
        for m in a.moras:r.append((m.text,round(T,2)));T+=(m.consonant_length or 0)+m.vowel_length
        pm=a.pause_mora
        if pm:T+=pm['vowel_length'] if isinstance(pm,dict) else pm.vowel_length
    print(out,round(T,2),r)
