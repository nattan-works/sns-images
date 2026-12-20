#!/usr/bin/env python3
"""動きも音もない「間」を見つけて、切る区間を出す（2026-12-14 本人「短くしてみよう」）
使い方: find_cuts.py 音のない版.mp4 [最短の間=0.7] [残す長さ=0.35]
出力: 切る区間 start-end を JSON で（他の版にも同じ区間を使う）"""
import subprocess, sys, json, re, numpy as np
f=sys.argv[1]; MIN=float(sys.argv[2]) if len(sys.argv)>2 else 0.7; KEEP=float(sys.argv[3]) if len(sys.argv)>3 else 0.35
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,192,108).astype(np.int16)
d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2)); static=np.concatenate([[False],d<0.3])
log=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=n=-42dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',log)]; se=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',log)]
dur=len(a)/30; se+= [dur]*(len(ss)-len(se))
sil=np.zeros(len(a),bool)
for s,e in zip(ss,se): sil[int(s*30):int(e*30)]=True
both=static&sil; cuts=[]; i=0
while i<len(both):
    if both[i]:
        j=i
        while j<len(both) and both[j]: j+=1
        L=(j-i)/30
        if L>=MIN and j<len(both)-3: cuts.append([round(i/30+KEEP,3),round(j/30-0.05,3)])
        i=j
    else: i+=1
print(json.dumps({'dur':round(dur,3),'cuts':cuts,'saved':round(sum(e-s for s,e in cuts),2)}))
