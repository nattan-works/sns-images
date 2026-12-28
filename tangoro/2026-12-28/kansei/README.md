# 12/31 midnight・1/3 promise の完成版（2026-12-28 本人OK）
- **短い版**（12/28 本人「短くないと飛ばされるよね」。約20秒 → 約12秒）：書く冒頭 → ゲーム → 変な読み方 → 例文のカラオケ → ほーちゃんの一言（本人の案。「保存して、見返すホー！」1.7秒、YouTube は「もう1回見てね！」1.1秒。前の声を切って使用、0クレジット）
- 書き出し：`python3 make/mv11.py` → `_ig`（曲なし、インスタ）・`_bgm`（X・Threads）・`_yt`

## 予約（2026-12-28）
| 日 | インスタ 19:00（曲 honobono 25、表紙2.0秒） | Threads 19:30（トピック 英単語） | X 20:00 | YouTube 20:00 |
|---|---|---|---|---|
| 12/31 midnight | Buffer 6b31f1a77b4f623d92c67a10 | 6b31f1a8da623337d2764100 | 6b31f1a8cd21efd262e7f8c6 | **予約ずみ** IWpfzQ68F5A（`1231_yt.mp4`・`../yt_thumb/1231_thumb.jpg`・題と説明は `../1231_posts.json`） |
| 1/3 promise | Buffer 6b31f1a97b4f623d92c67a5a | 6b31f1a931208f43e1dbeca6 | 6b31f1aa463a1e3678b99a12 | **予約ずみ** F5BCiwDjZyw（`0103_yt.mp4`・`../yt_thumb/0103_thumb.jpg`・`../0103_posts.json`） |
- 声は聞き取りで確認。意味と言い方は辞書で2回確認。学年（中3・中2）はアプリのデータと照らせていない（未確認）

## 1つのチャットの中で、声とゲームまで作る方法（ほかのチャットに渡さない）
クラウドのチャットからは tangorou-web と VOICEVOX に直接とどかない。Higgsfield の `sandbox_exec`（無料）を使う。24時間で消えるので、毎回入れなおす（2分ほど）
1. 声：`~/vv` に、github.com/VOICEVOX の voicevox_core 0.16.3 の whl（pip が失敗したら unzip して PYTHONPATH に置く）、voicevox_vvm **タグ 0.16.3** の `vvms/9.vvm`、onnxruntime-builder の voicevox_onnxruntime 1.17.3、r9y9/open_jtalk v1.11.1 の辞書を置く → `make/koe.py`
2. 例文の声：アプリの声 `/audio/en/単語_e1.mp3` を文字起こしして、画面の文と同じか確かめる。ちがえば kokoro-onnx の af_bella（0.95）で画面の文を読ませる（12/31 はアプリの声が「The last train leaves at midnight.」だったので、こちら）
3. ゲーム：公開中の https://tangoro-eitango.com の `/game/`・`/ikidomari/` の index.html と、`/game/` の nokori・yamamichi・yoruichi.js、`/oheya/mini.js`、単語の mp3 だけで動く。`make/rec.py` で1コマずつ録る
4. こちらへ運ぶ：tar.xz を base64 にして 19000字ずつ読む
5. 組み立て：`make/mv11.py`（冒頭は `../mihon/kaku.py`）。声が重なると止まる
