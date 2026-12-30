# Awesome Mureka V9.6 프롬프트 모음

[Freebeat에서 Mureka V9.6 페이지 열기](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6)

Mureka V9.6용 오리지널 프롬프트 20개를 모았습니다. 가사로 곡 만들기, 설명으로 곡 만들기, 연주곡을 포함하며 6개 언어로 작성했습니다.

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [Skill 설치](SKILL.md)

## 들어보기: Mureka V9.6로 만든 곡

네 곡 모두 2026년 12월 30일 Freebeat에서 Mureka V9.6로 만든 첫 결과물이며 편집하지 않았습니다.

| 방식 | 입력 | 듣기 |
| --- | --- | --- |
| 가사로 곡 만들기 | [Saltwater Switchboard](data/prompts/saltwater-switchboard.txt): 이 저장소의 첫 번째 프롬프트를 그대로 사용 | [▶ 1:36](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_sgzdr18h2qzyr77pcec5ioysywhktecu/0.mp3) |
| 가사로 곡 만들기 | 스타일: warm indie folk, acoustic guitar, female vocal. 가사 첫 줄: “Paper boats along the river line” | [▶ 2:28](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_qnilxuv3ytkcn7esnr9m8eixd0vxcoe8/0.mp3) |
| 설명으로 곡 만들기 | warm indie folk song about paper lanterns over a harbor, female vocal, acoustic guitar | [▶ 1:58](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_pj5pju81d33oiya3ekqdt4dbdplkahh8/0.mp3) |
| 연주곡 | calm lo-fi piano with soft vinyl crackle, slow tempo | [▶ 2:01](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_l5qshaztgjupuky9grb1t04tjmhljlkn/0.mp3) |

## Mureka V9.6 제한 사항

- **가사로 곡 만들기**: 가사는 **5,000자**, 스타일 프롬프트는 **1,024자**까지입니다. 보컬 성별은 `female` 또는 `male`을 선택할 수 있습니다([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)).
- **설명으로 곡 만들기**: 설명은 **2,000자**까지입니다. 선택 스타일은 `pop`, `rock`, `jazz`, `r&b`, `edm`, `ambient`, `folk`, `latin`, `k-pop`, `j-pop`, `house`, `gospel`, `lo-fi`입니다([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)).
- **연주곡**: 프롬프트는 **1,024자**까지입니다([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- **목표 길이**: 120~300초를 선택할 수 있습니다. 생략하면 자동으로 정해집니다. 보컬, 레퍼런스, 멜로디 입력과 함께 사용할 수 없습니다([곡 생성](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html), [간편 생성](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html), [연주곡 생성](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- **한 번의 요청**: 1~3곡을 생성합니다([곡 생성](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html), [간편 생성](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html), [연주곡 생성](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- Mureka는 V9.6이 Artificial Analysis 보컬 음악 리더보드 1위에 올랐다고 말합니다([Mureka](https://www.mureka.ai/blog_en/mureka-v9-6-back-at-no-1.html)).

## 프롬프트 목록

| # | 제목 | 모드 | 언어 | 프롬프트 | Freebeat에서 만들기 |
| --- | --- | --- | --- | --- | --- |
| 1 | 소금물 교환대 | 가사로 곡 만들기 | en | [텍스트](data/prompts/saltwater-switchboard.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#saltwater-switchboard) |
| 2 | 종이연 날씨 | 가사로 곡 만들기 | en | [텍스트](data/prompts/paper-kite-weather.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-kite-weather) |
| 3 | 불씨 회로 | 가사로 곡 만들기 | en | [텍스트](data/prompts/ember-circuit.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#ember-circuit) |
| 4 | 부엌의 빛 | 가사로 곡 만들기 | es | [텍스트](data/prompts/luz-en-la-cocina.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#luz-en-la-cocina) |
| 5 | 뒤뜰의 비 | 가사로 곡 만들기 | pt | [텍스트](data/prompts/chuva-no-quintal.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#chuva-no-quintal) |
| 6 | 바람의 창 | 가사로 곡 만들기 | ja | [텍스트](data/prompts/kaze-no-mado.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#kaze-no-mado) |
| 7 | 별빛의 틈 | 가사로 곡 만들기 | ko | [텍스트](data/prompts/byeolbit-teum.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#byeolbit-teum) |
| 8 | 작은 강의 빛 | 가사로 곡 만들기 | zh | [텍스트](data/prompts/xiaohe-liang.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#xiaohe-liang) |
| 9 | 폐관 후의 미술관 | 설명으로 곡 만들기 | en | [텍스트](data/prompts/museum-after-hours.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#museum-after-hours) |
| 10 | 갯벌 엽서 | 설명으로 곡 만들기 | pt | [텍스트](data/prompts/tide-pool-postcard.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#tide-pool-postcard) |
| 11 | 옥상 일기예보 | 설명으로 곡 만들기 | en | [텍스트](data/prompts/rooftop-weather-report.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#rooftop-weather-report) |
| 12 | 종이학 라디오 | 설명으로 곡 만들기 | ja | [텍스트](data/prompts/paper-crane-radio.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-crane-radio) |
| 13 | 작은 기적의 시장 | 설명으로 곡 만들기 | ko | [텍스트](data/prompts/market-of-small-miracles.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#market-of-small-miracles) |
| 14 | 돌아오는 지도 | 설명으로 곡 만들기 | zh | [텍스트](data/prompts/map-of-returning.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#map-of-returning) |
| 15 | 유리 온실의 아침 | 연주곡 | instrumental | [텍스트](data/prompts/glasshouse-morning.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#glasshouse-morning) |
| 16 | 먼지나방 행진 | 연주곡 | instrumental | [텍스트](data/prompts/dust-moth-procession.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#dust-moth-procession) |
| 17 | 지하철 빗방울 코드 | 연주곡 | instrumental | [텍스트](data/prompts/subway-rain-code.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#subway-rain-code) |
| 18 | 호수 위 등불 | 연주곡 | instrumental | [텍스트](data/prompts/lanterns-over-lake.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#lanterns-over-lake) |
| 19 | 구리빛 몬순 | 연주곡 | instrumental | [텍스트](data/prompts/copper-monsoon.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#copper-monsoon) |
| 20 | 밤 정원의 기계 | 연주곡 | instrumental | [텍스트](data/prompts/night-garden-machines.txt) | [Freebeat에서 만들기 →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#night-garden-machines) |

바로 붙여 넣을 수 있는 전체 내용은 각 프롬프트의 텍스트 파일에 있습니다.
