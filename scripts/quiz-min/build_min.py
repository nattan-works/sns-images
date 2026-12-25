#!/usr/bin/env python3
"""言葉を少なくしたクイズ動画（2026-12-17 見本）。
大きな（動く）絵が問題 → 一言の問い＋3択 → 3,2,1 → 答えはズバリ1語 → カラオケ例文 → 短いオチ → 最初に戻る。
使い方: python3 build_min.py spec.json 出力.mp4 [--no-bgm]
spec.json の項目は kanjii / tangoro の見本（quiz-min/*.json）を参照。
"""
import json, sys, os, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
S = 2  # 2倍で描いて縮める（なめらかにするため）
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
JPB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
EN = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SHIFT = 0  # spec の "scene_shift"（絵を下へずらす量）
LIGHT = False  # spec の "light": true：白い背景の形（影なし・文字は黒・縁取りは白。2026-12-26 かんじい新デザイン）
SAFE_R = 900  # 右のボタンの範囲（x>920）に入れない


def font(path, size):
    return ImageFont.truetype(path, int(size * S), index=0) if path.endswith("ttc") else ImageFont.truetype(path, int(size * S))


def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


class Canvas:
    def __init__(self):
        self.im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def rrect(self, x0, y0, x1, y1, r, fill, outline=None, width=0):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=outline, width=width * S)

    def circle(self, cx, cy, r, fill, outline=None, width=0):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill, outline=outline, width=width * S)

    def text_w(self, s, f):
        b = self.d.textbbox((0, 0), s, font=f)
        return (b[2] - b[0]) / S

    def text(self, x, y, s, f, fill, stroke=0, stroke_fill=None, anchor="la"):
        self.d.text((x * S, y * S), s, font=f, fill=fill, stroke_width=stroke * S, stroke_fill=stroke_fill, anchor=anchor)

    def runs(self, cx, y, runs, anchor_y="ms"):
        """色ちがいの文字を横に並べて、まん中そろえで書く。runs=[(文字, font, 色, 縁取り)]"""
        total = sum(self.text_w(t, f) for t, f, c, st in runs)
        x = cx - total / 2
        for t, f, c, st in runs:
            self.text(x, y, t, f, c, stroke=st, stroke_fill=(30, 25, 40, 255), anchor="l" + anchor_y[1])
            x += self.text_w(t, f)

    def out(self):
        return np.array(self.im.resize((W, H), Image.LANCZOS))


def grad(top_dark=True):
    """文字を読みやすくする、上と下のうすい影"""
    a = np.zeros((H, W, 4), np.uint8)
    if LIGHT:
        return a
    for y in range(0, 820):
        a[y, :, 3] = int(130 * (1 - y / 820) ** 1.3)
    return a


