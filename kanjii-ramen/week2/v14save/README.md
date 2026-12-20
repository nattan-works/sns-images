# かんじい 12/21〜23 最後のページの予告＋保存の声（v14save、2026-12-20・本人確認待ち）
本人「かんじい用に英語で入れて」。たんごろうの v25voice / v26ask_voice / v27quickly で決まったやり方を、かんじいに英語で入れた版。元は `../v13en`（3択＋黄色い札＋英語の声）。絵・1秒目・ほかの声はそのまま。

## 変えたところ
1. **例文のページで最後のページを予告**：`Next: Got it? Or not? ▶`（たんごろう「次：わかった？わからなかった？ ▶」の英語版）。カラオケが始まって0.2秒で出し、▶は動かし続ける。例文のカードの下（y 775）
2. **最後のカードを2行に**：1行目＝今までのお願い（そのまま）、2行目＝「わからなかったら」の一言（必ず入れる）
3. **最後の声**：2行目と同じ言葉を声で。言うキャラは日ごとにランダム
   - インスタ（_ig）：保存のお願い。言葉はランダム
   - YouTube（_yt）：`Didn't get it? Watch it again!` で固定（たんごろうのショートと同じ考え）
4. 声が入る分、全体が約2.5秒のびた（17.5〜19秒）

| 日 | 単語 | 1行目（そのまま） | インスタ 2行目＝声 | YouTube 2行目＝声 | 言うキャラ |
|---|---|---|---|---|---|
| 12/21 | ごちそうさま | Got it right? Drop a 🍜! | Didn't get it? Save 📌 & try again! | Didn't get it? Watch it again! 🔁 | れんげ（Juno） |
| 12/22 | お守り | Got it right? Drop a ⛩️! | Didn't get it? Save 📌 for later! | 同上 | ぐる（Maeve） |
| 12/23 | 後輩 | Send this to a friend learning Japanese 👀 | Didn't get it? Save 📌 & review! | 同上 | かんじい（Holden） |

- 声：Higgsfield seed_audio。`../v13en/voice/save_*.wav`・`again_*.wav`。無音を詰めて loudnorm -18、44.1kHz ステレオ。文字起こしで確認（2本は余計な言葉が入ったので作り直し）。計8本 約1.6クレジット
- 確認用：`week_check.jpg`（左＝例文の予告、中＝インスタの最後、右＝YouTube の最後）

## YouTube のタイトル（案）
最初の言葉を「Learning Japanese?」にした（見る人が「自分のことだ」と思う言葉。たんごろうの「最初の10文字」のやり方）。説明文の1行目にも入れ、「🔁 Didn't get it? Watch it again!」を足した。`yt_upload.json`（前のタイトルは prev_title）

## スレッズ
夕方の答え合わせで次の朝のクイズを予告する一文は、`../threads-v2`（12/21 の見本、本人確認待ち）にもう入っている

## Buffer 差し替え（2026-12-20 23:30〜23:45、本人「声はこのままで、差し替えもOK」）
動画だけ差し替え。時間・曲・表紙（1200ms）はそのまま。インスタの投稿文に保存の一言（画面の2行目と同じ）を1行足した。
| 日本時間 | SNS | 単語 | 動画 |
|---|---|---|---|
| 12/21 0:00 | X（スレッドの2つ目） | ごちそうさま | `_bgm_v14save`（BGMあり・2行目は Watch it again） |
| 12/21 2:00 | インスタ | ごちそうさま | `_ig_v14save` |
| 12/22 0:00 | X | お守り | `_bgm_v14save` |
| 12/22 2:00 | インスタ | お守り | `_ig_v14save` |
| 12/22 22:00 | Threads | お守り | `_bgm_v14save` |
| 12/23 0:00 | X | 後輩 | `_bgm_v14save` |
| 12/23 2:00 | インスタ | 後輩 | `_ig_v14save` |
- `_bgm_v14save` は YouTube 用のループなし版（X・スレッズ用）

## YouTube 入れ替え（2026-12-21 0:00ごろ、パソコンのアプリ内ブラウザ・各日 8:00 公開予約）
タイトルは「Learning Japanese?」から始める形。説明文の1行目に「Learning Japanese? 🇯🇵」、🔁 Didn't get it? Watch it again! を追加。サムネは前と同じ1秒目（`../v13en/*_cover_v13en.jpg`）。
| 日 | 新 | 旧（非公開にした） |
|---|---|---|
| 12/21 ごちそうさま | XTbK2J_in_Y | m1eln9ogCZw |
| 12/22 お守り | s7CR2hXEo8w | lG2fDw4A0Fg |
| 12/23 後輩 | BnvBFk71pu4 | IPalTpwnKKk |
