# 見本：毎日の単語を雪合戦の敵にするリール（v29gameword、2026-12-22）
本人「毎日の単語を紹介するけどそれをゲームしてる中で出す」「広告と思われないような工夫」「試しに作ってみて」。**見本。予約には入れていない（本人の確認待ち）**
- 12.6秒：ふつうの雪玉は「きかない！」＋「この敵、英単語でしか倒せない。」→ 3秒クイズ（q□□□□□□）→ quickly の雪玉が命中 → 例文カラオケ → 同じ敵にヒントなしでもう1回 → 「あれ？覚えちゃったでござる！」「いつの間にか、だホー！」→ 次の敵が来て最初の場面につながる
- アプリ名・無料・登録の言葉は入れない。お願いは「わからなかったら保存」の文字だけ
- 絵は雪合戦ゲームの素材（art.js・tangoro.webp・hochan.webp）。動きは動画用に描き直したもので、本物のゲーム（英単語の札を持った3人から選ぶ）とは遊び方がちがう
- 声：ほーちゃん Luna／quickly はアプリの声（Kokoro af_bella）／例文 Zoe／たんごろう VOICEVOX:白上虎太郎（投稿文にクレジットが必要）
- 作り方：make/ を作業フォルダに置き、tangorou-web の yukigassen/art.js・img/*.webp と npm の @fontsource/mochiy-pop-one・m-plus-rounded-1c を並べる → `python3 rec.py v.mp4` → `python3 audio.py` → ffmpeg で合わせる。単語は scene.html の W、時間は T と audio.py を変える
- 帯つき版（2026-12-22 本人案「遊びながら英単語覚えちゃった」を上に出す）：`quickly_game_obi_bgm.mp4`、作り方は make/scene_obi.html（BAN が帯の言葉）。見本。採用はまだ
