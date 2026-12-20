# かんじい 声を英語にした見本（v13en、2026-12-20）
本人「分からなくていいのは単語だけ」。問い・答え・オチの声を英語に。単語と例文は日本語（アプリの音声）のまま。
形は v12merit（3択＋いいこと型の黄色い札）。

| 役 | 声（Higgsfield seed_audio preset） | セリフ |
|---|---|---|
| れんげちゃん（問い・アメリカ英語） | Juno a3ce02fe-4d3e-55bc-b4d4-a4801b9acdb4 | Hey! What does nakama mean? |
| ぐるちゃん（答え・イギリス英語） | Maeve 64cf4f1a-61c8-5938-9aea-83d12b2e1d13 | It means teammates! ＋ アプリの声「なかま」 |
| かんじい（オチ・少し低め） | Holden 3c9d6053-6334-592c-8997-4e325286af3f | Ho ho. But someone has to carry Kanjii! |

- 本人が候補9つから選んだ（れんげ＝1、ぐる＝4、かんじい＝8）
- 声は前後の無音を切り、loudnorm -18、44.1kHz ステレオ
- 1本あたり 英語の声3つ（約0.6クレジット）

## 4本ぜんぶ（2026-12-20 本人「この作り方に変えよう！今日の分から」）
| 日 | れんげ（問い） | ぐる（答え）＋アプリの声 | かんじい（オチ） |
|---|---|---|---|
| 12/20 仲間 | Hey! What does nakama mean? | It means teammates! ＋なかま | Ho ho. But someone has to carry Kanjii! |
| 12/21 ごちそうさま | What do Japanese people say after a meal?（1.17倍速） | Thanks for the meal! In Japanese... ＋ごちそうさま | Ho ho. Kanjii said it... then asked for seconds! |
| 12/22 お守り | Hey! What does omamori mean? | It means lucky charm! ＋おまもり | Ho ho. Kanjii got twelve charms... for one exam! |
| 12/23 後輩 | Senpai's younger partner is called...? | The younger one is called... ＋こうはい | Ho ho. Kanjii says he's everyone's senpai... even the noodles! |
- 問いの声は3秒目の答えまでに終わる長さにする（長いときは文を短く作り直すか、少しだけ速く）。声の間（0.25秒より長い無音）は詰めた
- 表紙 `*_cover_v13en.jpg` は 1.2 秒目（1秒目の画面）。X・Threads の画像投稿にも使う
- 英語の声：サンプル15本＋本番8本で 約5クレジット

## Buffer 差し替え（2026-12-20 夕方、本人「この作り方に変えよう！今日の分から」）
10件。時間はそのまま。本文の1行目を黄色い札の言葉にした。インスタの表紙は 1200ms（1秒目）。インスタの曲は空のまま（本人が付ける）。
| 日本時間 | SNS | 単語 | 差し替え |
|---|---|---|---|
| 12/20 23:00 | Threads | 仲間 | 動画（BGMあり） |
| 12/21 0:00 | X | ごちそうさま | 1つ目＝表紙、2つ目＝動画（BGMあり） |
| 12/21 2:00 | インスタ | ごちそうさま | 動画（BGMなし） |
| 12/21 23:00 | Threads | ごちそうさま | 表紙（答えはスレッド2つ目） |
| 12/22 0:00 | X | お守り | 表紙＋動画 |
| 12/22 2:00 | インスタ | お守り | 動画（v10hook から差し替え） |
| 12/22 23:00 | Threads | お守り | 動画 |
| 12/23 0:00 | X | 後輩 | 表紙＋動画 |
| 12/23 2:00 | インスタ | 後輩 | 動画 |
| 12/23 23:00 | Threads | 後輩 | 表紙 |
- 仲間のインスタ・X は 12/19〜20 にもう出ているのでそのまま
- YouTube Studio の 12/20〜23 は前の版のまま（パソコンで差し替えが必要）

## インスタの曲（2026-12-20、本人「基本お願いしたい」で Claude が付けた）
音量：曲 15・動画 100
- 12/21 2:00 ごちそうさま：Matcha Latte（Giulio Cercato）
- 12/22 2:00 お守り：Cherry Blossom（Ella Joy Meir）
- 12/23 2:00 後輩：Shibuya (Instrumental)（Sugartapes）

## YouTube 入れ替え（2026-12-20 夕方、パソコンのアプリ内ブラウザで実施・各日 8:00 公開予約）
新しい形（英語の声・BGMあり・ループ付き）。サムネは1秒目（`*_cover_v13en.jpg`）。タイトルの最初は黄色い札と同じ言葉。タイトル・説明文は `yt_upload.json`。
| 日 | 新 | 旧（非公開にした） |
|---|---|---|
| 12/21 ごちそうさま | m1eln9ogCZw | qCEA0qVh7t8 |
| 12/22 お守り | lG2fDw4A0Fg | CtFvqNRkgKQ |
| 12/23 後輩 | IPalTpwnKKk | KmYlEDjkmGc |
- 12/20 仲間（pRZwijwiKss）はもう公開済みなのでそのまま
- メモ：YouTube Studio のページは eval できないので、`studio_upload.js` の中身を直接 javascript_tool に貼って使った
