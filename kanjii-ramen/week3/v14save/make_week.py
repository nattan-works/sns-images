# かんじい week3 を v14save の形にする（予告＋最後の2行目＋声）。1224 の見本と同じ作り
import json,subprocess,os
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
V="../../week2/v13en/voice/"
SAVE={"renge":"Didn't get it? Save 📌 & try again!","guru":"Didn't get it? Save 📌 for later!","kanjii":"Didn't get it? Save 📌 & review!"}
WHO={"1224_arigato":"guru","1225_ramen":"renge","1226_sumimasen":"kanjii","1227_sushi":"guru","1228_konbini":"renge","1229_yabai":"kanjii","1230_oshogatsu":"guru"}
def fix(p): return p if p.startswith(("../","/","http")) else "../"+p
for d,who in WHO.items():
    base=json.load(open(f"../{d}.json"))
    for k in ("scene","ochi_img","ex_overlay_dir"): base[k]=fix(base[k])
    base["bgm"]="../../../scripts/bgm/bgm_kanjii.wav"
    base["voices"]=[[fix(v),t] for v,t in base["voices"]]
    lv,lt=base["voices"][-1]; oe=lt+dur(lv)
    base.update(ex_teaser="Next: Got it? Or not? ▶",ex_teaser_at=round(base["karaoke_at"]+0.2,2),ex_teaser_loop=True,ex_teaser_size=34,ex_teaser_y=775)
    if d=="1225_ramen": base["ex_teaser_y"]=812  # 例文カードが高いので下げる
    if d=="1228_konbini": base["ex_overlay_dir"]="../frames/1228_konbini_v14"  # 題字が左右で切れていたので0.86倍
    first=base["send"] if isinstance(base["send"],str) else base["send"][0]
    for kind,vf,line in (("ig",f"{V}save_{who}.wav",SAVE[who]),("yt",f"{V}again_{who}.wav","Didn't get it? Watch it again! 🔁")):
        sp=json.loads(json.dumps(base)); at=round(oe+0.15,2)
        if d=="1224_arigato": print("1224 計算",at,"見本 12.45")
        sp["send"]=[first,line]; sp["voices"].append([vf,at]); sp["T"]["end"]=round(at+dur(vf)+0.6,2)
        if d!="1224_arigato": json.dump(sp,open(f"{d}_{kind}.json","w"),ensure_ascii=False,indent=1)
        print(d,kind,who,sp["send"],at,sp["T"]["end"])
