# かんじい 12/24〜12/30：新しい形（予告＋「わからなかったら」の一言＋声）2026-12-21
12/24「ありがとう」の見本を本人が見て「OKこれで差し替え」。week3（v13en）を week2/v14save と同じ形にした。
- 例文ページに `Next: Got it? Or not? ▶`、最後のカード2行目＋同じ言葉の声
- インスタ（_ig）＝保存の一言、X・Threads（_bgm）と YouTube（_yt・ループつき）＝`Didn't get it? Watch it again! 🔁`
- 声は week2/v13en/voice の save_*・again_* を使い回し（新しいクレジットなし）

| 日 | 単語 | 声 | インスタの2行目 |
|---|---|---|---|
| 12/24 | ありがとう | ぐる | Save 📌 for later! |
| 12/25 | ラーメン | れんげ | Save 📌 & try again! |
| 12/26 | すみません | かんじい | Save 📌 & review! |
| 12/27 | 寿司 | ぐる | Save 📌 for later! |
| 12/28 | コンビニ | れんげ | Save 📌 & try again! |
| 12/29 | やばい | かんじい | Save 📌 & review! |
| 12/30 | お正月 | ぐる | Save 📌 for later! |

- 直した所：コンビニの例文ページは題字「= convenience store」が左右で切れていた（前の版から）→ `fix_konbini.py` で縮めた。ラーメンは例文カードが高いので予告の札を下げた（y 812）
- 作り方：`make_week.py` → `fix_konbini.py` → `build_all.sh`。確認用：`week_check.jpg`（1秒目・例文・インスタの最後・X/YouTubeの最後）

## 予約の差し替え（2026-12-21、本人「OKこれで差し替え」）
### Buffer（時間・曲・表紙1200msはそのまま）
- インスタ7本：`_ig_v14save`。投稿文に保存の一言を1行足した
- X7本：答え（2つ目）の動画を `_bgm_v14save` に
- Threads：動画の日（12/24・26・28・30）を `_bgm_v14save` に。画像の日（12/25・27・29）はそのまま
### YouTube（各日8:00公開予約。タイトルは「Learning Japanese?」から）
| 日 | 新 | 旧（非公開にした。消していない） |
|---|---|---|
| 12/24 ありがとう | kYj09nKEhL8 | 7I-hZxAhGjo |
| 12/25 ラーメン | E6-6A5ucdPU | lrtxOUEcY0I |
| 12/26 すみません | zFYV4fHsn84 | ajfrGYnG-zw |
| 12/27 寿司 | XLUSNMer4rM | -N-GvQGyfQY |
| 12/28 コンビニ | MgptDQdD_5I | O8CVYvxAqYU |
| 12/29 やばい | WFowc4A2rSI | FWjzCMCaX_0 |
| 12/30 お正月 | kXEqE8fbQh4 | zJBnmyuaCqM |
- Studioのコツ：日付はカレンダーを押すより「2026/12/25」と打ち込むほうが確実。時刻は欄を1回押してから全選択して打つ

## 2026-12-23 の変更
- お正月（X・インスタ・Threads・YouTube kXEqE8fbQh4）は 12/30 → 2027/1/1 の同じ時刻へ。12/30 は Tokyo Walk ハチ公編
- YouTube のタイトルを3本変更（本人OK。最初を「Learning Japanese?」からその回の中身に）：12/26 すみません「Not just "sorry"! …」／12/28 コンビニ「Everywhere in Japan! …」／1/1 お正月「Japan in January! …」。12/24・25・27・29 は前のまま

## 2026-12-23 声のクレジットを追加（本人「入れて頂戴」）
- 「Voice: VOICEVOX:春日部つむぎ」が抜けていたので足した。動画・時間・曲・表紙はそのまま
- Buffer 20本：インスタ8（12/24〜29・1/1・1/4）、Threads の動画4（12/24・26・28・1/1）、X の答え8（同じ8日）
- YouTube の説明文：予約中8本＋公開ずみ13本（12/9〜18・20〜22）
- 足していないもの：12/23 渋谷編（声は英語だけ）

## プロフィールの声のクレジット（2026-12-23 本人が変更、3つとも画面で確認ずみ）
- インスタ・Threads・X（@kanjii_ramen）の自己紹介の最後に `Voice: VOICEVOX:春日部つむぎ` を追加
- X は160文字の上限のため「Anime, food & daily life words.」を外した