def draw_question(c, sp, state, show_badge=True, intro=False):
    """問い（上の空いている所だけに置く。キャラにかぶせない）。state: q / ans"""
    acc = hexc(sp["accent"])
    white = (255, 255, 255, 255)
    dark = (30, 25, 40, 255)
    qf, qs = (dark, white) if LIGHT else (white, dark)  # 問いの文字と縁取り
    dy = sp.get("dy", 0)
    if show_badge and "｜" in sp["q_badge"]:  # 学年つきの印（2026-12-17）：左の学年を白地に大きく、右に「3秒クイズ」
        g, q = sp["q_badge"].split("｜", 1)
        fg, fq = font(JP, 50), font(JP, 36)
        gw, qw = c.text_w(g, fg) + 50, c.text_w(q, fq) + 44
        x0 = 540 - (gw + qw) / 2
        c.rrect(x0, 280 + dy, x0 + gw + qw, 368 + dy, 44, acc)
        c.rrect(x0 + 6, 286 + dy, x0 + gw, 362 + dy, 38, white)
        c.text(x0 + 6 + (gw - 6) / 2, 324 + dy, g, fg, acc, anchor="mm")
        c.text(x0 + gw + qw / 2, 324 + dy, q, fq, white, anchor="mm")
    elif show_badge:  # 「3秒クイズ」の印（カウントダウン中はタイマーに変わる）
        fb = font(EN if sp["badge_en"] else JP, 38)
        bw = c.text_w(sp["q_badge"], fb) + 60
        c.rrect(540 - bw / 2, 290 + dy, 540 + bw / 2, 358 + dy, 34, acc)  # dy で下げる（2026-12-20 かんじいの黄色い札の形）
        c.text(540, 324 + dy, sp["q_badge"], fb, white, anchor="mm")
    if state == "q" and sp.get("power"):  # パワーワード（2026-12-18 本人「合うものだけ、合う回だけ」）：学年の札の上に小さく
        psz = sp.get("power_size", 46 if sp["power"].isascii() else 56)
        fp = font(EN, psz) if sp["power"].isascii() else font(JP, psz)  # かんじいは英語（2026-12-18）
        while c.text_w(sp["power"], fp) + 64 > 960 and psz > 40:  # 長い札は画面に収まるまで小さく（2026-12-20）
            psz -= 2
            fp = font(EN, psz) if sp["power"].isascii() else font(JP, psz)
        pw = c.text_w(sp["power"], fp) + 64
        py, ph = sp.get("power_y", 226), psz + 24
        c.rrect(540 - pw / 2, py - ph / 2, 540 + pw / 2, py + ph / 2, 18, (255, 214, 64, 255), outline=dark, width=4)
        c.text(540, py, sp["power"], fp, dark if LIGHT else (214, 40, 40, 255), anchor="mm")
    if state == "ans" and sp.get("ans_replaces_big"):
        fa = font(EN, sp.get("answer_big_size", 150)) if sp["answer_big"].isascii() else font(JP, sp.get("answer_big_size", 130))  # かんじいは答えを日本語の文字で（2026-12-18）
        c.text(540, sp.get("q_big_y", 455), sp["answer_big"], fa, acc, stroke=7, stroke_fill=white, anchor="mm")
    else:
        c.text(540, sp.get("q_big_y", 455), sp["q_big"], font(JP, sp.get("q_big_size", 130)), qf, stroke=8, stroke_fill=qs, anchor="mm")
    fsub = font(EN if sp["sub_en"] else JP, sp.get("q_small_size", 58))  # 問いかけの1行の大きさ（かんじいは大きめ 2026-12-17）
    if intro:
        return
    if state == "ans":
        c.text(540, sp.get("q_small_y", 565), sp["answer_sub"], fsub, acc, stroke=6, stroke_fill=white, anchor="mm")
    else:
        c.text(540, sp.get("q_small_y", 565), sp["q_small"], fsub, qf, stroke=5, stroke_fill=qs, anchor="mm")


def draw_teaser(c, sp, arrow_dx=0, text=None, cy=None, size=40):
    """答えのページで「次は例文」と予告する札（2026-12-17 本人決定）。「3秒クイズ」の印と同じ場所に、白地＋色文字で出す。
    ▶ だけ arrow_dx だけ右にずらせる（ピョコピョコ動かすため。札の幅は変えない）"""
    acc = hexc(sp["accent"])
    ft = font(JP, size)
    dy = sp.get("dy", 0)
    txt = text if text is not None else sp["teaser"]
    body = txt.rstrip("▶ ").rstrip()
    arrow = "▶" if txt.rstrip().endswith("▶") else ""
    if cy is not None:  # 例文のページの予告（2026-12-20）：札のまん中の高さを cy にする
        dy = cy - 324
    bw = c.text_w(body, ft)
    aw = c.text_w(" " + arrow, ft) if arrow else 0
    tw = bw + aw + 70 + (14 if arrow else 0)
    c.rrect(540 - tw / 2, 286 + dy, 540 + tw / 2, 362 + dy, 38, (255, 255, 255, 250), outline=acc, width=4)
    x = 540 - (bw + aw) / 2 - (7 if arrow else 0)
    c.text(x, 324 + dy, body, ft, acc, anchor="lm")
    if arrow:
        c.text(x + bw + c.text_w(" ", ft) + arrow_dx, 324 + dy, arrow, ft, acc, anchor="lm")


def draw_timer(c, sp, n, frac):
    acc = hexc(sp["accent"])
    cx, cy, r = 540, 322 + sp.get("dy", 0), 52
    if sp.get("cd_keep_badge"):  # 2026-12-20 hook 版：学年の札は消さず、タイマーを札のすぐ右に置く
        r = 46
        if "｜" in sp["q_badge"]:
            g, q = sp["q_badge"].split("｜", 1)
            bw = c.text_w(g, font(JP, 50)) + 50 + c.text_w(q, font(JP, 36)) + 44
        else:
            bw = c.text_w(sp["q_badge"], font(JP, 38)) + 60
        cx = 540 + bw / 2 + 20 + r + 9
        if cx + r + 9 > 1020:  # はみ出すときは札ごと左へよせる代わりに、少し小さく
            r = 40; cx = 1020 - r - 9
    c.circle(cx, cy, r + 9, (255, 255, 255, 245))
    c.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], -90, -90 + 360 * (1 - frac), fill=acc, width=11 * S)
    c.text(cx, cy + 3, str(n), font(EN, 70), acc, anchor="mm")


