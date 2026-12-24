# 12/28（月）からの週

## 2026-12-24 新しい出だしに差しかえ（下の表より、ここが新しい）
本人「もし今入ってるもので今の方針と合ってなかったら差し替える」。12/28・29・30・1/1・1/2 の5本とも、出だしだけ新しい書き方と色（`../../VIDEO-RULES.md`）に作り直した。言葉・ゲーム・声・長さ・曲・投稿文は同じ。Buffer は同じIDのまま動画だけ入れかえ
| 日 | 動画（`power/`） | YouTube（新しい版） | 前の版（非公開） |
|---|---|---|---|
| 12/28 | 1228_telescope | k26Xfg3SeAo | k9plXDSVVHM |
| 12/29 | 1229_finish_v2（出だし「冬休みの宿題、見てません。」。12/24 本人「パワーワードにしていいよ」） | ipqLruJ9eDI | CcmJuqLSk0I・Tj3ZdKXq4xA |
| 12/30 | 1230_transport | WBF-PmyCAXk | rQv8s_Fnk_c |
| 1/1 | 0101_incredible | WPEqLjimulg | 2BpP9i46GsM（その前の Yo3BDuVLH3Y は消した） |
| 1/2 | 0102_remember | K9AmhTk95WU | QGJ2RmGJPVM |

- `_ig`＝インスタ（BGMなし）、`_bgm`＝ほか。サムネ `power/MMDD_thumb.jpg`、画面 `power/check.jpg`。YouTube の題と説明は `yt_upload.json`（1/1・1/2 の説明は「中学生・高校生へ。」から）
- 作り方：かるたは `gogen-trial/karuta/make/`、文字さがしは `shippai/make/` がはじめから新しい形で作る（`hook` の言葉を `*` ではさむと黄色）。雪合戦は `2026-12-21/v30game4/power1227/`。画面だけ作り直して前の音を付けるときは `scripts/yt-loop/loop_video_keep_audio.sh`
- YouTube Studio で非公開にするときは「変更を保存しました」が出るまで離れない（すぐ離れると予約のまま残る）

2026-12-23 本人「これでいこう」→ **月・水・金（語源の日）＝合体かるた、火・木・土・日＝雪合戦**。土曜12時の「今週の7問」は今までどおり

## 12/28（月）telescope（合体かるた）予約ずみ
動画は `../gogen-trial/karuta/telescope_karuta_ig.mp4`（インスタ）・`telescope_karuta_bgm.mp4`（ほか）。VOICEVOX の声は使っていないので、声のクレジットはなし

| SNS | 時間 | ID |
|---|---|---|
| インスタ | 19:00 | Buffer 6b2b7d41b381c8984ad40408（曲 honobono 25、表紙1.2秒） |
| Threads | 19:30 | Buffer 6b2b7d420b13a9773e2702c1（トピック 英語学習） |
| X | 20:00 | Buffer 6b2b7d43b381c8984ad4050e |
| YouTube | 20:00 | k9plXDSVVHM（サムネ・関連動画 vWo0mZDoGbc ずみ） |

- 題と説明：`yt_upload.json`。語源の根拠：tangorou-web の `game/karuta/evidence.csv`
- YouTube の固定コメント（公開のあとに付ける）：air＋port＝airport みたいに合体する英単語、ほかにも知ってる？ コメントで教えてね💬
- 投稿文と文字数：`1228_posts.json`（`python3 scripts/moji.py` で全部 OK）。インスタは、最初の約125字に大事なことが入るように並べかえた

## 12/30（水）transport・1/1（金）incredible（合体かるた）予約ずみ（2026-12-23 本人「よい。」）
| 日 | 単語 | 冒頭 | 動画 | 投稿文 |
|---|---|---|---|---|
| 12/30 | transport（輸送） | 「運ぶ」が、かくれてます。（export が割れる） | `1230_transport_karuta_ig.mp4`・`_bgm.mp4`（11.9秒） | `1230_posts.json` |
| 1/1 | incredible（信じられない） | 信じられない、英単語です。（unusual が割れる） | `0101_incredible_karuta_ig.mp4`・`_bgm.mp4`（11.4秒） | `0101_posts.json` |
- 1/1 は revive から変更（2026-12-23 本人OK）。revive は例文が夏祭りで、冬の決まりに合わないため
- 絵：`ill/`（Nano Banana 3、1枚0.75クレジット）。声：`voice/`（ほーちゃん Luna・例文 Zoe、5本で約0.9クレジット。文字起こしで確認ずみ）。VOICEVOX は使っていない
- 作り方：`../gogen-trial/karuta/make/` で `DAY=days/transport.json bash all.sh 試作版フォルダ node_modules`。`shift`＝絵を下げる、`css`＝その日だけの字の大きさ、`note`・`kin`＝一言と仲間の単語
- 最後の札に、ほーちゃんが出て話す形（2026-12-23 本人OK。`../gogen-trial/karuta/README.md` のいちばん下）

