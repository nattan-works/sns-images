"""Kanjii Ramen ショート v4（クイズ＋かんじいの場面イラスト）の組み立て。2026-12-11
声は week1-v2 の動画から切り出し（単語・例文）、音量をそろえる。正解の画面で単語の声を2回出す。
実行場所: Higgsfield の作業サーバー（~/kj/q）。場面イラストは ~/kj/ill/<NN>_t.png（背景を抜いたもの）。
使い方: PW=/usr/local/lib/node_modules/playwright node kanjii_quiz_ill.js quiz.json ../ill frames && python3 build_quiz_ill.py
A = {file: (単語の声の開始秒, 長さ, 例文の声の開始秒, 長さ)}  ※ v2 動画の中の位置
"""
import json, subprocess, os, re
A={'02_itadakimasu':(2.1,1.056,8.312,4.608),'03_oshi':(2.1,0.72,8.1,3.888),'04_senpai':(2.1,0.912,8.1,4.176),
   '05_onsen':(2.1,0.768,8.1,3.024),'06_mochi':(2.1,0.72,8.1,2.424),'07_jinja':(2.1,0.816,8.1,2.64)}
os.makedirs('aud',exist_ok=True); os.makedirs('out',exist_ok=True)
def peak(p):
    o=subprocess.run(['ffmpeg','-i',p,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: ([-0-9.]+) dB',o).group(1))
def cut(src,st,d,out):
    tmp=out+'.raw.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(st),'-t',str(d+0.08),'-i',src,'-vn','-af','afade=t=out:st=%.2f:d=0.08'%d,'-ar','44100','-ac','1',tmp],check=True)
    g=-1.5-peak(tmp)  # 声の大きさをそろえる（一番大きいところを -1.5dB に）
    subprocess.run(['ffmpeg','-y','-v','error','-i',tmp,'-af','volume=%.1fdB'%g,out],check=True)
for w in json.load(open('quiz.json')):
    f=w['file']; s1,dw,s3,de=A[f]; src=f'../repo/kanjii-ramen/week1-v2/{f}_v2.mp4'
    wa=f'aud/{f}_w.wav'; ea=f'aud/{f}_e.wav'; cut(src,s1,dw,wa); cut(src,s3,de,ea)
    t={'q':max(1.8,0.3+dw+0.5),'q3':1.0,'q2':1.0,'q1':1.0,'ans':max(3.2,0.3+dw*2+0.6+1.0),'example':max(4.0,0.3+de+1.2),'end':2.8}
    names=list(t); inp=[]; fl=[]
    for i,n in enumerate(names):
        inp+=['-loop','1','-t','%.2f'%t[n],'-i',f'frames/{f}/{n}.png']; fl.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}]')
    fl.append(''.join(f'[v{i}]' for i in range(len(names)))+f'concat=n={len(names)}:v=1:a=0[v]')
    st=lambda n: sum(t[k] for k in names[:names.index(n)])
    a=st('ans')+0.3
    plays=[(wa,0.3),(wa,a),(wa,a+dw+0.6),(ea,st('example')+0.3)]; total=sum(t.values()); b=len(names)
    for k,(p,s) in enumerate(plays):
        inp+=['-i',p]; ms=int(s*1000); fl.append(f'[{b+k}:a]adelay={ms}|{ms}[a{k}]')
    fl.append(''.join(f'[a{k}]' for k in range(len(plays)))+f'amix=inputs={len(plays)}:normalize=0,apad,atrim=0:{total:.2f}[a]')
    out=f'out/{f}_quiz.mp4'
    subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart',out],check=True)
    print(out,'%.1fs'%total)
