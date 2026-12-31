# 1/4 お年玉（12/31。最初の1枚と声の見本ができた。本人の返事待ち）
調べ：`youtube/research/2026-12-31_kanjii-otoshidama.md`
- 目的：日本へ行く人が「自分もやりそう」と笑って、「お年玉」を1つ覚える
- 冒頭（別のAI3人とも1位、8・8・7点。想像の採点）：**GRANDMA GAVE ME CASH! ...IT WASN'T FOR ME.**
- ほかの案：Happy New Year! ...Why is my wallet EMPTY?!（6・6・5点）／Kids GET cash. Adults PAY. Which are YOU?（5・5・3点）。FREE MONEY in Japan?! は4・5・5点で、富士山の回と似る・詐欺っぽいので外した
- 直し：子どもは手を出さない（ねだる絵にしない）。おばあちゃんは日本のおばあちゃんと絵で分かるように。袋は赤一色にしない
- 流れ（16秒くらい）
  1. 居間。小さな袋をもらって大喜び。冒頭の言葉（2秒）
  2. 袋に寄る「れんげちゃんへ」。IT HAS A NAME ON IT!（3秒）
  3. お年玉 otoshidama = New Year's money for KIDS（3秒）
  4. 2人が受け取る。「お年玉、ありがとう！」カラオケ（4秒）
  5. おち：かんじいにも「かんじいへ」。中は……みかん。THIS ONE HAS MY NAME!（3秒）→ 冒頭と同じポーズで戻る
- **全部無料で作る**（12/31 本人「無料のを使って作れない？」）。残り1.17クレジットは使わない
  - 絵：`seedream_v4_5` の high、`use_unlim: true`（2880×5120、約6分待ち、0クレジット）。お手本は `v9-omikuji/e/0102_top.png` と `v8-oshogatsu-promo/e/0101_temizu.png`
  - 英語の声：Kokoro（Apache-2.0、`voice/say_kokoro.py`）。見本 `voice/muryou_koe_mihon.mp3`＝かんじいA onyx、かんじいB fenrir、れんげ bella、ぐる emma
  - 日本語の声：VOICEVOX 春日部つむぎ
- **部屋は、今の日本のふつうのリビング＋こたつ**（12/31 本人「和室は殺風景」「無理に昔っぽくしなくてよい、今の日本の炬燵のある部屋」）。フローリング・ラグ・白い壁・カーテン・エアコン・テレビ台・ソファ・もこもこのこたつ布団。残りの3枚も `e/0104_top_ima.png` をお手本に、同じ部屋にする
- **3人の靴下**（12/31 本人「靴下はかせてほしい」）：かんじい＝赤に白い線、れんげ＝黄色に白い線、ぐる＝ラベンダーに白い線（本人「ピンクに合うくつした」。髪のピンクに合わせた）。`kutsushita.py`。残りの絵も同じ。注文文に肌色・桃色の無地の靴下と書かない（はだしに見える）
- 最初の1枚：**`0104_top_v2.png`**（`top.py`）。`seedream_v5_lite` の high、`use_unlim: true`、0クレジット。形のおかしい鏡もちは `kagami_kesu.py` で消した（元の絵 `e/0104_top_ima_moto.png`）。`0104_top_v1.png` は前の和室版
- 出す所：X・インスタ・YouTube（Threads は止める。12/31 本人）
