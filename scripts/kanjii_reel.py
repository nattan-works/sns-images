"""Kanjii Ramen 1語ショート動画（1080x1920、約17秒）を作る。
使い方: python3 make_reel.py <words.json> <outdir>
words.json: [{id, hook, hook_sub, word, reading, romaji, meaning_en, example_ja, example_en, kanjii_says}]
"""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = "/home/claude/kanjii-ramen"
W, H = 1080, 1920
BG = (251, 242, 233)
INK = (43, 36, 32)
MUTED = (111, 101, 93)
RED = (200, 69, 44)
SOFT = (246, 225, 218)
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
FBOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FM = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"


def font(path, size):
    return ImageFont.truetype(path, size, index=0)  # index0 = JP


def mascot(size):
    cache = f"/tmp/kanjii_cut_{size}.png"
    if os.path.exists(cache):
        return Image.open(cache)
    im = Image.open(f"{REPO}/apps/web/public/character/kanjii-3.png").convert("RGBA")
    # 背景のクリーム色を、四隅からの塗りつぶしで透明にする
    sentinel = (255, 0, 255, 255)
    for c in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]:
        ImageDraw.floodfill(im, c, sentinel, thresh=40)
    px = im.load()
    alpha = Image.new("L", im.size, 255)
    ap = alpha.load()
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y] == sentinel:
                ap[x, y] = 0
    alpha = alpha.filter(ImageFilter.GaussianBlur(2))
    im.putalpha(alpha)
    im = im.crop(im.getbbox())
    im.thumbnail((size, size), Image.LANCZOS)
    im.save(cache)
    return im


