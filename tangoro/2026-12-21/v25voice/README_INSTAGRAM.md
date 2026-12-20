# 【インスタ】たんごろう 12/21 lazy：最後のお願いを「声＋文字」で（v25voice、見本）
指示メモ：`tangoro/memo/2026-12-20_reel-end-voice_INSTAGRAM.md`

- 元：`../v25ask/1221_lazy.json`（文字のお願い「わかったら ❤️ で教えてホー！」「わからなかったら保存 📌 見返すホー」はそのまま）
- 足したもの：ほーちゃんの声「わからなかったら、保存してね！」を 8.6秒から（約2.2秒、11.3秒の終わりより前に言い切る）
- 声：Higgsfield seed_audio Luna、無音を切って atempo 1.1。faster-whisper で「分からなかったら保存してね」と確認
- インスタ用なので曲なし（効果音と声だけ）。`python3 scripts/quiz-min/build_min.py 1221_lazy_ig.json 1221_tangoro_ig_v25voice.mp4 --no-bgm`
- 確認用：`check_ig.jpg`（1秒・答え・例文・最後）
- 本人OK後：12/22〜12/27にも入れ、Buffer のインスタ予約（19:00）の動画を差し替える
- ショート用（同じフォルダの 1221_lazy.json・README.md）は別セッションの作業。インスタ用はファイル名に _ig / _INSTAGRAM を付けて分けた

## 例文のページに予告を足した（2026-12-20 本人「それ作ってみて」）
- 例文のページの 7.0秒に「次：わからない子へ ▶」の札をポンと出し、▶ を右へ小さく3回動かす（答えのページの予告と同じ形）。札は例文カードのすぐ下（y=680）
- `build_min.py` に `ex_teaser`（文言）・`ex_teaser_at`（出す秒）・`ex_teaser_y`（高さ）を足した。書かなければ今までどおり
- 確認用：`check_ig_teaser.jpg`（6.5・7.15・7.8・8.2秒）
