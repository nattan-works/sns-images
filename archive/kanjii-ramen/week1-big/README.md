# 餅（12/15）・神社（12/16）大きな絵の版（2026-12-14）

12/17〜23 と同じ形（大きな絵・全身・動く場面とオチ・ふりがなつきカラオケ例文・3,2,1の音）に作り直したもの。
本人「そして動画は大きくするはずだった気がする」→「大きな絵で作り直す」を選択。

- 絵：Higgsfield gpt_image_2_6（`ill2/`）、動き：seedance_2_0_mini 5秒（`anim2/`）
- 声：単語＝`audio-voice/mochi_heiban.wav`（もちのアクセント直し、本人OK）、神社と例文＝`kanjii-ramen/data/audio-src` c-0001 / c-0016
- 組み立て：`scripts/kanjii-v8/quiz_v8.js`（SQ=1 BIG=1 FULL=1 CTA=bio|desc）→ `karaoke.py` → `build_v8.py`
  - 餅：`--plain --big 130 --endsrc anim2/mochi_ochi.mp4 --endbig 130`
  - 神社：`--plain --big 90 --endsrc anim2/jinja_ochi.mp4 --endbig 60`
- `_ig`＝インスタ（声だけ）、`_bgm`＝X・Threads（BGMつき）、`_yt_loop`＝YouTube（説明欄リンク・BGM・ループ）
- 注意：build_v8.py は同じ語を同時に2本作ると一時ファイル（tmp/bigboom_<語>_pl.mp4）がぶつかって壊れる。同じ語は1本ずつ作る
