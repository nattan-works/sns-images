# 「失敗の場面」から始める回（週に1本、2026-12-27 の週づくりから）
- 冒頭の絵：`ill/test_atama.png`（1530×2720、Higgsfield の Nano Banana 3、0.75クレジット、2026-12-23）。寺子屋でテスト中に頭をかかえるたんごろう
- 冒頭の画面の見本：`bouto_mihon.jpg`（文字は `bouto_mihon.html`）。文字は「昨日、覚えたのに…／出てこない！」。黄色い枠の中は赤い文字（合体かるたの冒頭と同じ。2026-12-23 本人「赤字使う？」）。頭のTに文字をかぶせない
- 絵の考え方：顔を大きく、気持ちは「あわてる」1つだけ、動きの途中から始める。かわいそうに見せない（涙なし）
- 参考にした画像：`../higgsfield/refs/ref_tangoro.png`、`../world/winter/1_terakoya.png`、`../gogen-trial/ill/telescope_scene.png`
- 本人の確認：冒頭の画面は 2026-12-23 OK。単語は remember

## 見本（remember、2026-12-23。まだ予約していない・本人の確認待ち）
- `remember_shippai_bgm.mp4`＝BGMあり（YouTube・X用）／`remember_shippai_ig.mp4`＝BGMなし（インスタ用）。12.3秒、画面は `check.jpg`
- 流れ：0〜1.85秒 冒頭の画面 → 文字さがし（3・2・1、途中で r の1文字目のヒント）→ 5秒で指がなぞる → 単語の声 → 例文 → 8.45秒「rememberも、覚えられた！」＋保存 → 最初の画面に戻る
- 作り方：`make/`（単語・時間は `day.json`、画面は `scene.html`）。`python3 make.py たんごろうアプリの public フォルダ node_modules`。盤は本物の文字さがしの `board.js`、部屋と ほーちゃんもゲームの絵。画面は動画用に組み直したもの（ゲームをそのまま録ったものではない）
- 声：たんごろう＝VOICEVOX 白上虎太郎（`make/voice.py`、無料。この作業場所でも作れる）、単語・例文＝アプリの声、保存＝今あるほーちゃんの声。**投稿文に「声：VOICEVOX:白上虎太郎」**
- **remember は 12/15 に前の形で一度出している**（YouTube 114回・インスタ 97〜100回）。1/2（土）12時からアプリの週の7問が文字さがしで、remember も入っている → 出すなら 1/2 が合う（案、本人の確認待ち）
