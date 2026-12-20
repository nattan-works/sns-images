# かんじい 12/24〜12/30（week3、2026-12-20 作成）
本人「外国人がよく目にするだろう日本語を出していこう。今は知ってもらって反応をもらうことが一番」。
形は v13en（本人OKで型に決定）：いいこと型の黄色い札＋3択（たて）＋英語の声（れんげ Juno・ぐる Maeve・かんじい Holden）＋単語と例文は日本語（アプリの音声）。

| 日 | 単語 | 黄色い札（型） | 答え | 絵の動き |
|---|---|---|---|---|
| 12/24 | ありがとう | Talk with Japanese people!（日本人と話せる） | A | 絵＋雪 |
| 12/25 | ラーメン | Must-try in Japan!（訪日） | B | 動く絵（seedance mini） |
| 12/26 | すみません | Not just "sorry" in Japan!（日本人の使い方） | C | 絵＋雪 |
| 12/27 | 寿司 | Must-know before visiting Japan!（訪日） | B | 動く絵（seedance mini） |
| 12/28 | コンビニ | You'll see this everywhere in Japan!（訪日） | C | 絵（家の中なので寄せるだけ） |
| 12/29 | やばい | Heard in every anime!（アニメ） | A | 絵（家の中なので寄せるだけ） |
| 12/30 | お正月 | Visiting Japan in January? Know this!（訪日・行事） | B | 絵＋雪 |

- 答えの位置は A/B/C をばらばらに（全部 A にしない）
- 絵：gpt_image_2_6（`ill/`、1語2枚＝14クレジット）。動く絵 4本×5＝20クレジット。英語の声 約21＋サンプル。合計 約40クレジット
- `words.json`＝単語・問い・オチ・声のせりふ、`posts.json`＝各SNSの本文・時間・YouTube タイトル
- 動画：`out/*_ig.mp4`（インスタ・BGMなし）、`*_bgm.mp4`（X・Threads）、`*_yt.mp4`（YouTube・ループ）、`*_cover.jpg`（1.2秒目）
- 例文カラオケ：`frames/`（scripts/kanjii-v9/frames_world.js）
- 寿司・やばい・コンビニは絵が上に寄っていたので scene_shift を 400／420／340 に
- 確認用：`week_check.jpg`
