"""オリジナルのBGMをプログラムで1から作る（他の人の曲・音源は使わない＝著作権の心配なし）。
2026-12-13 追加。X・スレッズ・YouTube 用のクイズ動画に小さく入れる（インスタは曲なし）。
使い方: python3 make_bgm.py <kanjii|tangoro> out.wav [秒数=14]
- kanjii : 和風の5音（ヨナ抜き）で、木琴＋琴っぽいはじく音＋やわらかいベース。ゆったり 96BPM
- tangoro: 明るい長調で、ベル＋ピアノっぽい音＋手拍子。少し速め 110BPM
すべて数式で作った音（正弦波・減衰）だけでできている。"""
import sys, numpy as np
from scipy.io import wavfile

SR = 44100
kind = sys.argv[1]; out = sys.argv[2]; dur = float(sys.argv[3]) if len(sys.argv) > 3 else 14.0
N = int(SR * dur); L = np.zeros(N); R = np.zeros(N)
f = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def put(sig, t, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[: N - i]
    L[i:i+len(s)] += s * (1 - pan) * 0.5 * 2 ** 0.5 * 0.71
    R[i:i+len(s)] += s * (1 + pan) * 0.5 * 2 ** 0.5 * 0.71

def pluck(m, d=0.9, bright=3, decay=5.0):
    t = np.arange(int(d * SR)) / SR; fr = f(m)
    s = sum(np.sin(2*np.pi*fr*k*t) / k**1.6 for k in range(1, bright+1))
    env = np.exp(-decay*t) * np.minimum(1, t/0.004)
    return s * env

def bell(m, d=1.2):
    t = np.arange(int(d * SR)) / SR; fr = f(m)
    s = np.sin(2*np.pi*fr*t) + 0.4*np.sin(2*np.pi*fr*2.76*t)*np.exp(-6*t) + 0.2*np.sin(2*np.pi*fr*5.4*t)*np.exp(-9*t)
    return s * np.exp(-3.2*t) * np.minimum(1, t/0.003)

def bass(m, d=0.5):
    t = np.arange(int(d * SR)) / SR
    return np.sin(2*np.pi*f(m)*t) * np.exp(-3*t) * np.minimum(1, t/0.01)

def clap(d=0.15):
    n = int(d*SR); t = np.arange(n)/SR
    rng = np.random.default_rng(7); s = rng.standard_normal(n)
    s = np.convolve(s, np.ones(6)/6, 'same') - np.convolve(s, np.ones(40)/40, 'same')
    return s * np.exp(-30*t)

if kind == 'kanjii':
    bpm = 96; beat = 60/bpm
    # ヨナ抜き長音階（ド・レ・ミ・ソ・ラ）でつくった4小節のメロディ（オリジナル）
    mel = [(72,1),(74,.5),(76,.5),(79,1),(76,1), (74,1),(72,.5),(69,.5),(72,2),
           (76,1),(79,.5),(81,.5),(79,1),(76,1), (74,.5),(76,.5),(74,.5),(69,.5),(72,2)]
    chords = [48, 45, 41, 43]  # ド・ラ・ファ・ソ（ベース）
    t = 0.0; bar = 4*beat
    while t < dur:
        mt = t
        for m, l in mel:
            put(pluck(m, d=1.2, bright=4, decay=3.5)*0.22, mt, pan=0.2); mt += l*beat
        for b in range(8):
            c = chords[b % 4]
            for k in range(4):
                put(bass(c, 0.45)*0.30, t + b*bar + k*beat)
                if k in (1, 3): put(pluck(c+24+7, 0.4, 2, 9)*0.08, t + b*bar + k*beat, pan=-0.3)
        t += 8*bar
else:
    bpm = 110; beat = 60/bpm
    mel = [(76,.5),(79,.5),(81,.5),(79,.5),(76,1),(72,1), (74,.5),(76,.5),(79,1),(74,2),
           (76,.5),(79,.5),(84,.5),(83,.5),(81,1),(79,1), (77,.5),(76,.5),(74,1),(72,2)]
    chords = [(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62])]
    t = 0.0; bar = 4*beat
    while t < dur:
        mt = t
        for m, l in mel:
            put(bell(m)*0.16, mt, pan=0.25); mt += l*beat
        for b in range(8):
            root, tri = chords[b % 4]
            for k in range(4):
                put(bass(root, 0.4)*0.28, t + b*bar + k*beat)
                if k in (1, 3):
                    put(clap()*0.07, t + b*bar + k*beat, pan=-0.2)
                    for n in tri: put(pluck(n, 0.35, 3, 8)*0.05, t + b*bar + k*beat + beat/2, pan=-0.3)
        t += 8*bar

st = np.stack([L, R], 1)
fade = int(0.8*SR); st[-fade:] *= np.linspace(1, 0, fade)[:, None]; st[:int(0.05*SR)] *= np.linspace(0, 1, int(0.05*SR))[:, None]
st = st / np.max(np.abs(st)) * 0.5  # 頭打ち -6dB
wavfile.write(out, SR, (st * 32767).astype(np.int16))
print(out, dur)
