# かんじい v8min（12/20〜12/23 の作り直し・2026-12-18）

本人「21日からも新しいのにしてほしい」「最適解で」、見本の 12/22 お守りに「OK」。
12/19 おにぎり（v7pop）と同じ「言葉を少なくしたクイズ」の形で、12/20〜12/23 の4本を作り直した。

- 12/20 仲間（3択）／12/21 ごちそうさま（もとは答えを当てる形 → 3択に：Itadakimasu・Gochisosama・Oyasumi）／12/22 お守り（3択）／12/23 後輩（もとは答えを当てる形 → 3択に：Kohai・Sensei・Nakama）
- 絵：クレジットを使わず、12/13 の `../anim2/` の動く絵を使った。文字がキャラにかぶらないよう、絵を 280px 下へずらした（`scene/`。上は空の色をのばした）
- 声：ぐるちゃん（問い）・れんげちゃん（答え）は VOICEVOX 春日部つむぎ（style 8、Higgsfield の作業サーバーで作成）、例文はアプリの音声（kanjii-ramen の data/audio-src/c-xxxx-ex.mp3）、オチはかんじい（太郎、Higgsfield seed_audio、1つ0.2クレジット）。声は loudnorm -18
- 例文のカラオケ：`frames/`（scripts/kanjii-v9/frames_world.js で作成。ごちそうさまだけ見出しの文字を小さく）
- 最後のお願い（ランダム）：仲間＝送ってね／ごちそうさま＝「Got it right? Drop a 🍜!」／お守り＝「Got it right? Drop a ⛩️!」／後輩＝送ってね
- クイズの形：4本とも3択
- 作り方：`python3 make_specs.py` → `python3 ../../../scripts/quiz-min/build_min.py <spec> out/<名前>.mp4 [--no-bgm]`（メモリが足りないので1本ずつ）

## 予約（Buffer、2026-12-18）
前の予約12件（インスタ・X・Threads）を消して、新しく入れ直した。新しい予約には Buffer のタグ「新しい形」を付けた。時間は前と同じ（X 0:00・インスタ 2:00・Threads 23:00）。
- X：1つ目＝表紙（`out/*_cover_v8min.jpg`）、2つ目＝答えの文と BGM 入りの動画、3つ目＝アプリの案内
- インスタ：BGM なしの版（`*_ig_v8min.mp4`、表紙 offset 500）。**インスタの曲はまだ付けていない**（Buffer の画面で付ける）
- Threads：仲間・お守りは BGM 入りの動画、ごちそうさま・後輩は表紙の画像＋答えのスレッド
- YouTube Studio の 12/20〜12/23 は前の版のまま（パソコンで差し替えが必要）