def blank_reveal(sp):
    """穴埋めで見せる文字の場所（2026-12-18 本人「ランダムにできる？」）。
    文字数の3分の1くらいを、ランダムな場所で見せる（最低1文字、最低2文字は空ける）。
    spec の "reveal" があればそれを使う。ないときは単語から決まる乱数なので、作り直しても同じになる"""
    w = (sp.get("blank_word") or sp["answer_big"])  # かんじいは答えのローマ字・英語の意味を穴埋めに（2026-12-20）
    if "reveal" in sp:
        return set(sp["reveal"])
    if " " in w:  # 空白はマスにしない（lucky charm など）。見せる文字は空白以外から選ぶ
        import random, hashlib
        idx = [i for i, ch in enumerate(w) if ch != " "]
        k = max(1, min(round(len(idx) / 3), len(idx) - 2))
        rnd = random.Random(int(hashlib.md5(w.encode()).hexdigest(), 16))
        return set(rnd.sample(idx, k))
    if "reveal" in sp:
        return set(sp["reveal"])
    import random, hashlib
    n = len(w)
    k = max(1, min(round(n / 3), n - 2))
    rnd = random.Random(int(hashlib.md5(w.encode()).hexdigest(), 16))
    return set(rnd.sample(range(n), k))


def draw_blank(c, sp, state):
    """穴埋め（a _ _ _ n）を、文字のマスで横1列に。答えのページで空いていたマスが色つきで埋まる"""
    acc = hexc(sp["accent"])
    w = (sp.get("blank_word") or sp["answer_big"])
    shown = blank_reveal(sp)
    n = len(w)
    gap = 14
    big = sp.get("blank_size", 112)  # 2026-12-20 hook 版は大きく（1秒で穴埋めだと分かるように）
    nsp = w.count(" ")  # 空白はマス半分の幅のすき間
    parts = sp.get("parts")  # 語源回（2026-12-20 試作）：[["tele","遠く"],["scope","見る"]]。パーツごとにすき間をあけ、下に意味を出す
    pgap = sp.get("parts_gap", 34) if parts else 0
    npg = len(parts) - 1 if parts else 0
    tw = min(big, (960 - gap * (n - 1) - pgap * npg) / (n - nsp * 0.5))
    th = tw
    f = font(EN, int(tw * 0.68))
    x = 540 - (tw * (n - nsp * 0.5) + gap * (n - 1) + pgap * npg) / 2
    y0 = sp.get("blank_y", 612)
    if parts:
        bounds, k = [], 0
        for pw_, _ in parts:
            bounds.append((k, k + len(pw_) - 1)); k += len(pw_)
        starts = {b[0] for b in bounds[1:]}
        xs = []
        xx = x
        for i in range(n):
            if i in starts:
                xx += pgap
            xs.append(xx); xx += tw + gap
        fl = font(JP, sp.get("parts_label_size", 50))
        ly = y0 + th + sp.get("parts_label_dy", 46)
        for (a, b), (pw_, mean) in zip(bounds, parts):
            cx = (xs[a] + xs[b] + tw) / 2
            c.rrect(xs[a], y0 + th + 10, xs[b] + tw, y0 + th + 16, 3, acc)  # パーツの下線
            lab = (pw_ + "＝" + mean) if state == "ans" else mean
            c.text(cx, ly, lab, fl, (255, 255, 255, 255), stroke=6, stroke_fill=(30, 25, 40, 255), anchor="mm")
    for i, ch in enumerate(w):
        if parts and i in starts:
            x += pgap
        if ch == " ":
            x += tw * 0.5 + gap
            continue
        if i in shown:
            c.rrect(x, y0, x + tw, y0 + th, 22, (255, 255, 255, 245))
            c.text(x + tw / 2, y0 + th / 2 + 2, ch, f, (35, 30, 45, 255), anchor="mm")
        elif state == "ans":
            c.rrect(x, y0, x + tw, y0 + th, 22, acc)
            c.text(x + tw / 2, y0 + th / 2 + 2, ch, f, (255, 255, 255, 255), anchor="mm")
        else:
            c.rrect(x, y0, x + tw, y0 + th, 22, (255, 255, 255, 150), outline=acc, width=5)
            c.rrect(x + tw * 0.22, y0 + th - 26, x + tw * 0.78, y0 + th - 18, 4, acc)
        x += tw + gap


