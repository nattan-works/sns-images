"""できあがったかんじいの動画のオチの場面（最後の「Send this to a friend」の画面）だけに、アプリ案内の札を重ねる（2026-12-13）。
オチの始まりは、下の帯に赤い文字（Send this to a friend）が出たところを画素で見つけて決める。
例文のカラオケ（赤字）とまちがえないよう、Send this to a friend の行（y 1385〜1435）だけを見る。
usage: python3 add_cta.py in.mp4 cta.png out.mp4"""
import sys, subprocess, numpy as np
src, cta, out = sys.argv[1:4]
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', src, '-vf', 'crop=1080:50:0:1385', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
d = np.frombuffer(raw, np.uint8).reshape(-1, 50, 1080, 3).astype(int)
m = ((d[..., 0] > 170) & (d[..., 1] < 110) & (d[..., 2] < 90)).sum(axis=(1, 2)) > 1500
n = len(m)
# うしろから見て、最後のかたまり（オチ）を探す
e = n - 1
while e > 0 and not m[e]: e -= 1
s = e
while s > 0 and m[s - 1]: s -= 1
t0, t1 = s / 30, (e + 1) / 30
subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', src, '-loop', '1', '-i', cta, '-filter_complex',
                f"[1:v]format=rgba[c];[0:v][c]overlay=0:0:shortest=1:enable='between(t,{t0:.3f},{t1:.3f})',format=yuv420p[v]",
                '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print(out, round(t0, 2), round(t1, 2), n / 30)
