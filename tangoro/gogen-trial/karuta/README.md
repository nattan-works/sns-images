# 合体かるたのリール（telescope、2026-12-23 見本。まだ予約していない）
本人「似たような場面ばかりだから、神経衰弱とかかるたみたいなので選ぶっていうのは？」「違う場面にしないと面白くない」→ 雪玉版（`../game/`）の代わり
- `telescope_karuta_ig.mp4`＝BGMなし（インスタ用）／`telescope_karuta_bgm.mp4`＝BGMあり（YouTube・X用）。11.3秒、画面は check.jpg（ループの終わりを付ける前のもの）
- 場面：畳の上のかるた（真上から）→ 合体した瞬間に、その単語の絵（望遠鏡で月を見る夜）に切り替わる。絵は前の試作の `../ill/telescope_scene.png`
- 冒頭：たんごろうの手が airport の札をパシッとたたくと、air（空）と port（港）に割れる
- ゲーム本体：tangorou-web の `game-gattai` ブランチ（`app/public/karuta/`、`game/karuta/README.md`）
- 作り方：試作版を `game/karuta/make-demo.sh` で作り、`make/all.sh 試作版フォルダ node_modules`。単語・札・時間は `make/day.json`
- ほかの単語で作るときは、その単語の絵（約0.75クレジット）が1枚いる
- 声：問題・保存＝Luna、例文＝Zoe、単語＝アプリの声（`../voice/telescope_w.wav` は無音なので使わない）
- 2026-12-23 本人「意味は最初は出さずにチャレンジ」→ 動画も、はじめは英語だけ。1.5秒後（2.8秒）に意味がポンと出る（day.json の hint）。合体のあとに「遠くを見る道具 → 望遠鏡」の一言
- 単語はアプリのゲームの単語（tangorou-web の game/karuta/words.txt）から選ぶ
- **2026-12-23 本人「最初に戻るようにしたらOK」** → 2本とも最後に最初の画面へ溶けて戻る終わり方を付けた（`make/all.sh` が自動で付ける）。リールの形はこれで決まり。まだ予約していない
