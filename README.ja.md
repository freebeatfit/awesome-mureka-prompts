# Awesome Mureka V9.6 プロンプト集

[Freebeat の Mureka V9.6 ページを開く](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6)

Mureka V9.6 向けのオリジナルプロンプト 20 個を収録しています。歌詞からの生成、説明からの生成、インストを含み、6 言語に対応します。

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [한국어](README.ko.md) · [Skill を導入](SKILL.md)

## 試聴：Mureka V9.6 で作った曲

4 曲とも 2026 年 12 月 30 日に Freebeat の Mureka V9.6 で生成した最初のテイクで、編集はしていません。

| モード | 入力 | 試聴 |
| --- | --- | --- |
| 歌詞から生成 | [Saltwater Switchboard](data/prompts/saltwater-switchboard.txt)：このリポジトリの 1 番目のプロンプトをそのまま使用 | [▶ 1:36](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_sgzdr18h2qzyr77pcec5ioysywhktecu/0.mp3) |
| 歌詞から生成 | スタイル：warm indie folk, acoustic guitar, female vocal。歌詞の冒頭：「Paper boats along the river line」 | [▶ 2:28](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_qnilxuv3ytkcn7esnr9m8eixd0vxcoe8/0.mp3) |
| 説明から生成 | warm indie folk song about paper lanterns over a harbor, female vocal, acoustic guitar | [▶ 1:58](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_pj5pju81d33oiya3ekqdt4dbdplkahh8/0.mp3) |
| インスト | calm lo-fi piano with soft vinyl crackle, slow tempo | [▶ 2:01](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_l5qshaztgjupuky9grb1t04tjmhljlkn/0.mp3) |

## Mureka V9.6 の制限

- **歌詞から生成**：歌詞は **5,000 文字**まで、スタイルプロンプトは **1,024 文字**まで。ボーカルの性別は `female` または `male` を指定できます（[Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)）。
- **説明から生成**：説明は **2,000 文字**まで。任意のスタイルは `pop`、`rock`、`jazz`、`r&b`、`edm`、`ambient`、`folk`、`latin`、`k-pop`、`j-pop`、`house`、`gospel`、`lo-fi` です（[Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)）。
- **インスト**：プロンプトは **1,024 文字**までです（[Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **目標長さ**：120〜300 秒で任意です。省略すると自動で決まります。ボーカル、リファレンス、メロディ入力とは併用できません（[曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[簡単生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[インスト生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **1 回のリクエスト**：1〜3 曲を生成できます（[曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[簡単生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[インスト生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- Mureka は V9.6 が Artificial Analysis のボーカル音楽ランキングで 1 位になったと説明しています（[Mureka](https://www.mureka.ai/blog_en/mureka-v9-6-back-at-no-1.html)）。

## プロンプト一覧

| # | タイトル | モード | 言語 | プロンプト | Freebeat で試す |
| --- | --- | --- | --- | --- | --- |
| 1 | ソルトウォーター・スイッチボード | 歌詞から生成 | en | [テキスト](data/prompts/saltwater-switchboard.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#saltwater-switchboard) |
| 2 | 紙凧の天気 | 歌詞から生成 | en | [テキスト](data/prompts/paper-kite-weather.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-kite-weather) |
| 3 | 残り火の回路 | 歌詞から生成 | en | [テキスト](data/prompts/ember-circuit.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#ember-circuit) |
| 4 | キッチンの灯り | 歌詞から生成 | es | [テキスト](data/prompts/luz-en-la-cocina.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#luz-en-la-cocina) |
| 5 | 裏庭の雨 | 歌詞から生成 | pt | [テキスト](data/prompts/chuva-no-quintal.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#chuva-no-quintal) |
| 6 | 風の窓 | 歌詞から生成 | ja | [テキスト](data/prompts/kaze-no-mado.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#kaze-no-mado) |
| 7 | 星明かりの隙間 | 歌詞から生成 | ko | [テキスト](data/prompts/byeolbit-teum.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#byeolbit-teum) |
| 8 | 小河の光 | 歌詞から生成 | zh | [テキスト](data/prompts/xiaohe-liang.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#xiaohe-liang) |
| 9 | 閉館後の美術館 | 説明から生成 | en | [テキスト](data/prompts/museum-after-hours.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#museum-after-hours) |
| 10 | 潮だまりの絵はがき | 説明から生成 | pt | [テキスト](data/prompts/tide-pool-postcard.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#tide-pool-postcard) |
| 11 | 屋上天気予報 | 説明から生成 | en | [テキスト](data/prompts/rooftop-weather-report.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#rooftop-weather-report) |
| 12 | 折り鶴ラジオ | 説明から生成 | ja | [テキスト](data/prompts/paper-crane-radio.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-crane-radio) |
| 13 | 小さな奇跡の市場 | 説明から生成 | ko | [テキスト](data/prompts/market-of-small-miracles.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#market-of-small-miracles) |
| 14 | 帰還の地図 | 説明から生成 | zh | [テキスト](data/prompts/map-of-returning.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#map-of-returning) |
| 15 | 温室の朝 | インスト | instrumental | [テキスト](data/prompts/glasshouse-morning.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#glasshouse-morning) |
| 16 | ほこり蛾の行進 | インスト | instrumental | [テキスト](data/prompts/dust-moth-procession.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#dust-moth-procession) |
| 17 | 地下鉄の雨コード | インスト | instrumental | [テキスト](data/prompts/subway-rain-code.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#subway-rain-code) |
| 18 | 湖上のランタン | インスト | instrumental | [テキスト](data/prompts/lanterns-over-lake.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#lanterns-over-lake) |
| 19 | 銅色のモンスーン | インスト | instrumental | [テキスト](data/prompts/copper-monsoon.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#copper-monsoon) |
| 20 | 夜の庭の機械 | インスト | instrumental | [テキスト](data/prompts/night-garden-machines.txt) | [Freebeat で試す →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#night-garden-machines) |

そのまま貼り付けられる全文は、各プロンプトのテキストファイルにあります。
