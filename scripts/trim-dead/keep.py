#!/usr/bin/env python3
# 使い方: keep.py in.mp4 out.mp4 "0-0.8,1.9-8.6,..."  （残す区間をつないで1本にする。つなぎ目は短く溶かす）
import sys,subprocess
i,o,spec=sys.argv[1:4]; seg=[tuple(map(float,s.split('-'))) for s in spec.split(',')]
fl=[];n=len(seg)
for k,(a,b) in enumerate(seg):
    fl.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03}:d=0.03[a{k}]")
fl.append(''.join(f'[v{k}][a{k}]' for k in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
print(o,subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]).decode().strip())
