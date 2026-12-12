# かんじい ショート v7（隠れない配置）の作り方

2026-12-12 から使う版。手順の全体は `nattan-works/kanjii-ramen` の `docs/sns-weekly.md`。
Higgsfield の作業サーバー（ffmpeg・Playwright がある）で動かす。作業サーバーのファイルは使わないと消えることがあるので、作り方はここに残す。

- `quiz_safe.js`：画面7枚（q・q3・q2・q1・ans・example・end）を作る
- `build_safe.py`：画面＋絵（動く／止め絵）＋声で mp4 にする
- `zones.py`：隠れる範囲を赤で重ねて確認する
- カルーセル（1080x1350）は 12/18 分を`carousel.js` で作った（pick と絵を週ごとに合わせる）（表紙→1語ずつ→最後に保存とアプリの呼びかけ）

## 材料
- `quiz.json`：その週の語（形は `quiz_safe.js` の先頭）。意味・例文・文化メモは kanjii-ramen の単語データから
- 単語と例文の声：kanjii-ramen の `data/audio-src`（いちばん大きいところを -1.5dB にそろえる）
- 太郎「せいかいは、A／B／C！」：Higgsfield の日本語の声（太郎）で作った `taro_A|B|C.wav`。作業サーバーの `~/kj/q/aud/` にある。消えていたら Higgsfield で同じ声・同じ言葉で作り直す
- 場面の絵：gpt_image_2_6 で、かんじい・ぐるちゃん・れんげちゃんがその言葉の場面にいる絵（前の週と同じタッチ）。720x1280 にして y=410 から 720x588 を使う
- 動き（週3本）：seedance_2_5 の5秒 → 前→逆でつないで `tmp/boom_<file>.mp4`。止め絵の日は同じ大きさで10秒の止め絵の動画を作る
