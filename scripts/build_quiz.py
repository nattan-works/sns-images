"""Kanjii Ramen ショート v3（クイズ形式）の組み立て（場面PNG＋アプリの音声 → mp4）。
使い方: python3 build_quiz.py quiz.json frames_dir out_dir kanjii_ramen_repo
流れ: 問題(単語の音声1回) → 3・2・1 → 正解(単語の音声) → 例文(例文の音声) → 終わり（約15秒）
"""
import json, subprocess, sys, os
data, fdir, odir, repo = sys.argv[1:5]
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).strip())
os.makedirs(odir, exist_ok=True)
for w in json.load(open(data)):
    wa=f"{repo}/data/audio-src/{w['id']}.mp3"; ea=f"{repo}/data/audio-src/{w['id']}-ex.mp3"
    dw,de=dur(wa),dur(ea)
    t={"q":max(1.8,0.3+dw+0.4),"q3":1.0,"q2":1.0,"q1":1.0,"ans":max(2.6,0.3+dw+1.3),"example":max(4.0,0.3+de+1.2),"end":2.8}
    names=list(t); inputs,filt=[],[]
    for i,n in enumerate(names):
        inputs+=["-loop","1","-t",f"{t[n]:.2f}","-i",f"{fdir}/{w['file']}/{n}.png"]
        filt.append(f"[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(len(names)))+f"concat=n={len(names)}:v=1:a=0[v]")
    start=lambda n: sum(t[k] for k in names[:names.index(n)])
    starts=[0.3, start("ans")+0.3, start("example")+0.3]; total=sum(t.values())
    inputs+=["-i",wa,"-i",wa,"-i",ea]; base=len(names)
    for k,st in enumerate(starts):
        ms=int(st*1000); filt.append(f"[{base+k}:a]adelay={ms}|{ms}[a{k}]")
    filt.append(f"[a0][a1][a2]amix=inputs=3:normalize=0,apad,atrim=0:{total:.2f}[a]")
    out=f"{odir}/{w['file']}_quiz.mp4"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",";".join(filt),"-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","44100","-movflags","+faststart",out],check=True)
    print(out, f"{total:.1f}s")
