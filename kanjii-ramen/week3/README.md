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

## 予約の記録（2026-12-20。12/21に `v14save` へ差し替え済み。今の予約は `v14save/README.md`）

### YouTube（かんじい チャンネル）
| 日付 | 単語 | 動画ID |
|---|---|---|
| 12/24 | ありがとう | 7I-hZxAhGjo |
| 12/25 | ラーメン | lrtxOUEcY0I |
| 12/26 | すみません | ajfrGYnG-zw |
| 12/27 | 寿司 | -N-GvQGyfQY |
| 12/28 | コンビニ | O8CVYvxAqYU |
| 12/29 | やばい | FWjzCMCaX_0 |
| 12/30 | お正月 | zJBnmyuaCqM |

すべて朝8:00 公開予約。
言語設定：チャンネルの「アップロード動画のデフォルト設定」で 動画の言語＝英語／タイトルと説明の言語＝英語／カテゴリ＝教育。
予約中10本と過去動画（抜き取り）も英語になっていることを確認済み（見る人が英語の人なので英語が最適。日本語の単語は中身として出ているだけ）。

### Buffer（タグ「新しい形」）
- インスタ：リール、表紙は1.2秒の所、音楽は著作権フリー（音量15／動画の音100）
  - 12/24 Warm Memories（Vestevent）／12/25 Pretty Chill（Max Holm）／12/26 Soft Saturday（Sbvce）／12/27 Drift Away（Giulio Cercato）／12/28 Lazy River（Phury）／12/29 Midnight Dreamer（Giulio Cercato）／12/30 Life Is Beautiful（Trendify）
  - 時刻：前日 17:00 UTC（日本時間 当日 2:00）
- X：3つ続きの投稿（問題＋表紙画像 → 答え＋BGM動画 → アプリのリンク）。前日 15:00 UTC（日本 0:00）
- Threads：12/24・26・28・30 は動画1本、12/25・27・29 は画像＋答え＋リンクの3つ続き。当日 13:00 UTC（日本 22:00、12/21〜23とそろえた）
