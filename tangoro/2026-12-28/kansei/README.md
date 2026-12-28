# 12/31 midnight・1/3 promise の完成版（2026-12-28。**本人の返事待ち**。予約はOKのあと）
- **短い版に作り直した**（12/28 本人「短くないと飛ばされるよね」「例文のカラオケはよい、もっと短く」。前は約20秒）。`_a`＝例文のカラオケあり・約11秒（おすすめ）、`_b`＝例文なし・約9秒。どちらにするか本人の返事待ち
- 削ったもの：「覚えられた」の画面と声、ほーちゃんの保存の声、同じ単語の2回目、カウントの間（1つ0.75秒）。最後の画面＝例文のカラオケ＋小さく「わからなかったら保存」（YouTube は「もう1回見てね」）
- 決まったら `python3 make/mv11.py` で `_ig`（曲なし）・`_bgm`・`_yt` を書き出す（見くらべ用の a・b は `MIHON=1`）
- 投稿文：`../1231_posts.json`・`../0103_posts.json`

## 1つのチャットの中で、声とゲームまで作る方法（ほかのチャットに渡さない）
クラウドのチャットからは tangorou-web と VOICEVOX に直接とどかない。Higgsfield の `sandbox_exec`（無料）を使う。24時間で消えるので、毎回入れなおす（2分ほど）
1. 声：`~/vv` に、github.com/VOICEVOX の voicevox_core 0.16.3 の whl（pip が失敗したら unzip して PYTHONPATH に置く）、voicevox_vvm **タグ 0.16.3** の `vvms/9.vvm`、onnxruntime-builder の voicevox_onnxruntime 1.17.3、r9y9/open_jtalk v1.11.1 の辞書を置く → `make/koe.py`
2. 例文の声：アプリの声 `/audio/en/単語_e1.mp3` を文字起こしして、画面の文と同じか確かめる。ちがえば kokoro-onnx の af_bella（0.95）で画面の文を読ませる（12/31 はアプリの声が「The last train leaves at midnight.」だったので、こちら）
3. ゲーム：公開中の https://tangoro-eitango.com の `/game/`・`/ikidomari/` の index.html と、`/game/` の nokori・yamamichi・yoruichi.js、`/oheya/mini.js`、単語の mp3 だけで動く。`make/rec.py` で1コマずつ録る
4. こちらへ運ぶ：tar.xz を base64 にして 19000字ずつ読む
5. 組み立て：`make/mv11.py`（冒頭は `../mihon/kaku.py`）。声が重なると止まる