def draw_choices(c, sp, state):
    """3択を横1列に（上の空いている所）。長いときは文字を小さくする。spec に "blank": true があれば穴埋めにする"""
    if sp.get("blank"):
        return draw_blank(c, sp, state)
    if sp.get("choices_col"):
        return draw_choices_col(c, sp, state)
    acc = hexc(sp["accent"])
    size = 46
    while True:
        f = font(EN if sp["choice_en"] else JP, size)
        ws = [c.text_w(ch, f) + 92 for ch in sp["choices"]]
        if sum(ws) + 28 <= 900 or size <= 30:
            break
        size -= 2
    x = 540 - (sum(ws) + 28) / 2
    y0 = 625
    for i, ch in enumerate(sp["choices"]):
        ok = i == sp["answer"]
        if state == "ans" and ok:
            fill, tc, lc, lt = acc, (255, 255, 255, 255), (255, 255, 255, 255), acc
        elif state == "ans":
            fill, tc, lc, lt = (255, 255, 255, 110), (60, 60, 70, 150), (120, 120, 130, 150), (255, 255, 255, 210)
        else:
            fill, tc, lc, lt = (255, 255, 255, 240), (35, 30, 45, 255), (35, 30, 45, 255), (255, 255, 255, 255)
        c.rrect(x, y0, x + ws[i], y0 + 76, 38, fill)
        c.circle(x + 38, y0 + 38, 24, lc)
        c.text(x + 38, y0 + 40, "ABC"[i], font(EN, 30), lt, anchor="mm")
        c.text(x + 70, y0 + 40, ch, f, tc, anchor="lm")
        x += ws[i] + 14


def draw_choices_col(c, sp, state):
    """3択をたてに大きく並べる（2026-12-20 hook 版。横1列だと文字が小さくてスマホで読めなかったため）"""
    acc = hexc(sp["accent"])
    size = sp.get("choice_size", 54)
    f = font(EN if sp["choice_en"] else JP, size)
    bw = max(c.text_w(ch, f) for ch in sp["choices"]) + 170
    bh, gap = sp.get("choice_h", 88), 16
    x0 = 540 - bw / 2
    y = sp.get("choices_y", 660)
    for i, ch in enumerate(sp["choices"]):
        ok = i == sp["answer"]
        if state == "ans" and ok:
            fill, tc, lc, lt = acc, (255, 255, 255, 255), (255, 255, 255, 255), acc
        elif state == "ans":
            fill, tc, lc, lt = (255, 255, 255, 110), (60, 60, 70, 150), (120, 120, 130, 150), (255, 255, 255, 210)
            if LIGHT: fill = (226, 226, 230, 255)
        else:
            fill, tc, lc, lt = (255, 255, 255, 242), (35, 30, 45, 255), (35, 30, 45, 255), (255, 255, 255, 255)
        c.rrect(x0, y, x0 + bw, y + bh, bh / 2, fill, outline=(30, 25, 40, 255) if state != "ans" else None, width=4 if state != "ans" else 0)
        r = bh * 0.34
        c.circle(x0 + bh / 2, y + bh / 2, r, lc)
        c.text(x0 + bh / 2, y + bh / 2 + 2, "ABC"[i], font(EN, int(r * 1.15)), lt, anchor="mm")
        c.text(x0 + bh + 10, y + bh / 2 + 2, ch, f, tc, anchor="lm")
        y += bh + gap