| SNS | 時間 | 12/30 transport | 1/1 incredible |
|---|---|---|---|
| インスタ | 19:00 | Buffer 6b2b822c0b13a9773e294963 | Buffer 6b2b822e0b13a9773e294a1c |
| Threads | 19:30 | Buffer 6b2b822db381c8984ad629aa | Buffer 6b2b822e0b13a9773e294a1d |
| X | 20:00 | Buffer 6b2b822df7116d976073f23c | Buffer 6b2b822f7be6ccc734a4e682 |
| YouTube | 20:00 | rQv8s_Fnk_c | 2BpP9i46GsM（前の版 Yo3BDuVLH3Y は非公開にした） |

- YouTube は2本とも「公開予約」、サムネ・関連動画（vWo0mZDoGbc）ずみ。固定コメントは公開のあとに付ける

- ほかの日（12/29・12/31・1/3）は 12/27（日）の週づくりで作る（単語とパワーワードの案を先に本人に見せる）。かるたの2本（12/30・1/1）は上のとおり

## 1/2（土）は雪合戦ではなく remember（文字さがし）
2026-12-23 本人「これでいこう」。「失敗の場面」から始める回の1本目で、動画はできている（`../shippai/README.md`、`remember_shippai_ig.mp4`・`remember_shippai_bgm.mp4`）。2026-12-23 に予約ずみ（下の表）。1/2 のほかの動画は作らない・予約しない

## 2026-12-23 夕方：1/1 incredible の黄色い札を直した（本人「直して」）
「in」より意味の「〜ない」のほうが幅が広く、文字が右に寄って下線が左にはみ出していた。下線を文字の幅にそろえ、2本とも作り直し（`make/days/incredible.json` の css。長さ・声・ほかの画面は前と同じ）。短いパーツ（in・un など）で意味が長いときは、この css を写す
- 差し替えずみ（17:45ごろ）：Buffer の3つは同じIDのまま動画だけ入れかえ、YouTube は新しく上げて予約し直した（サムネ・関連動画・教育・子ども向けではない、確認ずみ）

## 1/2（土）remember 予約（2026-12-23 本人「おｋ」）
| SNS | 時間 | ID |
|---|---|---|
| インスタ | 19:00 | Buffer 6b2bcab72bffa8fa055f8541（曲 honobono 25、表紙1.0秒） |
| Threads | 19:30 | Buffer 6b2bcab82ab7af1bfccc327d（トピック 英語学習） |
| X | 20:00 | Buffer 6b2bcab8ddcefce61a04aa88 |
| YouTube | 20:00 | QGJ2RmGJPVM（サムネ・関連動画・教育・子ども向けではない、確認ずみ） |

## 12/29（火）finish（雪合戦）4つのSNSに予約ずみ（2026-12-24 本人OK）
| SNS | 時刻 | 予約 |
|---|---|---|
| インスタ | 19:00 | Buffer 6b2c7c64f4651c6202caac2e（`1229_finish_ig_loop.mp4`、曲 cute music free bgm honobono 25） |
| Threads | 19:30 | Buffer 6b2c7c64a67e7d5caa6424dc（`1229_finish_yt.mp4`、トピック 英語学習） |
| X | 20:00 | Buffer 6b2c7c65fd474052d296f059（`1229_finish_yt.mp4`） |
| YouTube | 20:00 | Tj3ZdKXq4xA（`1229_finish_yt.mp4`） |

- 4つとも「最後に最初の画面へ戻る版」を使う（2026-12-24 本人）。下の戻らない版（_ig・_bgm）は使っていない
- タグは新しい形（HOWTO-weekly.md「タグの形」）
- `1229_finish_game_ig.mp4`（インスタ）・`1229_finish_game_bgm.mp4`（Threads・X）・`1229_finish_yt.mp4`（YouTube、最後に最初の画面へ戻る）。投稿文 `1229_posts.json`、サムネ `yt_thumb/1229_thumb.jpg`、画面 `check_1229.jpg`
- 作り方：`../2026-12-21/v30game4/make/` と同じ。日ごとの設定は `make_yuki/days.json`。site/ は tangorou-web の yukigassen・try・game を並べ、index.html と game.js を make の yukigassen_index.html・site_game.js に入れかえ、「fi」がくっつかないように `*{font-variant-ligatures:none}` を足す
- 声：問題 Luna（間を詰めた）、例文 Zoe（0.88倍）、単語はアプリの声
