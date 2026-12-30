# Awesome Mureka V9.6 提示詞精選

[開啟 Freebeat 上的 Mureka V9.6 頁面](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6)

收錄 20 則為 Mureka V9.6 撰寫的原創提示詞，包含帶歌詞寫歌、依描述寫歌與純音樂，涵蓋六種語言。

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [安裝 Skill](SKILL.md)

## 試聽：用 Mureka V9.6 做的歌

四首歌都是 2026 年 12 月 30 日在 Freebeat 上用 Mureka V9.6 做的，第一次生成，沒有剪輯。

| 用法 | 輸入 | 試聽 |
| --- | --- | --- |
| 帶歌詞寫歌 | [Saltwater Switchboard](data/prompts/saltwater-switchboard.txt)，本倉庫第一則提示詞，原樣使用 | [▶ 1:36](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_sgzdr18h2qzyr77pcec5ioysywhktecu/0.mp3) |
| 帶歌詞寫歌 | 風格：warm indie folk, acoustic guitar, female vocal。歌詞開頭：「Paper boats along the river line」 | [▶ 2:28](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_qnilxuv3ytkcn7esnr9m8eixd0vxcoe8/0.mp3) |
| 依描述寫歌 | warm indie folk song about paper lanterns over a harbor, female vocal, acoustic guitar | [▶ 1:58](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_pj5pju81d33oiya3ekqdt4dbdplkahh8/0.mp3) |
| 純音樂 | calm lo-fi piano with soft vinyl crackle, slow tempo | [▶ 2:01](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_l5qshaztgjupuky9grb1t04tjmhljlkn/0.mp3) |

## Mureka V9.6 的限制

- **帶歌詞寫歌**：歌詞最多 **5,000 個字元**，風格提示最多 **1,024 個字元**，可選人聲性別為 `female` 或 `male`（[Mureka API 文件](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)）。
- **依描述寫歌**：描述最多 **2,000 個字元**。可選風格包括 `pop`、`rock`、`jazz`、`r&b`、`edm`、`ambient`、`folk`、`latin`、`k-pop`、`j-pop`、`house`、`gospel` 與 `lo-fi`（[Mureka API 文件](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)）。
- **純音樂**：提示最多 **1,024 個字元**（[Mureka API 文件](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **目標長度**：120 到 300 秒，可選。省略時會自動決定。不能與 vocal、reference 或 melody 輸入一起使用（[歌曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[依描述寫歌](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[純音樂生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **每次請求**：生成 1 到 3 首歌曲（[歌曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[依描述寫歌](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[純音樂生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- Mureka 表示 V9.6 登上了 Artificial Analysis 人聲音樂排行榜第一名（[Mureka](https://www.mureka.ai/blog_en/mureka-v9-6-back-at-no-1.html)）。

## 提示詞列表

| # | 作品 | 模式 | 語言 | 提示詞 | 到 Freebeat 製作 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鹽水交換台 | 帶歌詞寫歌 | en | [文字檔](data/prompts/saltwater-switchboard.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#saltwater-switchboard) |
| 2 | 紙鳶天氣 | 帶歌詞寫歌 | en | [文字檔](data/prompts/paper-kite-weather.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-kite-weather) |
| 3 | 餘燼電路 | 帶歌詞寫歌 | en | [文字檔](data/prompts/ember-circuit.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#ember-circuit) |
| 4 | 廚房裡的燈 | 帶歌詞寫歌 | es | [文字檔](data/prompts/luz-en-la-cocina.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#luz-en-la-cocina) |
| 5 | 後院的雨 | 帶歌詞寫歌 | pt | [文字檔](data/prompts/chuva-no-quintal.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#chuva-no-quintal) |
| 6 | 風之窗 | 帶歌詞寫歌 | ja | [文字檔](data/prompts/kaze-no-mado.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#kaze-no-mado) |
| 7 | 星光的縫隙 | 帶歌詞寫歌 | ko | [文字檔](data/prompts/byeolbit-teum.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#byeolbit-teum) |
| 8 | 小河亮 | 帶歌詞寫歌 | zh | [文字檔](data/prompts/xiaohe-liang.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#xiaohe-liang) |
| 9 | 閉館後的博物館 | 依描述寫歌 | en | [文字檔](data/prompts/museum-after-hours.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#museum-after-hours) |
| 10 | 潮池明信片 | 依描述寫歌 | pt | [文字檔](data/prompts/tide-pool-postcard.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#tide-pool-postcard) |
| 11 | 屋頂氣象報告 | 依描述寫歌 | en | [文字檔](data/prompts/rooftop-weather-report.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#rooftop-weather-report) |
| 12 | 紙鶴電台 | 依描述寫歌 | ja | [文字檔](data/prompts/paper-crane-radio.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-crane-radio) |
| 13 | 微小奇蹟市場 | 依描述寫歌 | ko | [文字檔](data/prompts/market-of-small-miracles.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#market-of-small-miracles) |
| 14 | 歸途地圖 | 依描述寫歌 | zh | [文字檔](data/prompts/map-of-returning.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#map-of-returning) |
| 15 | 溫室清晨 | 純音樂 | instrumental | [文字檔](data/prompts/glasshouse-morning.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#glasshouse-morning) |
| 16 | 塵蛾行進曲 | 純音樂 | instrumental | [文字檔](data/prompts/dust-moth-procession.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#dust-moth-procession) |
| 17 | 地鐵雨碼 | 純音樂 | instrumental | [文字檔](data/prompts/subway-rain-code.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#subway-rain-code) |
| 18 | 湖上燈籠 | 純音樂 | instrumental | [文字檔](data/prompts/lanterns-over-lake.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#lanterns-over-lake) |
| 19 | 銅色季風 | 純音樂 | instrumental | [文字檔](data/prompts/copper-monsoon.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#copper-monsoon) |
| 20 | 夜園機器 | 純音樂 | instrumental | [文字檔](data/prompts/night-garden-machines.txt) | [到 Freebeat 試試 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#night-garden-machines) |

每則提示詞的完整內容都在對應的文字檔裡，可以直接複製貼上。
