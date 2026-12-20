# 見本：quickly（はやく）「ゆっくりと」が1000回を超えた次の1本（v27quickly、2026-12-20）
本人「はやくを作ってみて」。ヒットした「ゆっくりと（slowly）」の反対の言葉で、同じ人にまた届くことをねらう。まだ予約には入れていない。
- 形：最終形（v25voice と同じ。黄色い札・穴埋め・学年の札・答えの予告・例文の予告「次：わかった？わからなかった？ ▶」・最後の保存の声）
- 黄色い札（悩み）：時間がない人へ／学年：中2英単語／穴埋め 7文字（blank_size 95 で右のボタンの範囲に入らないように）
- 例文：Come here quickly!（はやくこっちに来て！）※アプリの単語データからではなく、この見本用に作った
- オチ：「quickly でも slowly でもいいホー🦉」「自分のペースで、1日1語」／お願い：わかったら❤️（文字）、保存の声はほーちゃん「わからなかったら保存して、見返すホー！」
- 絵：Nano Banana 3（参考 ref_tangoro・ref_owl・world/winter/2_street）`ill/quickly_scene.png`（雪の町を走る）・`ill/quickly_ochi.png`（単語カードを掲げる）。動く絵：seedance（5秒、前に走ってくる。前だけ再生して最後のコマで止める）`ill/quickly_anim_raw.mp4` → `ill/quickly_scene.mp4`。オチは雪＋寄せる（snow_scene.py）
- 声：ほーちゃん Luna「はやくって、英語で言えるホー？」、Zoe「The word is: quickly.」から quickly を切り出し、例文 Zoe。文字起こしで確認
- 確認用：`check.jpg`（1秒・答え・例文・最後）

## 予約（2026-12-20 本人「そうする」）
- インスタ 12/22 19:00 の busy を quickly に入れ替え（Buffer の動画と説明文。曲・表紙・時間はそのまま）。busy は翌週に回す
- 説明文：1行目「時間がない人へ」、「ゆっくり」の反対はこれ…。ほーちゃんの声だけなので VOICEVOX のクレジットは外した
- X・YouTube・スレッズの 12/22 は busy のまま（この作業では変えていない）

## X・スレッズ・YouTube もそろえた（2026-12-20 本人「揃えよう」）
- Buffer：X 12/22 7:30（問題の画像＋本文）・19:00（リール＋本文）、スレッズ 12/22 7:30・18:30（画像＋本文）を quickly に。スレッズ 12/21 18:30 の「明日の朝7:30は…」を「はやく」に直した
- 画像：`threads/1222-1-mondai.jpg`・`threads/1222-2-kotae.jpg`（tangoro_threads_v2.py／_pm.py、spec は threads/quickly_am.json・quickly_pm.json）
- YouTube：`quickly_tangoro_yt.mp4`（BGM＋ループ、最後の声は固定の「わからなかったら、もう1回見てね！」）、サムネ `yt_thumb/1222_thumb.jpg`、タイトル・説明は `yt_upload.json`。Studio の 12/22（oOXt2GM3trU, busy）と入れ替える
- YouTube Studio（たんごろう英単語のチャンネル）：新 **eGFJInj602A**（12/22 20:00 公開予約、サムネ・タイトル・説明・子ども向けではない）。旧 oOXt2GM3trU（busy）は予約を外して非公開で残した（翌週に使う）。関連動画の付け直しはまだ
