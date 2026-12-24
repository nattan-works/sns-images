# 毎日ちがうゲームにする（2026-12-24 本人「ゲームたくさんあるから順に出す」「明日から新しくして」）
| 日 | 単語 | ゲーム | 出だし |
|---|---|---|---|
| 12/25 | vacation | 文字さがし | 「冬休み」って、英語で言える？ |
| 12/26 | start | まちあるき | 勉強は、明日から。 |

- `_bgm`＝YouTube・Threads・X 用、`_ig`＝BGMなし（インスタ用）。`MMDD_thumb.jpg`＝サムネ、`MMDD_check.jpg`＝確認用
- 出だしは絵ではなく、ゲームの画面（文字さがしの盤／町を歩いている画面）にパワーワードを乗せる（json の `gopen`）。下にたんごろう（アプリの絵文字・ゲームの絵）
- 作り方
  - 声：`cd make; python3 voice.py VOICEVOX一式`（voicevox_core 0.16.3、`9.vvm` は github.com/VOICEVOX/voicevox_vvm の **タグ 0.16.3**。main のものは形式が合わない）
  - まちあるき：`cd make; python3 rec_sanpo.py たんごろうアプリのpublic node_modules 1226.json [machi|yama|ichi]` で本物のゲームを1コマずつ録る（鳴った音・読んだ声の時刻も `log.json` に残る。12/31 の夜の年の市は ichi）
  - 仕上げ：`cd ../../shippai/make; DAY=../../2026-12-28/rotation/make/1226.json python3 make.py たんごろうアプリのpublic node_modules`
- 声：VOICEVOX:白上虎太郎（投稿文に入れる）
