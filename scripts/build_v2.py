"""Kanjii Ramen ショート v2 の組み立て（場面PNG＋アプリの音声 → mp4）。
使い方: python3 build_v2.py words_v2.json frames_dir out_dir kanjii_ramen_repo
"""
import json, subprocess, sys, os
data, fdir, odir, repo = sys.argv[1:5]
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).strip())
os.makedirs(odir, exist_ok=True)
for w in json.load(open(data)):
    wa=f"{repo}/data/audio-src/{w['id']}.mp3"; ea=f"{repo}/data/audio-src/{w['id']}-ex.mp3"
    dw,de=dur(wa),dur(ea)
    t={"hook":1.8,"word":max(3.4,0.3+dw*2+1.2),"meaning":2.6,"example":max(4.0,0.3+de+1.0),"end":3.0}
    inputs,filt=[],[]
    for i,(n,d) in enumerate(t.items()):
        inputs+=["-i",f"{fdir}/{w['file']}/{n}.png"]; fr=int(d*30)
        filt.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(1+0.0008*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30,setsar=1[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(5))+"concat=n=5:v=1:a=0[v]")
    s1=t["hook"]+0.3; s2=s1+dw+0.6; s3=t["hook"]+t["word"]+t["meaning"]+0.3; total=sum(t.values())
    inputs+=["-i",wa,"-i",wa,"-i",ea]
    for k,(st) in enumerate([s1,s2,s3]):
        ms=int(st*1000); filt.append(f"[{5+k}:a]adelay={ms}|{ms}[a{k}]")
    filt.append(f"[a0][a1][a2]amix=inputs=3:normalize=0,apad,atrim=0:{total:.2f}[a]")
    out=f"{odir}/{w['file']}_v2.mp4"
    subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-filter_complex",";".join(filt),"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","44100","-movflags","+faststart",out],check=True)
    print(out, f"{total:.1f}s")
