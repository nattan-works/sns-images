#!/usr/bin/env python3
"""かんじい 12/20〜12/23 を「言葉を少なくしたクイズ」（v7pop と同じ効果）で作り直すための spec を書く（2026-12-18）。
声：ぐるちゃん（問い）・れんげちゃん（答え）は VOICEVOX 春日部つむぎ、例文はアプリの音声、オチはかんじい（太郎）。
絵はクレジットを使わず、12/13 に作った anim2 の動く絵を使う。
使い方：python3 make_specs.py → python3 ../../../scripts/quiz-min/build_min.py <spec> <出力> [--no-bgm]
"""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


ITEMS = [
    dict(id="1220_nakama", key="nakama", anim="nakama", q_big="仲間", q_big_size=150, q_small="nakama means...?",
         answer_sub="= teammates", choices=["Rivals", "Teachers", "Teammates"], answer=2,
         ochi=["…but someone has to", "carry Kanjii. 😅"], request="send"),
    dict(id="1221_gochisosama", key="gochi", anim="gochisosama", q_big="After a meal…", q_big_size=104,
         q_small="Japanese people say...?", answer_sub="= Gochisosama!", choices=["Itadakimasu", "Gochisosama", "Oyasumi"], answer=1,
         ochi=["Kanjii said it…", "then asked for seconds. 🍜"], request="comment", comment="Got it right? Drop a 🍜!"),
    dict(id="1222_omamori", key="omamori", anim="omamori", q_big="お守り", q_big_size=140, q_small="omamori means...?",
         answer_sub="= lucky charm", choices=["Paper fortune", "Prayer bell", "Lucky charm"], answer=2,
         ochi=["Kanjii got 12 charms.", "For one exam. 😅"], request="comment", comment="Got it right? Drop a ⛩️!"),
    dict(id="1223_kohai", key="kohai", anim="kohai", q_big="Senpai ↔ ?", q_big_size=120, q_small="the younger one is...?",
         answer_sub="= Kohai!", choices=["Kohai", "Sensei", "Nakama"], answer=0,
         ochi=["Kanjii says he's everyone's senpai.", "Even the noodles. 🍜"], request="send"),
]

for it in ITEMS:
    if not os.path.exists(os.path.join(HERE, f"voice/{it['key']}_ochi.wav")):
        print("skip", it["id"]); continue
    k = it["key"]
    v = lambda n: f"voice/{k}_{n}.wav"
    dq, da, de, do = (dur(os.path.join(HERE, v(n))) for n in ("q", "a", "e", "ochi"))
    cd = max(2.5, round(0.05 + dq + 0.25, 2))
    ans = cd + 3.0
    ex = max(ans + 3.0, round(ans + 0.05 + da + 0.3, 2))
    ochi = round(ex + 0.05 + de + 0.35, 2)
    end = round(ochi + 0.1 + do + 0.7, 2)
    sp = {
        "accent": "#E53935", "q_badge": "3-sec quiz", "badge_en": True,
        "q_big": it["q_big"], "q_big_size": it["q_big_size"], "q_small": it["q_small"], "q_small_size": 74, "sub_en": True,
        "answer_sub": it["answer_sub"], "choices": it["choices"], "answer": it["answer"], "choice_en": True,
        "ex_overlay_dir": f"frames/{it['id']}",
        "ochi": it["ochi"], "ochi_en": True,
        "send": it.get("comment") or "Send this to a friend learning Japanese 👀",
        "scene": f"scene/{it['anim']}.mp4", "ochi_img": f"scene/{it['anim']}_ochi.mp4",
        "bgm": "../../../scripts/bgm/bgm_kanjii.wav", "bgm_vol": 0.14,
        "T": {"cd": cd, "ans": ans, "ex": ex, "ochi": ochi, "end": end},
        "voices": [[v("q"), 0.05], [v("a"), ans + 0.05], [v("e"), ex + 0.05], [v("ochi"), ochi + 0.1]],
        "karaoke_at": ex + 0.1, "karaoke_len": round(de - 0.1, 2),
        "request": it["request"], "teaser": "Next: How do you use it? ▶", "teaser_delay": 0.5,
    }
    json.dump(sp, open(os.path.join(HERE, it["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(it["id"], sp["T"])
