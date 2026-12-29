# 頭から離れない曲の試作（2026-12-29）

試作。どのSNSで使うかは未定なので、pick_bgm.py の候補には入れていない。
- sabi_loop_v1.mp3：歌なし・120BPM・88秒・-14 LUFS。最後が頭につながる
- make_song.py：曲を組み立てるプログラム（numpy / scipy。外の素材は不使用）
- 並び：サビ 0:00 → 静かなA 0:16 → 引っぱるB 0:32 → サビ 0:48 → B 1:04 → 半音上のサビ 1:12
- 和音：Fmaj7 → G7 → E7 → Am7（3つ目のソだけ半音上げ）

## v2（同じ日）：「音がよくないから入ってこない」を受けて、音を作り直し
- sabi_loop_v2.mp3：曲の並び・メロディは v1 と同じ。和音は9の音を足して厚くした
- 音源（録音された本物の楽器。曲での商用利用OK・クレジット不要）
  - VCSL https://github.com/sgossner/VCSL （CC0）：マリンバ、ビブラフォン、手拍子、シェイカー、コンガ
  - virtuosity_drums https://github.com/sfzinstruments/virtuosity_drums （CC0）：ハイハット
  - jRhodes3d https://github.com/sfzinstruments/jlearman.jRhodes3d （音源の再配布は CC BY、曲作りに使うのは CC0）：エレピ
- キック・ベース・パッド・無限音階は自作の音。音源そのものはここに入れていない
- 必要なもの：numpy scipy soundfile soxr pyloudnorm pedalboard
