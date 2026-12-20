# たんごろうの日本語の声 候補（2026-12-20）
言わせた1文：「わからなかったら、保存するでござる！」（Higgsfield seed_audio、無音だけ切った。速さはそのまま）
文字起こしで4本とも言葉が合っていることを確認済み。

| | 声（preset） | voice_id |
|---|---|---|
| A | Benji | e6f9b893-51b1-51d3-afe9-9e0482cb7ac1 |
| B | Archie | bd072316-f77c-588b-b6e5-e46b9b03d008 |
| C | Pixie | 0178ef57-ada4-43d9-992b-8d9221045bb4 |
| D | Cody | 1ffcdbb3-078b-5491-959d-359e3021e917 |

- `ALL_A-B-C-D.mp3`：A→B→C→D の順に続けて聞ける1本
- ほーちゃんは Luna、かんじいは 太郎（たんごろうでは使わない）

## 日本人の声（VOICEVOX 白上虎太郎）を追加（2026-12-20、本人が VOICEVOX の規約に同意）
かんじいの女の子の声（VOICEVOX 春日部つむぎ）の男の子版。声変わり直後の少年の声。クレジット・追加料金なし。
| | スタイル（style id） | 高さ | 速さ |
|---|---|---|---|
| H | ふつう（12） | そのまま | 1.1 |
| I | わーい（32） | そのまま | 1.1 |
| J | ふつう（12） | 少し高め（+0.05） | 1.1 |
- 作り方：Higgsfield の作業サーバー `~/vv`（voicevox_core 0.16.2、モデル `9.vvm`、辞書は GitHub r9y9/open_jtalk の open_jtalk_dic_utf_8-1.11。sourceforge の配布先は今つながらない）。Python は `PYTHONPATH=~/vv/pylib`
- 規約（VOICEVOX の README より）：「VOICEVOX:白上虎太郎」とクレジットを書けば商用・非商用で使える。詳細 https://www.virvoxproject.com/voicevoxの利用規約
- 参考：Higgsfield の 太郎 の高さを上げた案は、言葉が崩れる・語尾が「ござった」になるので不採用
