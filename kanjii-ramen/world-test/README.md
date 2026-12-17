# かんじい 世界の版（試作 2026-12-17）
たんごろうの新しい作り方（場面の絵を画面いっぱいに・その単語に合わせて動く・つかみの帯）を、かんじいに当てはめた試し。
- 1219_onigiri：コンビニの中で、かんじい・ぐるちゃん・れんげちゃんがおにぎりを持って喜ぶ（Nano Banana 3 → seedance 2.5、35クレジット）
- 声：太郎（単語・例文）、taro_A（せいかいは〜）
- 1219_kanjii_ig_world.mp4 = 声だけ（インスタで音楽をつける用）、1219_kanjii_bgm_world.mp4 = BGM入り（YouTube・X用）
- 作り方：scripts/kanjii-v9/frames_world.js → build_world.py
- かんじいの世界（場所・季節）は別の日に相談して決める

## 声（2026-12-17 決定）
- 2人で分ける。ぐるちゃん＝問いかけ「ねえねえ、『〇〇』って、なんて意味かな？」（Higgsfield seed_audio **Daisy** 032386ec-491b-5bdc-81ac-49e9a6a2c89d、atempo 1.12）
- れんげちゃん＝「せいかいは、エー！〇〇！」と例文（**Roxie** f6448975-768e-4327-b932-1b7c973d58e9、答えは atempo 1.12）
- かんじい（太郎 6b528d43-c056-4a2f-9d82-1591a7ba13b0）はオチだけ。例「ほっほっほ。ぜんぶ、わしが食べてしもうたわい！」
- 片言ではなく、ふつうの日本語で話す。最後まで見てもらえることを基準にせりふを決める
- 時間割と声は voice2/plan.json に書く（build_world.py が読む）

## 声をアプリと同じに（2026-12-17 変更）
- ぐるちゃん・れんげちゃんの声は、アプリと同じ **VOICEVOX 春日部つむぎ（ノーマル、style 8）** にした。ぐるちゃんは少し高め（pitch +0.05）
- 例文はアプリの音声ファイル（kanjii-ramen の data/audio-src/c-0013-ex.mp3）をそのまま使う
- オチはかんじい（太郎）のまま
- VOICEVOX は Higgsfield の作業サーバー（/home/user/vv）で動かす。作り方は scripts/kanjii-v9/voicevox/say.py（[ファイル名, 文, pitch, speed, intonation] の一覧を渡す）
- **クレジット表記が必要**：説明文に「VOICEVOX:春日部つむぎ」を入れる
- 声の大きさは loudnorm（-18）でそろえる。時間割は voice3/plan.json

## 例文のカラオケ（必須・2026-12-17 本人の決定）
- 日本語の例文を声で読むときは、読んでいる所の文字が赤に変わっていく「カラオケの文字追いかけ」を**必ず**入れる。今後抜けないように
- 例文にはふりがな（example_ruby「二[ふた]つ」の形）をつける
- frames_world.js が ex_k01.png〜（k 個目まで赤）と karaoke.json を作り、build_world.py が例文の声の無音とかなの数で時間を割って並べる
- plan.json に "karaoke": {"voice": 例文の声のファイル, "at": 声の始まり秒} がないと、build_world.py は止まる
- 投稿はBGM入りの版を使う（本人OK）。1219 は 1219_kanjii_bgm_world4.mp4
