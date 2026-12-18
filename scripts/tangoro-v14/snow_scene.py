"""絵1枚に「軽い動き」を付けた場面の動画を作る（2026-12-17）。
WORLD.md の決まり：動く絵（約35クレジット）は週2〜3本。残りは絵1枚に雪・花びらが舞うなどの軽い動き。
  - 絵をゆっくり寄せる（1.00 → 1.04 倍）
  - 雪を降らせる（奥の小さい雪はゆっくり、手前の大きい雪は速く）
使い方: python3 snow_scene.py 絵.png 出力.mp4 [--sec 5] [--kind snow|sakura|none]
  ※ 家の中（寺子屋・家・茶屋の中）の場面は --kind none（寄せるだけ）。家の中に雪や花びらは降らない（2026-12-17 本人「家の中に雪は降らない！ありえないことをしない」）
出力は 1080x1920・30fps。build_v15scene.py の scene / ochi_anim にそのまま使える（sy は 0）。"""
import argparse, subprocess, math
import numpy as np, cv2

ap = argparse.ArgumentParser(); ap.add_argument('img'); ap.add_argument('out')
ap.add_argument('--sec', type=float, default=5.0); ap.add_argument('--kind', default='snow'); ap.add_argument('--seed', type=int, default=7)
a = ap.parse_args()
W, H, FPS = 1080, 1920, 30
N = int(a.sec * FPS)
src = cv2.imread(a.img, cv2.IMREAD_COLOR)
src = cv2.resize(src, (W, int(src.shape[0] * W / src.shape[1])), interpolation=cv2.INTER_AREA)
if src.shape[0] < H:  # 縦が足りなければ下をのばす
    src = cv2.copyMakeBorder(src, 0, H - src.shape[0], 0, 0, cv2.BORDER_REPLICATE)
src = src[:H]
rng = np.random.default_rng(a.seed)
# 雪のつぶ：x, y, 半径, 速さ, ゆれ幅, ゆれの位相
P = []
for layer, (n, r0, r1, v0, v1, al) in enumerate([(70, 2, 4, 60, 110, 0.55), (45, 4, 7, 120, 200, 0.75), (14, 8, 12, 230, 320, 0.85)]):
    for _ in range(n):
        P.append((rng.uniform(0, W), rng.uniform(0, H), rng.uniform(r0, r1), rng.uniform(v0, v1), rng.uniform(10, 40), rng.uniform(0, 6.28), al))
col = (255, 255, 255) if a.kind == 'snow' else (200, 180, 255)  # BGR（桜はうすいピンク）
ff = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS
    z = 1.0 + 0.04 * (i / max(1, N - 1))
    M = cv2.getRotationMatrix2D((W / 2, H * 0.55), 0, z)
    fr = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for al in (() if a.kind == 'none' else (0.55, 0.75, 0.85)):
        lay = fr.copy()
        for x, y, r, v, sw, ph, a0 in P:
            if a0 != al: continue
            yy = (y + v * t) % (H + 40) - 20
            xx = (x + sw * math.sin(ph + t * 1.3)) % W
            cv2.circle(lay, (int(xx * 4), int(yy * 4)), int(r * 4), col, -1, cv2.LINE_AA, shift=2)
        fr = cv2.addWeighted(lay, al, fr, 1 - al, 0)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
print(a.out, N, 'frames')
