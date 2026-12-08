"""アイコンとバナー（YouTube 2560x1440、X 1500x500）を作る"""
import sys, math
sys.path.insert(0, "/home/claude/sns/kanjii")
from make_reel import mascot, font, FB, FBOLD, FM, BG, RED, INK, MUTED
from PIL import Image, ImageDraw

OUT = "/home/claude/sns-images/kanjii-ramen/brand"
import os; os.makedirs(OUT, exist_ok=True)


def waves(d, w, h, color, r=60):
    # 青海波（せいがいは）風の模様
    for row, y in enumerate(range(-r, h + r, r // 2)):
        off = 0 if row % 2 == 0 else r
        for x in range(-r * 2 + off, w + r * 2, r * 2):
            for k in range(3):
                rr = r - k * 18
                d.arc((x - rr, y - rr, x + rr, y + rr), 180, 360, fill=color, width=5)


def chips(d, items, x, y, size, gap=26):
    f = font(FB, size)
    for t in items:
        tw = d.textlength(t, font=f)
        d.rounded_rectangle((x, y, x + tw + size, y + size * 1.6), size, fill=(246, 225, 218))
        d.text((x + size / 2, y + size * 0.22), t, font=f, fill=INK)
        x += tw + size + gap
    return x


def banner(W, H, safe_w, safe_h, name, shift=0):
    im = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(im)
    waves(d, W, H, (214, 92, 70), r=int(H / 12))
    cx, cy = W // 2 + shift, H // 2
    sx0, sy0 = cx - safe_w // 2, cy - safe_h // 2
    # 中央の安全な範囲にまとめる
    d.rounded_rectangle((sx0, sy0, sx0 + safe_w, sy0 + safe_h), int(safe_h * 0.12), fill=BG)
    m = mascot(int(safe_h * 0.92))
    im.paste(m, (sx0 + int(safe_h * 0.08), sy0 + (safe_h - m.height) // 2), m)
    tx = sx0 + int(safe_h * 0.08) + m.width + int(safe_h * 0.10)
    t1 = int(safe_h * 0.24)
    d.text((tx, sy0 + int(safe_h * 0.12)), "KANJII RAMEN", font=font(FB, t1), fill=RED)
    d.text((tx, sy0 + int(safe_h * 0.12) + t1 + 4), "Learn 1 Japanese word a day", font=font(FBOLD, int(t1 * 0.48)), fill=INK)
    chips(d, ["ラーメン", "推し", "先輩", "温泉"], tx, sy0 + int(safe_h * 0.68), int(t1 * 0.36))
    im.save(f"{OUT}/{name}", quality=92)


def icon(size=1080):
    im = Image.new("RGB", (size, size), RED)
    d = ImageDraw.Draw(im)
    waves(d, size, size, (214, 92, 70), r=size // 10)
    pad = int(size * 0.06)
    d.ellipse((pad, pad, size - pad, size - pad), fill=BG)
    m = mascot(int(size * 0.74))
    im.paste(m, ((size - m.width) // 2, (size - m.height) // 2 + int(size * 0.02)), m)
    im.save(f"{OUT}/icon.png")


icon()
banner(2560, 1440, 1546, 423, "youtube_banner_2560x1440.jpg")
banner(1500, 500, 1040, 330, "x_header_1500x500.jpg", shift=150)
print("ok")
