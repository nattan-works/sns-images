# かんじい「お茶（回転寿司）」の案（2026-12-27。まだ案。絵・動画は作っていない）
- 本人の案：回転寿司の、お茶をいれられる物（お湯が出る蛇口）の**本物の写真**に、かんじいたちがお茶をいれているところを合わせる
- 言葉：お茶（おちゃ／ocha）。予定は 2027-01-08。本人のOKをもらってから作る
- 写真：本人は撮らない（2026-12-27 本人「本物の回転寿司屋さんの写真つくれるでしょ」）。AIで作った写真風の絵を使う。実在の店ではない。店名・ロゴなし
- 1枚目の見本（2版）：`kanjii_ocha_moji.jpg`（文字あり）、`kanjii_ocha_shashin.jpg`（文字なし）。写真 `bg.png`＋イラスト `ch2.png` を `awase.py` で合わせ、`title.py` で文字を入れる
- 2026-12-27 本人の直し：
  - 光る目（星の入った目）は「こわい」→ 使わない。いつもの細い笑い目・ふつうの目に
  - 「リアルな写真にかんじいたちがいる場面がいい。一体化してなくていい」→ 写真になじませず、白ふちのイラストを上に置く
  - 「いつものかんじいたちのイラストにして」→ `../../character-v2/kanjii_v2.png` と `ref_guru_renge_nofuku.png` を見本にする
  - 前の版（立体でなじませた絵）は `mae/`。使わない

## 流れの案（Claude）
1. 0秒：1枚目の絵。「WAIT... IS THIS A SINK?!」＋お茶
2. 3択：A) Washing hands / B) Making tea / C) Soy sauce ＋3・2・1
3. 答え：B。粉茶 → 湯のみでボタンを押す → お湯
4. 例文（カラオケ）：「お茶をいれます。」I make tea.
5. オチ：かんじいが、自分の器にお湯を入れてしまう「Oops... instant ramen!」→ 最初に戻る

## 気をつけること
- 出てくるのはお茶ではなく熱いお湯。手を出す場面は作らず、「Careful, it's HOT!」を一言入れる
- 「外国の人はまちがえる」と笑わない。失敗するのはいつもかんじい
- 粉茶かティーバッグかは店でちがう。「どの店も粉茶」と言い切らない

## 資料
- https://nippon.com/en/features/jg00076
- https://soranews24.com/2024/09/21/how-to-use-the-self-serve-dispensers-for-green-tea-at-conveyor-bel-sushi-restaurants-in-japan/
- https://Japan-guide.com/e/e2036_kaitenzushi.html

## お茶のいれ方 3枚（2026-12-27 本人「このかんじいたちで、お茶を入れるときの手順を作ってほしい」）
- `kanjii_ocha_irekata_1〜3.jpg`、一覧 `kanjii_ocha_irekata_ichiran.jpg`。作り方 `tejun.py`
- 1 粉茶を入れる（ぐる）→ 2 湯のみでボタンを押してお湯を入れる（かんじい。Careful, it's HOT!）→ 3 いただきます（3人）
- **お箸でまぜる手順は入れない**（本人「なんでお箸入ってる？」）。`ch3.png` のまん中（お箸を持ったれんげ）は使わない

## 1本につなげた見本（2026-12-27 本人「これに日本語つけて パワーワード、おちもね」）
- `kanjii_ocha_douga.mp4`（13.95秒、曲入り）。作り方 `ocha_make.py`（`ig` をつけると曲なし・Save の版）。一覧 `kanjii_ocha_irekata_ichiran.jpg`
- 流れ：パワーワード「WAIT... IS THIS A SINK?!」→「NOPE! IT'S FOR お茶」→ 1 粉茶を入れます → 2 お湯を入れます → 3 いただきます（ふりがなつきカラオケ）→ オチ：かんじいが蛇口のお湯をお風呂にする「AHH... BEST BATH EVER!」→ Didn't get it? Watch it again! → 最初に戻る
- 3択クイズと3・2・1は入れていない（手順の回なので）
- 冒頭の組み合わせ：まるくて元気（Luckiest Guy）・背景の飾りなし・黄＋黒ふち・ブルブル。曲 `bgm_kanjii_02.wav`
- 声：英語は れんげ Juno／ぐる Maeve／かんじい Holden。日本語は VOICEVOX:春日部つむぎ（投稿文にクレジットを書く）
- まだ予約していない。本人のOKのあとに、投稿文とインスタ版を作る
- オチの変更（2026-12-27 本人「インスタントラーメンはどうなのｗ 欧米の人たちの笑いのツボがわからない、これでうけるの？」）：「INSTANT RAMEN!」→「BEST BATH EVER!」。知識がいらず、見れば分かる。出だしの「手を洗うところ？」につながり、最初に戻ると話がつながる
