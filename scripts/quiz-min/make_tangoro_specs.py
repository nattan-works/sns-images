"""たんごろうの週の data.json から、言葉を少なくしたクイズの spec を作る"""
import json, random, re, subprocess, sys, os
src, outdir = sys.argv[1], sys.argv[2]
choices = json.loads(sys.argv[3])  # {"1218": [["goal","again","slowly"],1], ...}
reqs = json.loads(sys.argv[4])     # {"1218": "send" or "emoji"}
d = json.load(open(src, encoding="utf-8"))
base = os.path.dirname(src)
rel = os.path.relpath(base, outdir)
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
SEND = {"send": "友だちにも出してみて 👀", "emoji": "今日もがんばる人は 💪 をコメントしてね"}
def grade_badge(lv):
    """1枚目の札に学年を入れる（2026-12-17 本人「中2とか高1とかを1枚目に」）。小学校の単語は中学生に飛ばされないよう「中1までに」"""
    lv = lv or ""
    m = re.search(r"(中[123]|高[123])", lv)
    if m: return m.group(1) + "英単語｜3秒クイズ"
    if "小" in lv: return "中1までに覚えたい｜3秒クイズ"
    return "3秒クイズ"
for x in d:
    if x["id"] not in choices: continue
    v = x["voice"]
    qd, ed = dur(os.path.join(base, v["q"])), dur(os.path.join(base, v["ex"]))
    cd = round(max(2.3, qd + 0.25), 2); ans = cd + 3; ex = ans + 1.9
    ochi = round(max(ex + 2.2, ex + 0.3 + ed + 0.9), 2); end = round(ochi + 2.2, 2)
    ochi_lines = [re.sub(r"<[^>]+>", "", l).strip() for l in x["ochi"].split("<br>")]
    ch, a = choices[x["id"]]
    sp = {"accent": "#F2547D", "q_badge": grade_badge(x.get("lv")), "badge_en": False,
          "q_big": "「" + x["meaning"] + "」", "q_big_size": 130 if len(x["meaning"]) <= 4 else 110, "q_small": "は英語で？", "sub_en": False,
          "ans_replaces_big": True, "answer_big": x["word"], "answer_sub": "＝ " + x["meaning"],
          "choices": ch, "answer": a, "choice_en": True,
          "teaser": "次：この単語、どう使う？ ▶", "teaser_delay": 0.5,
          "ex_head": x["word"], "example_en": x["example"], "example_ja": x["example_ja"],
          "ochi": ochi_lines, "ochi_en": False, "send": SEND[reqs[x["id"]]], "request": reqs[x["id"]],
          "scene": f"{rel}/{x['scene']}", "ochi_img": f"{rel}/{x.get('ochi_anim') or x.get('ochi_img')}",
          "bgm": os.path.relpath(os.path.join(os.path.dirname(__file__), "../bgm/bgm_tangoro.wav"), outdir), "bgm_vol": 0.14,
          "T": {"cd": cd, "ans": ans, "ex": ex, "ochi": ochi, "end": end},
          "voices": [[f"{rel}/{v['q']}", 0.1], [f"{rel}/{v['word']}", ans + 0.1], [f"{rel}/{v['word']}", ans + 1.0], [f"{rel}/{v['ex']}", ex + 0.3]],
          "karaoke_at": ex + 0.3, "karaoke_len": round(ed, 2)}
    json.dump(sp, open(os.path.join(outdir, f"{x['id']}_{x['word']}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(x["id"], x["word"], sp["T"], sp["request"])
