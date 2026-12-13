import math, io
import cairocffi as cairo
from PIL import Image

N = 24          # frames
DUR = 125       # ms per frame (3 s loop)
W, H = 1500, 1000
TY = 150                       # tangoro: header pasted at y=150
KX0, KY0, KS = 281, 322, 0.9    # kanjii: card (380,85) moved here, scaled
def kt(x, y): return KX0 + (x - 380) * KS, KY0 + (y - 85) * KS

def to_pil(surface):
    buf = surface.get_data()
    im = Image.frombuffer("RGBA", (W, H), bytes(buf), "raw", "BGRA", 0, 1)
    return im

def star(ctx, x, y, r, rgb, a):
    # 4-point sparkle
    ctx.save()
    ctx.translate(x, y)
    # glow
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r * 1.6)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.55 * a)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g)
    ctx.arc(0, 0, r * 1.6, 0, 2 * math.pi)
    ctx.fill()
    k = r * 0.22
    ctx.move_to(0, -r)
    ctx.curve_to(k, -k, k, -k, r, 0)
    ctx.curve_to(k, k, k, k, 0, r)
    ctx.curve_to(-k, k, -k, k, -r, 0)
    ctx.curve_to(-k, -k, -k, -k, 0, -r)
    ctx.close_path()
    ctx.set_source_rgba(*rgb, a)
    ctx.fill()
    ctx.restore()

def tangoro():
    base = Image.open("tangoro_threads_cover_1500x1000.jpg").convert("RGBA")
    pts = [(467, 45, 0.0), (620, 103, 0.35), (790, 32, 0.7), (1022, 55, 0.15),
           (1155, 148, 0.5), (490, 460, 0.85), (880, 458, 0.25), (1235, 395, 0.6)]
    frames = []
    for f in range(N):
        t = f / N
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        for x, y, ph in pts:
            v = math.sin(2 * math.pi * (t + ph))
            a = max(0.0, v) ** 1.5
            if a < 0.02:
                continue
            star(c, x, y + TY, 10 + 12 * a, (1.0, 0.88, 0.3), a)
        s.flush()
        frames.append(Image.alpha_composite(base, to_pil(s)).convert("RGB"))
    return frames

def kanjii():
    base = Image.open("kanjii_threads_cover_1500x1000.jpg").convert("RGBA")
    wisps = [(497, 0.0), (522, 0.33), (547, 0.66)]
    frames = []
    for f in range(N):
        t = f / N
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(2.6)
        for x0, ph in wisps:
            # 2 wavy strokes per wisp, each rising over one loop
            for k in range(2):
                p = (t + ph + k / 2) % 1.0      # 0 -> bottom, 1 -> top
                a = 0.75 * math.sin(math.pi * p)
                if a < 0.03:
                    continue
                ybot = 170 - 70 * p
                L = 26
                c.set_source_rgba(0.80, 0.62, 0.88, a)
                for i in range(13):
                    yy = ybot - L * i / 12
                    xx = x0 + 5 * math.sin(2 * math.pi * (i / 12 + p * 0.8 + ph))
                    px, py = kt(xx, yy)
                    if i == 0:
                        c.move_to(px, py)
                    else:
                        c.line_to(px, py)
                c.stroke()
        s.flush()
        frames.append(Image.alpha_composite(base, to_pil(s)).convert("RGB"))
    return frames

for name, fr in [("tangoro", tangoro()), ("kanjii", kanjii())]:
    pal = fr[0].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in fr]
    out = f"{name}_threads_cover_1500x1000.gif"
    q[0].save(out, save_all=True, append_images=q[1:], duration=DUR, loop=0, disposal=1)
    fr[0].save(f"{name}_f0.jpg"); fr[N // 4].save(f"{name}_f6.jpg")
    import os; print(out, os.path.getsize(out) // 1024, "KB")
