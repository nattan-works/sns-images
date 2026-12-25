# 毎日ちがうゲームにする（2026-12-24 本人「ゲームたくさんあるから順に出す」「明日から新しくして」）
| 日 | 単語 | ゲーム | 出だし |
|---|---|---|---|
| 12/25 | vacation | 文字さがし | 冬休みの予定、こたつ。（12/24 本人。前の「冬休みって、英語で言える？」はパワーワードとして弱かった） |
| 12/26 | start | まちあるき | 勉強は、明日から。 |

- `_bgm`＝YouTube・Threads・X 用、`_ig`＝BGMなし（インスタ用）。`MMDD_thumb.jpg`＝サムネ、`MMDD_check.jpg`＝確認用
- 出だしは絵ではなく、ゲームの画面（文字さがしの盤／町を歩いている画面）にパワーワードを乗せる（json の `gopen`）。下にたんごろう（アプリの絵文字・ゲームの絵）
- 作り方
  - 声：`cd make; python3 voice.py VOICEVOX一式`（voicevox_core 0.16.3、`9.vvm` は github.com/VOICEVOX/voicevox_vvm の **タグ 0.16.3**。main のものは形式が合わない）
  - まちあるき：`cd make; python3 rec_sanpo.py たんごろうアプリのpublic node_modules 1226.json [machi|yama|ichi]` で本物のゲームを1コマずつ録る（鳴った音・読んだ声の時刻も `log.json` に残る。12/31 の夜の年の市は ichi）
  - 仕上げ：`cd ../../shippai/make; DAY=../../2026-12-28/rotation/make/1226.json python3 make.py たんごろうアプリのpublic node_modules`
- 声：VOICEVOX:白上虎太郎（投稿文に入れる）

## 予約（2026-12-24 夜に入れ替え。3回目の版＝ゲームの画面から始まる形）
| 日 | YouTube | Buffer インスタ／Threads／X | 前の版（YouTube、非公開。公開後に消す） |
|---|---|---|---|
| 12/25 | FZkHnRVwTEY（20:15。声を直した版） | 6b1e9f6c2efac0defc1d23bc／6b2a2c67b3b57be55d2befa2／6b2a2c658ce2727aa13005fa | （8eGdjYPUbDc は12/25に削除）T9TWJRHY-TE・0Di6ze7_EeI・UPpo7acJKp4・HjIwfairY3g |
| 12/26 | uB97DbD0f0k | 6b1e9f6c2efac0defc1d23c0／（文字だけの質問のまま）／6b2a2c658ce2727aa13005fb | XSLGwxzmF6A・i7txqDg2hBI・下書き xrJElFvgVhY |
投稿文：`1225_posts.json`・`1226_posts.json`
- 1/2 remember だけ、出だしがまだ絵（テストで頭をかかえる）。ゲームの画面にそろえるか、本人の返事待ち
- これからの順：12/27 雪合戦・12/28 かるた・12/29 雪合戦・12/30 かるた・12/31 まちあるき（夜の年の市）・1/1 かるた・1/2 文字さがし・1/3 行き止まりでござる！。1/4 から5つを順に

## 2026-12-25 vacation の例文の声を直した
- 画面は「I like winter vacation.」、声はアプリの別の例文「We went to the beach during summer vacation.」だった。Kokoro af_bella（0.95）で画面と同じ文を読んだ `voice/1225_ex_kokoro.wav` に差し替え
- 再発防止：`shippai/make/make.py` は、例文の声 `exvo` が書いていないと止まる
