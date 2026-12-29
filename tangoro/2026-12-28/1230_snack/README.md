# 12/30（水）snack「事件でござる！」（2026-12-29 本人「今日の夜に全部やっといて」で4つとも予約ずみ）
- 理由：本人「同じゲームばかり」「明日は早速変えて」。transport の動画は 1/8 へ
- 流れ（11.3秒、YouTube 10.7秒）：冒頭「知らない単語、とりあえずウ。」→ ウ snake を届ける → 事件でござる！ → ヘビ → 「じゃあ、おやつは？」3・2・1 → snack → 例文 → ほーちゃん → 最初へ
- 動画：`1230_ig.mp4`（曲なし・インスタ）`1230_bgm.mp4`（X・Threads）`1230_yt.mp4`（YouTube）。文：`posts.json`。サムネ：`1230_thumb.jpg`。画面：`check.jpg`
- 作り方：`make/mk1230.py`。本物のゲーム（/jiken/）の絵を描く部分を読みこみ、時刻ごとに録る。曲は `scripts/bgm/bgm_tangoro_02.wav` を `make/p/` に置く。フォントは npm の @fontsource（mochiy-pop-one・dela-gothic-one・m-plus-rounded-1c）。クレジット0
- 例文と声：アプリの snack_e1.mp3（文字起こしで同じ文と確認）。たんごろうの声は VOICEVOX 白上虎太郎
- 別のAI3つに通しで見せた（続き 5・6・6）→ 指が答えを先に指す・問題文が小さい・ヘビの頭に字が重なる・「まかせる」が分からない、を直した。直したあとは未採点。残る弱い所：例文から絵が止まる

## 予約（2026-12-29 夜）
| インスタ 19:00 | Threads 19:30 | X 20:00 | YouTube 20:00 |
|---|---|---|---|
| Buffer 6b2b822c0b13a9773e294963（曲 honobono 25、表紙0.5秒） | 6b2b822db381c8984ad629aa（トピック 英単語） | 6b2b822df7116d976073f23c | FQbM9u5jEjw（サムネ・関連動画 vWo0mZDoGbc・教育・子ども向けではない・AI「いいえ」） |
- 前の transport の YouTube WBF-PmyCAXk は非公開。1/8 に使う
- ゲームも同じ日に全部3択にした（tangorou-web の docs/jiken.md）
- YouTube Studio は `studio_upload.js` を eval できない（ページの決まり）。同じ中身を直接実行する
