# かんじい Tokyo Walk 富士山編（見本 2026-12-23）
**状態：v5（日本語は日本人の声）と v3（全部英語の声）を本人が聞き比べ中。予約していない。**
- 札：SHIBUYA／Snowy Mt. Fuji from here... for FREE?!（本人の案「渋谷から富士山見てないの？」「それも無料」から）
- 言葉：ふじさん → むりょう → みえる（3択、答えB can see）
- オチ：The view is むりょう... but ramen is NOT!
- 最後：Want to know where this is? Just ask us in the comments!（本人「どこから見えるか知りたい人は聞いてね」）
- 曲は渋谷編と同じ曲で、ピンポンの位置だけ変えた `bgm_fuji_21s.wav`。元の写真はここに入れない
- 出す日の案：12/30（「お正月」は1/2へ）。本人のOK待ち
- v2（本人の希望）：看板の赤い面とビルのロゴを、周りの建物になじませた（`scripts/blend.py`）。「雪の富士山」＝始まりの札に Snowy、「ゆき（雪）= snow」を追加
- v3：英語の声（れんげ Juno／ぐる Maeve／かんじい Holden、seed_audio 6つ＝1.8クレジット、残り10.02）。場面の切り替えは 9・13・20・24.5拍
- v5：日本語の言葉（ふじさん・むりょう・ふじさんが みえる）だけ、アプリと同じ VOICEVOX:春日部つむぎ（style 8、速さ0.75）に。英語はそのまま。**投稿文に「Voice: VOICEVOX:春日部つむぎ」が必要**。作業サーバー `~/vv/fuji_jp.py`
