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
