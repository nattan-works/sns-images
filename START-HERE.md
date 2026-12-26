# ここから読む（今使うものの一覧）

## ★ 動画を作るときは、毎回 `SAKUSEI-SHIJI.md`（動画づくりの指示書）から始める
**その前に `KYOTSU-SNS.md`（全SNS共通の作り方。2026-12-26）**。たんごろう・かんじい以外のSNSも、ここから始める。
本人の合図は「始めて」だけ。だれが・どのチャットで作るときも同じ（2026-12-25 本人）。下は、くわしい資料の場所。

2026-12-20 に整理しました。**ここに書いてあるものだけが「今の形」**です。迷ったらここに戻ってください。
週づくり・振り返り・Duet など、だれが作業するときも最初にこれを読みます。

**たんごろうのSNSの今の状態・残りの作業は `tangoro/HIKITSUGI.md`**（2026-12-23 から）

## 1. 方針と型（まずこの3つ）
| ファイル | 中身 |
|---|---|
| `SNS-STRATEGY.md` | 何をねらうか（方針・今わかっていること） |
| `VIDEO-RULES.md` | 動画の型（1秒目・黄色の札・パワーワード・本数など。たんごろう・かんじい共通） |
| `tangoro/HOWTO-weekly.md` | たんごろうの毎週の手順と、YouTube ショートの作り方（まとめ） |

かんじいの毎週の手順は `kanjii-ramen` リポジトリの `docs/sns-weekly.md`。

**YouTube の設定（両チャンネル）は `youtube/channel_settings.md`**：タグ・ハッシュタグ・サムネ・カテゴリ・再生リスト・投稿時間・間隔。予約の前に下の「予約の前の確認」と一緒に見る。

## 2. 今の見本（新しい週はここをコピーして作る）
| アプリ | 今の見本 | 作るスクリプト |
|---|---|---|
| たんごろう | **ゲームの動画** `tangoro/2026-12-21/v30game4/`（README を最初に読む）。前の穴埋めクイズ `v24call/` の形は使わない | 同じ場所の `make/`（`days.json`・`all5.sh`） |
| かんじい | `kanjii-ramen/week3/v14save/`（3択＋英語の声＋最後の予告と「わからなかったら」の一言。作り方は同じ場所の `make_week.py`・README） | 同じ `scripts/quiz-min/build_min.py` |

- たんごろうの語源回（月・水・金、高校の単語）の見本：`tangoro/gogen-trial/karuta/`（合体かるた。**2026-12-23 本人OK**）。`gogen-trial/` 直下の telescope は前の穴埋めの形
- YouTube のループの終わり方：`scripts/yt-loop/loop_end.sh`
- BGM：`scripts/bgm/`、効果音：`scripts/sfx/`
- 見本の spec は、同じ週の古い版のフォルダ（`tangoro/2026-12-21/v22power`、`tangoro/2026-12-14/v15edo`、`kanjii-ramen/week2/v8min`・`kanjii-ramen/week2/v13en` の声と表紙）の絵や声を使っている。**この4つは動かさない・消さない**（v22power は古い動画・設定を archive へ移し、絵と声だけ残した。2026-12-20）
- `scripts/` のほかのファイル（reel_v5・reel_v6・kanjii_quiz_ill・buffer/ など）は前の形の道具。新しく作るときは使わない

## 3. 背景・キャラ・決まり
- たんごろうの世界：`tangoro/WORLD.md`、背景 `tangoro/world/`、ブランド `tangoro/brand/`
- かんじいの世界：`kanjii-ramen/world/WORLD.md`、背景 `kanjii-ramen/world/`
- 隠れる範囲のガイド：`kanjii-ramen/guide/`
- YouTube の説明欄のひな形：`youtube/upload_default_description.md`、チャンネル説明 `youtube/channel_description_v4.md`

## 4. 振り返り
- `kanjii-ramen/tokyo-walk/NEXT.md`（かんじいの街歩きシリーズと、12/31「おおみそか」など年末年始の引き継ぎ。**12/27の週づくりの前に読む**）
- `tangoro/reviews/NEXT.md`（次の週に活かすこと）と `tangoro/reviews/` の各週のまとめ

- `youtube/research/`（お手本の動画とコメント欄の調べ。週づくりの前に読む）

## 次の予定（かんじい YouTube）
- 1/3 の振り返りで：かんじいのタイトルの結果を見る → YouTube の 21:00 を1週間試す（`youtube/channel_settings.md` の「投稿時間」）

## 5. 古いもの
- `archive/` に、今は使わない昔の週・昔の版をそのままの場所の形で移しました（中身は `archive/README.md`）。**新しく作るときは見ない**
- 今の週のフォルダ（`tangoro/2026-12-14`・`2026-12-21`・`kanjii-ramen/week2`）に残っている版のフォルダは、予約・見本・分析で使っているもの
