# Awesome Mureka V9.6 提示词精选

[打开 Freebeat 上的 Mureka V9.6 页面](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6)

收录 20 条为 Mureka V9.6 编写的原创提示词，包含带歌词写歌、按描述写歌和纯音乐，覆盖六种语言。

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [安装 Skill](SKILL.md)

## 试听：用 Mureka V9.6 做的歌

四首歌都是 2026 年 12 月 30 日在 Freebeat 上用 Mureka V9.6 做的，第一次生成，没有剪辑。

| 用法 | 输入 | 试听 |
| --- | --- | --- |
| 带歌词写歌 | [Saltwater Switchboard](data/prompts/saltwater-switchboard.txt)，本仓库第一条提示词，原样使用 | [▶ 1:36](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_sgzdr18h2qzyr77pcec5ioysywhktecu/0.mp3) |
| 带歌词写歌 | 风格：warm indie folk, acoustic guitar, female vocal。歌词开头：“Paper boats along the river line” | [▶ 2:28](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_qnilxuv3ytkcn7esnr9m8eixd0vxcoe8/0.mp3) |
| 按描述写歌 | warm indie folk song about paper lanterns over a harbor, female vocal, acoustic guitar | [▶ 1:58](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_pj5pju81d33oiya3ekqdt4dbdplkahh8/0.mp3) |
| 纯音乐 | calm lo-fi piano with soft vinyl crackle, slow tempo | [▶ 2:01](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_l5qshaztgjupuky9grb1t04tjmhljlkn/0.mp3) |

## Mureka V9.6 的限制

- **带歌词写歌**：歌词最多 **5,000 个字符**，风格提示最多 **1,024 个字符**，可选人声性别为 `female` 或 `male`（[Mureka API 文档](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)）。
- **按描述写歌**：描述最多 **2,000 个字符**。可选风格包括 `pop`、`rock`、`jazz`、`r&b`、`edm`、`ambient`、`folk`、`latin`、`k-pop`、`j-pop`、`house`、`gospel` 和 `lo-fi`（[Mureka API 文档](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)）。
- **纯音乐**：提示最多 **1,024 个字符**（[Mureka API 文档](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **目标时长**：120 到 300 秒，可选。不填写时自动决定。不能与 vocal、reference 或 melody 输入一起使用（[歌曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[按描述写歌](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[纯音乐生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- **每次请求**：生成 1 到 3 首歌曲（[歌曲生成](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)、[按描述写歌](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)、[纯音乐生成](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)）。
- Mureka 表示 V9.6 登上了 Artificial Analysis 人声音乐排行榜第一名（[Mureka](https://www.mureka.ai/blog_en/mureka-v9-6-back-at-no-1.html)）。

## 提示词列表

| # | 作品 | 模式 | 语言 | 提示词 | 去 Freebeat 制作 |
| --- | --- | --- | --- | --- | --- |
| 1 | 盐水交换台 | 带歌词写歌 | en | [文本](data/prompts/saltwater-switchboard.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#saltwater-switchboard) |
| 2 | 纸鸢天气 | 带歌词写歌 | en | [文本](data/prompts/paper-kite-weather.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-kite-weather) |
| 3 | 余烬电路 | 带歌词写歌 | en | [文本](data/prompts/ember-circuit.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#ember-circuit) |
| 4 | 厨房里的灯 | 带歌词写歌 | es | [文本](data/prompts/luz-en-la-cocina.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#luz-en-la-cocina) |
| 5 | 后院的雨 | 带歌词写歌 | pt | [文本](data/prompts/chuva-no-quintal.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#chuva-no-quintal) |
| 6 | 风之窗 | 带歌词写歌 | ja | [文本](data/prompts/kaze-no-mado.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#kaze-no-mado) |
| 7 | 星光的缝隙 | 带歌词写歌 | ko | [文本](data/prompts/byeolbit-teum.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#byeolbit-teum) |
| 8 | 小河亮 | 带歌词写歌 | zh | [文本](data/prompts/xiaohe-liang.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#xiaohe-liang) |
| 9 | 闭馆后的博物馆 | 按描述写歌 | en | [文本](data/prompts/museum-after-hours.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#museum-after-hours) |
| 10 | 潮池明信片 | 按描述写歌 | pt | [文本](data/prompts/tide-pool-postcard.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#tide-pool-postcard) |
| 11 | 屋顶天气预报 | 按描述写歌 | en | [文本](data/prompts/rooftop-weather-report.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#rooftop-weather-report) |
| 12 | 纸鹤电台 | 按描述写歌 | ja | [文本](data/prompts/paper-crane-radio.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-crane-radio) |
| 13 | 微小奇迹市场 | 按描述写歌 | ko | [文本](data/prompts/market-of-small-miracles.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#market-of-small-miracles) |
| 14 | 归途地图 | 按描述写歌 | zh | [文本](data/prompts/map-of-returning.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#map-of-returning) |
| 15 | 温室清晨 | 纯音乐 | instrumental | [文本](data/prompts/glasshouse-morning.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#glasshouse-morning) |
| 16 | 尘蛾行进曲 | 纯音乐 | instrumental | [文本](data/prompts/dust-moth-procession.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#dust-moth-procession) |
| 17 | 地铁雨码 | 纯音乐 | instrumental | [文本](data/prompts/subway-rain-code.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#subway-rain-code) |
| 18 | 湖上灯笼 | 纯音乐 | instrumental | [文本](data/prompts/lanterns-over-lake.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#lanterns-over-lake) |
| 19 | 铜色季风 | 纯音乐 | instrumental | [文本](data/prompts/copper-monsoon.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#copper-monsoon) |
| 20 | 夜园机器 | 纯音乐 | instrumental | [文本](data/prompts/night-garden-machines.txt) | [去 Freebeat 试试 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#night-garden-machines) |

每个提示词的完整可粘贴文本都在对应的提示词文件中。
