"""自己紹介動画（約12秒）"""
import sys, subprocess, os
sys.path.insert(0, "/home/claude/sns/kanjii")
from make_reel import mascot, font, FB, FBOLD, FM, BG, RED, INK, MUTED, SOFT, W, H, center_text, REPO, dur
from make_brand import waves, chips
from PIL import Image, ImageDraw

OUT = "/home/claude/sns-images/kanjii-ramen/intro"
os.makedirs(OUT, exist_ok=True)
tmp = "/tmp/intro"; os.makedirs(tmp, exist_ok=True)


def red_bg():
    im = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(im)
    waves(d, W, H, (214, 92, 70), r=150)
    return im, d


fr = []
# 1 あいさつ
im, d = red_bg()
d.rounded_rectangle((90, 420, W - 90, 900), 60, fill=BG)
center_text(d, 470, "Hi! I'm Kanjii.", font(FB, 110), RED)
center_text(d, 640, "A ramen grandpa from Japan", font(FBOLD, 58), INK)
center_text(d, 740, "かんじい", font(FB, 64), MUTED)
m = mascot(620); im.paste(m, ((W - m.width) // 2, 980), m)
fr.append(("hi", im, 2.8))

# 2 毎日1語（音声つき）
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
center_text(d, 300, "Every day, I teach you", font(FBOLD, 64), INK)
center_text(d, 400, "1 Japanese word", font(FB, 96), RED)
center_text(d, 600, "ラーメン", font(FB, 200), INK)
center_text(d, 860, "ramen", font(FM, 70), MUTED)
m = mascot(480); im.paste(m, ((W - m.width) // 2, 1120), m)
fr.append(("word", im, 3.4))

# 3 中身
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
center_text(d, 300, "With Kanjii, you get:", font(FB, 80), INK)
items = ["Real Japanese audio", "Example sentences", "Culture notes", "Anime, food & daily life words"]
y = 470
for t in items:
    d.rounded_rectangle((110, y, W - 110, y + 130), 40, fill=SOFT)
    d.ellipse((150, y + 40, 200, y + 90), fill=RED)
    d.text((240, y + 32), t, font=font(FBOLD, 48), fill=INK)
    y += 160
m = mascot(430); im.paste(m, ((W - m.width) // 2, 1150), m)
fr.append(("list", im, 3.2))

# 4 今日から
im, d = red_bg()
d.rounded_rectangle((90, 380, W - 90, 980), 60, fill=BG)
center_text(d, 430, "Starting today!", font(FB, 110), RED)
center_text(d, 600, "Follow for 1 word a day", font(FBOLD, 62), INK)
center_text(d, 700, "Tell me: why are you", font(FBOLD, 56), MUTED)
center_text(d, 780, "learning Japanese?", font(FBOLD, 56), MUTED)
m = mascot(560); im.paste(m, ((W - m.width) // 2, 1060), m)
fr.append(("end", im, 3.0))

inputs, filt = [], []
for i, (n, im, t) in enumerate(fr):
    p = f"{tmp}/{n}.png"; im.save(p)
    inputs += ["-i", p]
    filt.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(1+0.0009*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(t*30)}:s=1080x1920:fps=30,setsar=1[v{i}]")
filt.append("".join(f"[v{i}]" for i in range(len(fr))) + f"concat=n={len(fr)}:v=1:a=0[v]")
total = sum(t for _, _, t in fr)
wa = f"{REPO}/data/audio-src/c-0011.mp3"
s1 = fr[0][2] + 0.4; s2 = s1 + dur(wa) + 0.7
a0 = len(fr)
inputs += ["-i", wa, "-i", wa]
filt.append(f"[{a0}:a]adelay={int(s1*1000)}|{int(s1*1000)}[a1]")
filt.append(f"[{a0+1}:a]adelay={int(s2*1000)}|{int(s2*1000)}[a2]")
filt.append(f"[a1][a2]amix=inputs=2:normalize=0,apad,atrim=0:{total:.2f}[a]")
out = f"{OUT}/00_intro.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                "-ar", "44100", "-movflags", "+faststart", out], check=True)
print(out, total)
