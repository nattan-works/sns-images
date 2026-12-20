# かんじい 12/20〜12/23 たんごろうと同じ1秒目の形（v11call、2026-12-20）
本人「たんごろうの投稿が整理できてたら、かんじいも同じ形に変える」。たんごろうの v24call（形 E）と効果をそろえた。
たんごろうのリール（12/19 slowly）が普段の約6倍見られた（24時間の予想 約130回 → 18時間で約800回、スキップ率42.9%（低）・シェア率と保存率が高）のを受けて。

1秒目：黄色の札（悩みへの呼びかけ・英語）＋「3-sec quiz」の札とタイマー＋大きな問題＋穴埋め（3択をやめた）。0秒から3,2,1、答え3秒目。

| 日 | 単語 | 黄色の札 | 型 | 穴埋め | 前のパワーワード |
|---|---|---|---|---|---|
| 12/20 | 仲間 | Watch anime but can't speak? | 悩み | teammates | Anime fans know this one! |
| 12/21 | ごちそうさま | Going to Japan? Don't be rude! | 少し焦らせる | gochisosama | You'll hear this every day in Japan! |
| 12/22 | お守り | Exams coming up? | 悩み | lucky charm | Every shrine in Japan sells this! |
| 12/23 | 後輩 | Only know "senpai"? | 悩み | kohai | Senpai has a partner word! |

- 絵・動く絵・声は v8min のまま（クレジットなし）。全体 約14〜15秒
- `_ig_`＝インスタ用（BGMなし）、`_bgm_`＝X・Threads 用（BGMあり）
- 作り方：`scripts/quiz-min/build_min.py` に `blank_word`（穴埋めにする言葉を答えと別に指定。空白はマスにしない）を足し、「3-sec quiz」の札も `dy` で下げるようにし、長い黄色の札は画面に収まるまで自動で小さくした（前の spec はそのまま動く）
- 確認用：`week_check.jpg`（上：1秒目、下：例文）