def center_text(d, y, text, f, fill, max_w=W - 160, spacing=14):
    # 幅に合わせて折り返し（英語は単語、日本語は文字）
    lines = []
    for para in text.split("\n"):
        if any(ord(ch) > 0x3000 for ch in para):
            cur = ""
            for ch in para:
                if d.textlength(cur + ch, font=f) > max_w:
                    lines.append(cur); cur = ch
                else:
                    cur += ch
            lines.append(cur)
        else:
            cur = ""
            for wd in para.split(" "):
                t = (cur + " " + wd).strip()
                if d.textlength(t, font=f) > max_w:
                    lines.append(cur); cur = wd
                else:
                    cur = t
            lines.append(cur)
    lh = f.size + spacing
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=f)
        d.text(((W - w) / 2, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh


def base(step, total=4):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # 上の帯（ブランド）
    d.text((80, 150), "KANJII RAMEN", font=font(FB, 40), fill=RED)
    d.text((80, 200), "1 Japanese word a day", font=font(FM, 32), fill=MUTED)
    # 進み具合の点
    for i in range(total):
        x = W - 80 - (total - i) * 44
        d.ellipse((x, 172, x + 24, 196), fill=RED if i <= step else (232, 223, 212))
    return im, d


def bubble(im, text, y=1180):
    d = ImageDraw.Draw(im)
    m = mascot(380)
    im.paste(m, (60, y + 60), m)
    f = font(FBOLD, 44)
    x0, x1 = 470, W - 70
    lines = textwrap.wrap(text, 22)
    h = len(lines) * 62 + 60
    d.rounded_rectangle((x0, y, x1, y + h), 36, fill=(255, 255, 255), outline=(232, 223, 212), width=3)
    d.polygon([(x0, y + h - 60), (x0 - 40, y + h - 10), (x0 + 10, y + h - 30)], fill=(255, 255, 255))
    for i, ln in enumerate(lines):
        d.text((x0 + 36, y + 30 + i * 62), ln, font=f, fill=INK)


def frames(w):
    out = []
    # 1) つかみ（答えを見せない）
    im = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(im)
    y = center_text(d, 560, w["hook"], font(FB, 92), (255, 255, 255), spacing=24)
    if w.get("hook_sub"):
        center_text(d, y + 40, w["hook_sub"], font(FBOLD, 52), (255, 228, 214))
    m = mascot(420)
    d.ellipse((W//2-290, 1100, W//2+290, 1680), fill=BG)
    im.paste(m, ((W - m.width) // 2, 1170), m)
    out.append(("hook", im))

    # 2) 単語（音声）
    im, d = base(0)
    fs = 300 if len(w["word"]) <= 2 else (220 if len(w["word"]) <= 4 else 150)
    center_text(d, 430, w["word"], font(FB, fs), INK)
    kana_only = all(not (0x4e00 <= ord(c) <= 0x9fff) for c in w["word"])
    y = 430 + fs + 90
    if not kana_only:
        y = center_text(d, y, w["reading"], font(FBOLD, 84), RED)
    center_text(d, y + 10, w["romaji"], font(FM, 64), MUTED)
    bubble(im, "Say it with me!", 1260)
    out.append(("word", im))

    # 3) 意味
    im, d = base(1)
    center_text(d, 380, w["word"], font(FB, 130), INK)
    center_text(d, 560, w['romaji'] if all(not (0x4e00 <= ord(c) <= 0x9fff) for c in w["word"]) else f"{w['reading']}  ·  {w['romaji']}", font(FBOLD, 52), RED)
    d.text((80, 760), "MEANING", font=font(FB, 40), fill=MUTED)
    center_text(d, 830, w["meaning_en"], font(FB, 80), INK, spacing=20)
    bubble(im, w.get("meaning_hint", "Now you know it!"), 1260)
    out.append(("meaning", im))

    # 4) 例文（音声）
    im, d = base(2)
    d.text((80, 380), "EXAMPLE", font=font(FB, 40), fill=MUTED)
    d.rounded_rectangle((70, 450, W - 70, 1000), 40, fill=(255, 255, 255))
    y = center_text(d, 510, w["example_ja"], font(FB, 66), INK, max_w=W - 240, spacing=22)
    center_text(d, y + 50, w["example_en"], font(FM, 50), MUTED, max_w=W - 240)
    bubble(im, "Listen again!", 1260)
    out.append(("example", im))

    # 5) 文化メモ
    im, d = base(3)
    d.text((80, 380), "CULTURE NOTE", font=font(FB, 40), fill=RED)
    d.rounded_rectangle((70, 450, W - 70, 1000), 40, fill=SOFT)
    center_text(d, 520, w["culture"], font(FBOLD, 60), INK, max_w=W - 240, spacing=22)
    bubble(im, w.get("kanjii_says", "Follow for tomorrow's word!"), 1260)
    out.append(("culture", im))

    # 6) 締め（ループ）
    im = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(im)
    center_text(d, 520, w["word"], font(FB, 200 if len(w["word"]) <= 4 else 130), (255, 255, 255))
    center_text(d, 860, "Did you get it?", font(FB, 80), (255, 255, 255))
    center_text(d, 980, "Comment it in Japanese!", font(FBOLD, 50), (255, 228, 214))
    m = mascot(380)
    d.ellipse((W//2-270, 1100, W//2+270, 1640), fill=BG)
    im.paste(m, ((W - m.width) // 2, 1170), m)
    out.append(("end", im))
    return out


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def build(w, outdir):
    tmp = f"/tmp/reel_{w['id']}"
    os.makedirs(tmp, exist_ok=True)
    wa = f"{REPO}/data/audio-src/{w['id']}.mp3"
    ea = f"{REPO}/data/audio-src/{w['id']}-ex.mp3"
    dw, de = dur(wa), dur(ea)
    # 場面の長さ（秒）
    t = {"hook": 1.8, "word": max(3.6, 0.4 + dw * 2 + 1.4), "meaning": 3.0,
         "example": max(4.2, 0.4 + de + 1.0), "culture": 4.5, "end": 2.0}
    fr = frames(w)
    parts = []
    for name, im in fr:
        p = f"{tmp}/{name}.png"; im.save(p)
        parts.append((p, t[name]))
    # 映像：各場面を少しずつズーム（動きを出す）
    inputs, filt = [], []
    for i, (p, d) in enumerate(parts):
        inputs += ["-i", p]
        n = int(d * 30)
        filt.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(1+0.0009*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=0[v]")
    # 音声：単語2回（場面2）、例文（場面4）
    s_word = t["hook"] + 0.4
    s_word2 = s_word + dw + 0.9
    s_ex = t["hook"] + t["word"] + t["meaning"] + 0.4
    total = sum(t.values())
    a0 = len(parts)
    inputs += ["-i", wa, "-i", wa, "-i", ea]
    filt.append(f"[{a0}:a]adelay={int(s_word*1000)}|{int(s_word*1000)}[a1]")
    filt.append(f"[{a0+1}:a]adelay={int(s_word2*1000)}|{int(s_word2*1000)}[a2]")
    filt.append(f"[{a0+2}:a]adelay={int(s_ex*1000)}|{int(s_ex*1000)}[a3]")
    filt.append(f"[a1][a2][a3]amix=inputs=3:normalize=0,apad,atrim=0:{total:.2f}[a]")
    out = f"{outdir}/{w['file']}.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filt),
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    # 表紙（つかみの画面）
    fr[0][1].save(f"{outdir}/{w['file']}_cover.jpg", quality=90)
    return out, total


if __name__ == "__main__":
    words = json.load(open(sys.argv[1]))
    only = sys.argv[3] if len(sys.argv) > 3 else None
    for w in words:
        if only and w["id"] != only:
            continue
        o, t = build(w, sys.argv[2])
        print(o, f"{t:.1f}s")
