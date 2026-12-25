# 長さを12〜13秒に縮める（2026-12-26 本人「動画がながく感じる」）。声の言葉は同じ、間だけつめる。オチの「Ho ho.」は外す
import json,subprocess
V='../week3/voice/';W='../week2/v13en/voice/'
def seg(src,parts,dst,tempo=1.0):
    n=len(parts);f=';'.join(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-.03:.3f}:d=0.03[s{i}]' for i,(a,b) in enumerate(parts))
    f+=';'+''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,atempo={tempo}[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',f,'-map','[o]','-ar','44100',dst],check=True)
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dst]))
d={}
d['a']=seg(V+'konbini_a.wav',[(0,1.40),(1.72,2.40)],'voice/a.wav')
d['e']=seg(V+'konbini_e.wav',[(.08,1.92)],'voice/e.wav')
d['o']=seg(V+'konbini_ochi.wav',[(.83,3.05),(3.17,4.33)],'voice/ochi.wav',1.08)
d['yt']=seg(W+'again_renge.wav',[(0,.70),(1.12,1.98)],'voice/again.wav')
d['ig']=seg(W+'save_renge.wav',[(0,.67),(1.10,2.54)],'voice/save.wav')
print(d)
for k in('ig','yt'):
    s=json.load(open(f'1228_konbini_{k}.json'));cd=.9;an=cd+3;ex=round(an+.05+d['a']+.05,2);oc=round(ex+.05+d['e']+.2,2);sv=round(oc+.08+d['o']+.08,2);end=round(sv+d[k]+.35,2)
    s['T']=dict(cd=cd,ans=an,ex=ex,ochi=oc,end=end)
    s['voices']=[[V+'konbini_q.wav',.05],['voice/a.wav',an+.05],['voice/e.wav',ex+.05],['voice/ochi.wav',oc+.08],['voice/again.wav' if k=='yt' else 'voice/save.wav',sv]]
    s.update(karaoke_at=round(ex+.1,2),karaoke_len=round(d['e']-.1,2),ex_teaser_at=round(ex+.3,2),teaser_delay=.35)
    json.dump(s,open(f'1228_konbini_{k}.json','w'),ensure_ascii=False,indent=1);print(k,s['T'])
