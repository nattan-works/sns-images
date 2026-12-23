# かんじい しーん：オノマトペの1本目（2026-12-23、v2 を本人OK・1/7に予約ずみ）
誰に向けた1本か：日本語を勉強中で、マンガやアニメが好きな人。
形は食券と同じ「失敗 → 言葉」。3択は入れない（案）。

| 秒（予定） | 画面 | 声（案） |
|---|---|---|
| 0〜2 | 黄色い札 In Japanese... ＋ SILENCE has a SOUND?! | かんじい「I'm SOUPER funny!」 |
| 2〜4 | 色が消えて「しーーん」。BGMも効果音も止める | なし |
| 4〜6.5 | 黄色い札 Anime fans, you know this scene! ＋ しーん shiin = dead silence | れんげ「Shiin! Dead silence!」＋日本人の声「しーん」 |
| 6.5〜9.5 | 例文カラオケ「みんな、しーんとしている。」Everyone is dead silent. | 日本人の声 |
| 9.5〜13 | オチ Wait! ONE MORE JOKE! ＋ Didn't get it? Watch it again!（最初へつながる） | かんじい「Wait! One more joke!」 |

- YouTube タイトル案：SILENCE has a sound in Japanese?! 🤫 しーん (shiin)
- 絵：gpt_image_2_6 を1枚（scene.png）。`make/bg.py` で縮めて左へ寄せた。静かな場面は同じ絵の色を落としただけ
- 静止画の作り方：`python3 make/bg.py` → `node make/still.js`

## 動画 v1（2026-12-23）
- `shiin_v1.mp4`（13秒、BGM入り、最初へつながる）。失敗 0〜2.4／無音 2.4〜4.7／言葉 4.7〜7.45／例文カラオケ 7.45〜10.1／オチ 10.1〜13
- 無音の間は枯れ葉が横切り、れんげちゃんとぐるちゃんが2回まばたきする
- 英語の声：seed_audio（かんじい Holden 2つ・れんげ Juno 1つ）。日本語：VOICEVOX:春日部つむぎ → **投稿文に「Voice: VOICEVOX:春日部つむぎ」が必要**
- 作り方：`make/` で bg.py → layers.py → node r.js → mix.sh。表紙は shiin_cover.jpg

## 動画 v2（2026-12-23、本人「アニメでよく出る、これ知らなきゃ、のようなパワーワードがいい」）→ 使うのはこちら
- 1秒目の黄色い札：In Japanese... → **Anime fans MUST know this!**
- 答えのページの札：**You'll see it in anime & manga!**
- `shiin_v2.mp4`。ほかは v1 と同じ

## 予約（2027-01-07 木、日本時間。2026-12-23 本人OK・設定ずみ）
| SNS | 時間 | 動画 | ID |
|---|---|---|---|
| X | 0:00 | shiin_v2.mp4（2つ目にアプリの案内） | 6b2bd1f799c01d442d576721 |
| インスタ | 2:00 | shiin_v2.mp4、表紙1秒。**インスタの曲は付けない** | 6b2bd1f8ff3a78fdea505d1d |
| YouTube | 8:00 | shiin_v2.mp4＋サムネ shiin_cover.jpg | kmcTRJjf6Y8 |
| Threads | 22:00 | shiin_v2.mp4 | 6b2bd1f805e4ac117505abe0 |

- インスタの曲を付けると無音の「しーん」の間も鳴るので、この回だけ自作BGM入りの動画をそのまま使う
- YouTube のチェックは問題なし。関連動画は「Hi! I'm Kanjii」（1/3 にアプリ紹介へ付け替え、食券と一緒に）
