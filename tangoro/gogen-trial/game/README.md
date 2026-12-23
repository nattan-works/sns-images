# 合体ゲームのリール（telescope、2026-12-23 見本。まだ予約していない）
本人「今までのいろんな人のアドバイスとか指標をもとに最適解で作って。ゲーム自体も作らないといけない」
- `telescope_gattai_ig.mp4`＝BGMなし（インスタ用）／`telescope_gattai_bgm.mp4`＝BGMあり（YouTube・X用）。11秒、画面の見本は check.jpg
- ゲーム本体：tangorou-web の `game-gattai` ブランチ（`app/public/gattai/`、`game/gattai/README.md`）。遊べる試作版：https://claude.ai/artifact/13KsaRHg7QYbsaneTp2cTj （本人だけ）
- 作り方：試作版を `game/gattai/make-demo.sh` で作り、`make/all.sh 試作版フォルダ node_modules`（@fontsource の mochiy-pop-one と m-plus-rounded-1c）。単語・言葉・時間は `make/day.json`

## 数字から決めたこと
- 冒頭1.3秒：「その英単語、割れます。」と同時に、airport が air（空）と port（港）にパカッと割れる。言葉だけでなく動きで手を止める。答え（telescope）は見せない
- 全体11秒、例文は答えのあとすぐ（12/21 の振り返り：例文に入る所で大きく落ちた）
- 札に意味も書いて、考えれば解ける形に。最後は「tele は telephone・television にも！」＋保存＋「長い単語も、覚えられた！」

## 声
- 問題・保存＝ほーちゃん Luna、例文＝Zoe（前の試作のもの）。単語＝アプリの声（Kokoro af_bella）
- **`../voice/telescope_w.wav` は音が入っていない（無音）ので使わない。** 前の試作の動画（telescope_tangoro_*.mp4）も単語の声が出ていない
