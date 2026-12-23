# 語源回の試作：telescope（2026-12-20、まだ予約には入れていない）
本人「パーツに分けられる英単語を集められるならあり」「試しに作ってみて」。YouTube のリサーチで「語源 英単語」「英単語 イメージ」は直近1年の動画が少なかった（ギャップ）。

## 形（いつもの最終形＝v27quickly と同じ。ちがうのは穴埋めだけ）
- 穴埋めを**パーツごとに分けて、下に意味を出す**：`t _ _ _ ／ s _ _ _ e`、下に「遠く」「見る」（spec の `parts`）
- 答えのページで下が「tele＝遠く」「scope＝見る」に変わる
- オチ：「2つが合体した単語ホー🦉」「パーツで覚えると、ほかの単語のヒントに！」「tele（遠く）→ telephone・television」（2026-12-20 本人「二つの単語が合体してるから、それぞれで覚えておくとヒントになる、そんなことを言えたらいい」）
- 単語・意味・例文はアプリの単語データ（英検2級）から：We looked at the moon through a telescope.（私たちは望遠鏡で月を見ました。）
- 黄色の札（悩み）：長い単語が苦手な人へ／学年の札：英検2級
- 絵：Nano Banana 3（参考 ref_tangoro・ref_owl・world/winter/2_street、約0.75クレジット）を1枚、雪＋寄せる（snow_scene.py）。オチも同じ絵
- 声：ほーちゃん Luna「望遠鏡って、英語で言えるホー？」、Zoe「The word is: telescope.」から telescope を切り出し、例文 Zoe。文字起こしで確認済み
- 作り方：`scripts/quiz-min/build_min.py telescope_ig.json 出力 --no-bgm`／YouTube は `telescope_yt.json`（BGM）→ `scripts/yt-loop/loop_end.sh`
- 確認用：`check.jpg`（1秒・答え・例文・最後）、サムネ `yt_thumb/telescope_thumb.jpg`

## 黄色の札（パワーワード）の案
| 型 | 案 |
|---|---|
| 悩み（基本） | 長い単語が苦手な人へ／丸暗記が苦手な人へ／すぐ忘れちゃう人へ |
| 少し焦らせる | 冬休み明けテストに差がつく！ |
| いいこと（たまに） | 1つ覚えて3語ゲット！ |

## 次の単語の候補（アプリの単語データにあり、パーツに分けられる）
export・import・transport（port＝運ぶ）／predict（dict＝言う）／forecast（fore＝前に）／unknown・unfair・impossible（un・im＝〜ない）／disappear・disagree（dis＝反対）／international（inter＝間）／inspect・expect・respect（spect＝見る）／overseas・underground／uniform・bicycle

## 決めたこと
- **【2026-12-23 変更】高校の回の札は【高校英単語】にそろえる（本人決定）。下は前の決定**
- 学年の札は「英検2級」のままでよい（2026-12-20 本人「英検もウェブアプリでは扱ってるからこれはこれで良しとしよう」）。語源回は中学の単語にしぼらず、英検の単語も使う
- この形（3行のオチ・黄色の札「長い単語が苦手な人へ」）でOK。12/27 の週づくりから、月・水・金を語源回にする（2026-12-20 本人「OKそうしよう」）。VIDEO-RULES.md・HOWTO-weekly.md・START-HERE.md に書いた