def shift_down(fr, d):
    """絵を d だけ下へずらす（上のすき間は絵のいちばん上を引きのばしてぼかす）。下の何もない雪の所が切れる"""
    if not d:
        return fr
    top = cv2.GaussianBlur(cv2.resize(fr[:24], (W, d), interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    return np.vstack([top, fr[:H - d]])


def draw_example(c, sp, k):
    """例文カード。k=読み終わった語（英語）の数。かんじいは別の重ね絵を使う"""
    acc = hexc(sp["accent"])
    words = sp["example_en"].split(" ")
    size = 56
    while c.text_w(sp["example_en"], font(EN, size)) > 800 and size > 36:
        size -= 2  # 長い例文はカードに収まるまで小さく
    fen = font(EN, size)
    w = max(c.text_w(sp["example_en"], fen), c.text_w(sp["example_ja"], font(JPB, 38)), c.text_w(sp["ex_head"], font(EN, 52))) + 100
    c.rrect(540 - w / 2, 270, 540 + w / 2, 600, 36, (255, 255, 255, 240))
    c.text(540, 335, sp["ex_head"], font(EN, 52), acc, anchor="mm")
    runs = []
    for i, w in enumerate(words):
        col = acc if i < k else (45, 40, 55, 255)
        runs.append((w + (" " if i < len(words) - 1 else ""), fen, col, 0))
    c.runs(540, 450, runs, anchor_y="mm")
    c.text(540, 535, sp["example_ja"], font(JPB, 38), (90, 85, 100, 255), anchor="mm")


EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def is_emoji(ch):
    return ord(ch) >= 0x1F000 or 0x2600 <= ord(ch) <= 0x27BF


def split_emoji(s):
    parts, cur = [], ""
    for ch in s:
        if is_emoji(ch):
            if cur: parts.append(("t", cur)); cur = ""
            parts.append(("e", ch))
        elif ch == "\ufe0f":
            continue
        else:
            cur += ch
    if cur: parts.append(("t", cur))
    return parts


def line_width(c, s, f, size):
    esz = int(size * 1.15)
    return sum(c.text_w(t, f) if k == "t" else esz + 6 for k, t in split_emoji(s))


def line_with_emoji(c, cx, cy, s, f, fill, size):
    """文字の中の絵文字だけカラー絵文字で描いて、まん中そろえ"""
    parts, cur = [], ""
    for ch in s:
        if is_emoji(ch):
            if cur: parts.append(("t", cur)); cur = ""
            parts.append(("e", ch))
        elif ch == "\ufe0f":
            continue
        else:
            cur += ch
    if cur: parts.append(("t", cur))
    ef = ImageFont.truetype(EMOJI, 109)
    esz = int(size * 1.15)
    widths = [c.text_w(t, f) if k == "t" else esz + 6 for k, t in parts]
    x = cx - sum(widths) / 2
    for (k, t), w in zip(parts, widths):
        if k == "t":
            c.text(x, cy, t, f, fill, anchor="lm")
        else:
            em = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
            ImageDraw.Draw(em).text((0, 0), t, font=ef, embedded_color=True)
            em = em.crop(em.getbbox() or (0, 0, 136, 128)).resize((esz * S, esz * S), Image.LANCZOS)
            c.im.alpha_composite(em, (int((x + 3) * S), int((cy - esz / 2) * S)))
        x += w


def draw_ochi(c, sp):
    """オチのカード。白い枠の幅と高さを文字に合わせる（長い行は文字を小さく）"""
    acc = hexc(sp["accent"])
    fo = EN if sp["ochi_en"] else JP
    fs = EN if sp["ochi_en"] else JPB
    s1, s2 = 54, 38
    # send は1行（文字）でも、複数行（リスト：最後のお願い＋わからなかったら保存）でもよい
    sends = sp["send"] if isinstance(sp["send"], list) else [sp["send"]]
    while True:
        f1, f2 = font(fo, s1), font(fs, s2)
        ws = [line_width(c, ln, f1, s1) for ln in sp["ochi"]] + [line_width(c, ln, f2, s2) for ln in sends]
        if max(ws) <= 800 or s1 <= 40:
            break
        s1 -= 2; s2 = max(30, s2 - 1)
    lh1, lh2 = int(s1 * 1.45), int(s2 * 1.6)
    w = max(ws) + 90
    h = len(sp["ochi"]) * lh1 + lh2 * len(sends) + 56
    top = 280
    c.rrect(540 - w / 2, top, 540 + w / 2, top + h, 36, (255, 255, 255, 240))
    y = top + 28 + lh1 / 2
    for ln in sp["ochi"]:
        line_with_emoji(c, 540, y, ln, f1, (35, 30, 45, 255), s1)
        y += lh1
    y2 = y - lh1 / 2 + lh2 / 2 + 4
    for i, ln in enumerate(sends):
        # 1行目＝わかった子へのお願い（色）、2行目から＝わからなかった子へ（こい灰色）
        line_with_emoji(c, 540, y2, ln, f2, acc if i == 0 else (70, 64, 80, 255), s2)
        y2 += lh2


def load_video(path):
    cap = cv2.VideoCapture(path)
    fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        fr.append(shift_down(cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR), SHIFT))
    vfps = cap.get(cv2.CAP_PROP_FPS) or 24
    return fr, vfps


def load_img(path):
    return shift_down(cv2.resize(cv2.imread(path), (W, H), interpolation=cv2.INTER_AREA), SHIFT)


def over(bg, ov):
    a = ov[:, :, 3:4].astype(np.uint16)
    rgb = ov[:, :, [2, 1, 0]].astype(np.uint16)
    return ((bg.astype(np.uint16) * (255 - a) + rgb * a) // 255).astype(np.uint8)


def main():
    global SHIFT, LIGHT
    sp = json.load(open(sys.argv[1], encoding="utf-8"))
    LIGHT = bool(sp.get("light"))
    SHIFT = int(sp.get("scene_shift", 0))
    out = sys.argv[2]
    use_bgm = "--no-bgm" not in sys.argv
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    P = lambda p: p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))
    T = sp["T"]  # 区切りの秒
    dur = T["end"]

    scene, vfps = load_video(P(sp["scene"]))
    ochi_bg, ochi_v = None, None
    if sp.get("ochi_img", "").endswith(".mp4"):
        ochi_v, ochi_fps = load_video(P(sp["ochi_img"]))
    elif sp.get("ochi_img"):
        ochi_bg = load_img(P(sp["ochi_img"]))
    g = grad()

    # 重ねる絵を先に作る（状態ごとに1枚）
    def mk(fn):
        c = Canvas(); fn(c); return c.out()
    if sp.get("intro_simple"):  # 1秒目は文字を減らす。大きな言葉を少し大きく、少し下に
        si = dict(sp, q_big_size=sp.get("intro_big_size", 215), q_big_y=sp.get("intro_big_y", 520))
        ov_q = mk(lambda c: draw_question(c, si, "q", intro=True))
    else:
        ov_q = mk(lambda c: (draw_question(c, sp, "q"), draw_choices(c, sp, "q")))
    ov_cd = {}
    ov_ans = mk(lambda c: (draw_question(c, sp, "ans"), draw_choices(c, sp, "ans")))
    ov_ans_t = None  # 答えのページの予告（"teaser" があるときだけ。答えの少しあとに印と入れかわる）
    if sp.get("teaser"):
        ov_ans_t = True
        ov_ans_nb = mk(lambda c: (draw_question(c, sp, "ans", show_badge=False), draw_choices(c, sp, "ans")))
        tz = {}  # ▶ のずれごとの札だけの絵（帯 y=260〜390 だけ使う。dy で札を下げたときは帯も同じだけ下げる 2026-12-20）
        BY0 = 260 + int(sp.get("dy", 0)); BY1 = BY0 + 130

        def teaser_patch(dx):
            if dx not in tz:
                tz[dx] = mk(lambda c: draw_teaser(c, sp, dx))[BY0:BY1].copy()
            return tz[dx]
    t_in = T["ans"] + sp.get("teaser_delay", 0.5)
    # 例文のページの予告（"ex_teaser" があるときだけ。例文を読み終わるころにポンと出して ▶ を動かす 2026-12-20）
    ex_tz, EY0 = {}, 0
    if sp.get("ex_teaser"):
        ecy = int(sp.get("ex_teaser_y", 660)); EY0 = ecy - 64

        def ex_patch(dx):
            if dx not in ex_tz:
                ex_tz[dx] = mk(lambda c: draw_teaser(c, sp, dx, text=sp["ex_teaser"], cy=ecy, size=sp.get("ex_teaser_size", 40)))[EY0:EY0 + 130].copy()
            return ex_tz[dx]
    ex_in = sp.get("ex_teaser_at", sp["karaoke_at"] + sp["karaoke_len"] - 0.1)

    def pop(f, u, patch_fn, y0, loop=False):
        """札をポンと出し（小→少し大→元）、▶ を右へ小さく3回動かす。u は出してからの秒"""
        if u < 0.18:
            sc = 0.55 + (1.1 - 0.55) * (u / 0.18) ** 0.7; al = min(1, u / 0.1)
        elif u < 0.32:
            sc = 1.1 - 0.1 * (u - 0.18) / 0.14; al = 1
        else:
            sc, al = 1.0, 1
        w_ = u - 0.4
        dx = int(round(12 * max(0, math.sin(2 * math.pi * 2.4 * w_)))) if 0 <= w_ and (loop or w_ < 1.25) else 0  # loop：止めずに動かし続ける（画面が止まって見えないように 2026-12-20）
        pt = patch_fn(dx)
        if sc != 1.0:
            ph, pw = pt.shape[:2]
            sz = cv2.resize(pt, (max(1, int(pw * sc)), max(1, int(ph * sc))), interpolation=cv2.INTER_LINEAR)
            canvas = np.zeros_like(pt)
            sh, sw = sz.shape[:2]
            yy0, xx0 = 64 - sh // 2, 540 - sw // 2
            ys, xs = max(0, -yy0), max(0, -xx0)
            yy1, xx1 = min(ph, yy0 + sh), min(pw, xx0 + sw)
            canvas[max(0, yy0):yy1, max(0, xx0):xx1] = sz[ys:ys + yy1 - max(0, yy0), xs:xs + xx1 - max(0, xx0)]
            pt = canvas
        if al < 1:
            pt = pt.copy(); pt[:, :, 3] = (pt[:, :, 3].astype(np.uint16) * int(al * 255) // 255).astype(np.uint8)
        f[y0:y0 + pt.shape[0]] = over(f[y0:y0 + pt.shape[0]], pt)
        return f
    ov_ochi = mk(lambda c: draw_ochi(c, sp))
    kara = []
    if sp.get("ex_overlay_dir"):  # かんじい：既存のカラオケ重ね絵
        d = P(sp["ex_overlay_dir"])
        n = len([f for f in os.listdir(d) if f.startswith("ex_k")])
        kara = [np.array(Image.open(os.path.join(d, "ex.png")).convert("RGBA"))] + \
               [np.array(Image.open(os.path.join(d, f"ex_k{i:02d}.png")).convert("RGBA")) for i in range(1, n + 1)]
        units = json.load(open(os.path.join(d, "karaoke.json"), encoding="utf-8"))
        weights = [len(u.get("rt", u["t"])) if u["t"] not in "。、" else 0 for u in units]
    else:  # たんごろう：英語の語ごと
        words = sp["example_en"].split(" ")
        kara = [mk(lambda c, k=k: draw_example(c, sp, k)) for k in range(len(words) + 1)]
        weights = [len(w.strip(".,!?")) + 1 for w in words]
    cum = np.cumsum(weights) / max(1, sum(weights))
    kv0, kv1 = sp["karaoke_at"], sp["karaoke_at"] + sp["karaoke_len"]

    first = None
    tmp = out + ".v.mp4"
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    N = int(round(dur * FPS))
    for i in range(N):
        t = i / FPS
        # 背景：動く絵（終わったら最後のコマで止める）→ オチは別の絵（あれば）
        bg = scene[min(len(scene) - 1, int(t * vfps))]
        ob = ochi_bg
        if ochi_v is not None and t >= T["ochi"]:
            ob = ochi_v[min(len(ochi_v) - 1, int((t - T["ochi"]) * ochi_fps))]
        if ob is not None and t >= T["ochi"]:
            a = min(1, (t - T["ochi"]) / 0.3)
            bg = cv2.addWeighted(bg, 1 - a, ob, a, 0) if a < 1 else ob
        f = over(bg, g)
        if t < T["cd"]:
            f = over(f, ov_q)
        elif t < T["ans"]:
            n = 3 - int(t - T["cd"])
            frac = (t - T["cd"]) % 1.0
            key = (n, int(frac * 30))
            if key not in ov_cd:
                ov_cd[key] = mk(lambda c: (draw_question(c, sp, "q", show_badge=bool(sp.get("cd_keep_badge"))), draw_choices(c, sp, "q"), draw_timer(c, sp, n, frac)))
            if sp.get("intro_simple") and t - T["cd"] < 0.2:  # 3択がふわっと出る
                f = cv2.addWeighted(over(f, ov_q), 1 - (t - T["cd"]) / 0.2, over(f, ov_cd[key]), (t - T["cd"]) / 0.2, 0)
            else:
                f = over(f, ov_cd[key])
        elif t < T["ex"]:
            if ov_ans_t is not None and t >= t_in:
                dt = t - t_in  # 「3秒クイズ」を消してから、予告の札をポンと出し、▶ をピョコピョコ動かす
                if dt < 0.1:
                    f = cv2.addWeighted(over(f, ov_ans), 1 - dt / 0.1, over(f, ov_ans_nb), dt / 0.1, 0)
                else:
                    f = over(f, ov_ans_nb)
                    u = dt - 0.1
                    if u < 0.18:   # 小さい所から少し大きめまで
                        sc = 0.55 + (1.1 - 0.55) * (u / 0.18) ** 0.7; al = min(1, u / 0.1)
                    elif u < 0.32:  # 弾んで元の大きさへ
                        sc = 1.1 - 0.1 * (u - 0.18) / 0.14; al = 1
                    else:
                        sc, al = 1.0, 1
                    w_ = u - 0.4  # ポンのあと、▶ を右へ小さく3回
                    dx = int(round(12 * max(0, math.sin(2 * math.pi * 2.4 * w_)))) if 0 <= w_ < 1.25 else 0
                    pt = teaser_patch(dx)
                    if sc != 1.0:
                        ph, pw = pt.shape[:2]
                        sz = cv2.resize(pt, (max(1, int(pw * sc)), max(1, int(ph * sc))), interpolation=cv2.INTER_LINEAR)
                        canvas = np.zeros_like(pt)
                        sh, sw = sz.shape[:2]
                        cy, cx = 64, 540  # 札のまん中（帯の中で）
                        y0, x0 = cy - sh // 2, cx - sw // 2
                        ys, xs = max(0, -y0), max(0, -x0)
                        y1, x1 = min(ph, y0 + sh), min(pw, x0 + sw)
                        canvas[max(0, y0):y1, max(0, x0):x1] = sz[ys:ys + y1 - max(0, y0), xs:xs + x1 - max(0, x0)]
                        pt = canvas
                    if al < 1:
                        pt = pt.copy(); pt[:, :, 3] = (pt[:, :, 3].astype(np.uint16) * int(al * 255) // 255).astype(np.uint8)
                    f[BY0:BY1] = over(f[BY0:BY1], pt)
            else:
                f = over(f, ov_ans)
        elif t < T["ochi"]:
            if t < kv0:
                k = 0
            else:
                p = (t - kv0) / (kv1 - kv0)
                k = int(np.searchsorted(cum, p, side="right")) if p < 1 else len(kara) - 1
            f = over(f, kara[min(k, len(kara) - 1)])
            if ex_tz is not None and sp.get("ex_teaser") and t >= ex_in:
                f = pop(f, t - ex_in, ex_patch, EY0, loop=bool(sp.get("ex_teaser_loop")))
        else:
            f = over(f, ov_ochi)
        if i == 0:
            first = f.copy()
        if t >= dur - 0.4:  # 最後は最初の画面へ溶けて戻る（くり返し再生でつながる）
            a = (t - (dur - 0.4)) / 0.4
            f = cv2.addWeighted(f, 1 - a, first, a, 0)
        proc.stdin.write(f.tobytes())
    proc.stdin.close(); proc.wait()

    # 音：声＋カウントダウンの音＋正解の音＋BGM
    inputs, filt, labels = [], [], []
    for j, (fn, at, *opt) in enumerate(sp["voices"]):
        inputs += ["-i", P(fn)]
        trim = opt[0] if opt else None
        chain = f"[{j + 1}:a]aresample=44100,aformat=channel_layouts=stereo"
        if trim:
            chain += f",{trim}"
        chain += f",adelay={int(at * 1000)}|{int(at * 1000)}[v{j}]"
        filt.append(chain); labels.append(f"[v{j}]")
    k = len(sp["voices"])
    filt.append(f"sine=f=1050:d=0.07,volume=0.35,aformat=channel_layouts=stereo,asplit=3[t1][t2][t3]")
    for n_, lab in enumerate(["t1", "t2", "t3"]):
        ms = int((T["cd"] + n_) * 1000)
        filt.append(f"[{lab}]adelay={ms}|{ms}[d{lab}]"); labels.append(f"[d{lab}]")
    ms = int(T["ans"] * 1000)
    filt.append(f"sine=f=1568:d=0.35,afade=t=out:st=0.05:d=0.3,volume=0.4,aformat=channel_layouts=stereo,adelay={ms}|{ms}[ding]"); labels.append("[ding]")
    if use_bgm:
        inputs += ["-i", P(sp["bgm"])]
        filt.append(f"[{k + 1}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{dur},volume={sp.get('bgm_vol', 0.16)}[bgm]"); labels.append("[bgm]")
    filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,apad,atrim=0:{dur},loudnorm=I=-16:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + inputs + ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out], check=True)
    os.remove(tmp)
    print("ok", out, dur)


if __name__ == "__main__":
    main()
