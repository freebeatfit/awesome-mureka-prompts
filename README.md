# Awesome Mureka V9.6 Prompts

[Open the Mureka V9.6 page on Freebeat](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6)

[简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Install the skill](SKILL.md)

Twenty original prompts for Mureka V9.6. They cover lyrics, song descriptions, and instrumentals in six languages.

| In this repo | On Freebeat |
| --- | --- |
| Read the full prompt text, copy a prompt file, and adapt the idea | Open the Mureka V9.6 page and paste the prompt into the matching fields |

## Listen: made on Mureka V9.6

Four songs made on Freebeat with Mureka V9.6 on December 30, 2026, first take, unedited.

| Way | What went in | Listen |
| --- | --- | --- |
| Lyrics to song | [Saltwater Switchboard](data/prompts/saltwater-switchboard.txt), the first prompt below, used as written | [▶ 1:36](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_sgzdr18h2qzyr77pcec5ioysywhktecu/0.mp3) |
| Lyrics to song | Style: warm indie folk, acoustic guitar, female vocal. Lyrics open with “Paper boats along the river line” | [▶ 2:28](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_qnilxuv3ytkcn7esnr9m8eixd0vxcoe8/0.mp3) |
| Description only | warm indie folk song about paper lanterns over a harbor, female vocal, acoustic guitar | [▶ 1:58](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_pj5pju81d33oiya3ekqdt4dbdplkahh8/0.mp3) |
| Instrumental | calm lo-fi piano with soft vinyl crackle, slow tempo | [▶ 2:01](https://fb-video-n3.freebeat.ai/lmp/generated/audio/2026/12/30/audio_l5qshaztgjupuky9grb1t04tjmhljlkn/0.mp3) |

## Mureka V9.6 limits

- **Lyrics to song:** lyrics up to **5,000 characters**, a style prompt up to **1,024 characters**, and optional vocal gender `female` or `male` ([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html)).
- **Prompt to song:** a description up to **2,000 characters**. The optional styles are `pop`, `rock`, `jazz`, `r&b`, `edm`, `ambient`, `folk`, `latin`, `k-pop`, `j-pop`, `house`, `gospel`, and `lo-fi` ([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html)).
- **Instrumental:** a prompt up to **1,024 characters** ([Mureka API](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- **Target length:** 120 to 300 seconds is optional. Mureka chooses automatically when it is left out. It cannot be combined with vocal, reference, or melody inputs ([song generation](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html), [easy generation](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html), [instrumental generation](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- **Batch size:** one to three songs per request ([song generation](https://platform.mureka.ai/docs/api/operations/post-v1-song-generate.html), [easy generation](https://platform.mureka.ai/docs/api/operations/post-v1-song-easy-generate.html), [instrumental generation](https://platform.mureka.ai/docs/api/operations/post-v1-instrumental-generate.html)).
- Mureka says that V9.6 topped the Artificial Analysis vocal music leaderboard ([Mureka](https://www.mureka.ai/blog_en/mureka-v9-6-back-at-no-1.html)).

## Lyrics to song

### 1. Saltwater Switchboard (en)

> Blended coastal dream-pop and broken-beat soul at 102 BPM. Use a raspy male lead that starts in close chest voice, opens into airy falsetto on the chorus, and gains layered three-part harmonies in the bridge. Electric piano, tremolo guitar, round bass, hand percussion, and intricate syncopated rim clicks should move from a sparse night call to a warm sunrise release.

```text
[Verse]
I leave the porch light on for the tide
Your old voicemail keeps time by my side
The harbor wires hum under the rain
I send your name through the salt again

[Chorus]
Meet me where the blue wires cross
Count every wave, forget the loss
If the signal breaks, sing through
The whole wide ocean points to you

[Bridge]
Tap on the table, two then three
Let the hidden pulse carry me
Chest to the clouds, we turn the key
Morning comes back in harmony
```

[Open prompt text](data/prompts/saltwater-switchboard.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#saltwater-switchboard)

### 2. Paper Kite Weather (en)

> Nimble chamber-pop with Brazilian samba percussion and soft electronic bass at 116 BPM. A bright female lead should move from conversational lower register to clear head voice, with breathy doubles and answering harmonies. Nylon guitar, marimba, brushed snare, pandeiro-style hand percussion, and small string swells should make each verse feel like a street parade turning into open sky.

```text
[Verse]
We drew a crooked map on a paper kite
Ran past the market into the light
The clouds were keeping secrets in a row
You said the wind would teach us where to go

[Chorus]
Fly, little paper, carry our names
Lift every worry above the trains
If the string goes loose, let the whole sky know
We are the weather, we are the glow

[Bridge]
Pa-pa, the footsteps answer back
Hands on the drum and a sunlit track
Turn that corner, let the colors start
A small kite pulls a larger heart
```

[Open prompt text](data/prompts/paper-kite-weather.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-kite-weather)

### 3. Ember Circuit (en)

> Industrial alt-pop fused with halftime grime and granular synth pulses at 88 BPM. Use a low male vocal with a dry chest-led verse, clipped rhythmic phrasing, then a strained airy falsetto that blooms over the chorus with distant octave harmonies. Distorted bass, prepared piano, metallic claps, and shifting tom patterns should make the arrangement feel like a machine learning to breathe.

```text
[Verse]
Red lights blink beneath the floor
I hear the city through the door
A borrowed spark inside my hand
Keeps drawing maps I never planned

[Chorus]
Turn the ember, start the circuit
Let the broken current work it
Every shadow has a sound
Every lost wire comes around

[Bridge]
Tick, tick, breathe, let the metal sway
Step by step, we make a way
Chest to air, then back to ground
Build the pulse from what we found
```

[Open prompt text](data/prompts/ember-circuit.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#ember-circuit)

### 4. Luz en la Cocina (es)

> Spanish neo-bolero blended with downtempo cumbia at 94 BPM. A warm female vocal begins almost spoken over nylon guitar, then rises into a rounded chest voice with soft breathy doubles and close harmony on the chorus. Use muted trumpet, upright bass, brushed caja, shakers, and detailed hand percussion. Let the groove move from a quiet kitchen at midnight to a gently dancing final chorus.

```text
[Verse]
La luz de la cocina no se apaga
Tu taza guarda el eco de la madrugada
En la ventana tiembla la ciudad
Y mi silencio aprende a respirar

[Chorus]
Baila la luz sobre la mesa
Sana despacio lo que pesa
Si el mundo llama, déjalo esperar
Quédate cerca, vuelve a cantar

[Bridge]
Palmas pequeñas, corazón
Paso a paso cambia la habitación
De pecho al aire, sin mirar atrás
La noche se convierte en claridad
```

[Open prompt text](data/prompts/luz-en-la-cocina.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#luz-en-la-cocina)

### 5. Chuva no Quintal (pt)

> Portuguese indie forró blended with mellow trip-hop at 100 BPM. A male lead should carry a grainy chest voice in the verses, flip into an airy falsetto on the last chorus, and gather warm call-and-response harmonies. Seven-string guitar, zabumba-like low drum, brushed kit, soft synth pad, and intricate shaker patterns should move from rain on a backyard roof to a hopeful, swaying ending.

```text
[Verse]
A chuva risca o telhado do quintal
Meu rádio guarda um verão desigual
Teu nome dança no copo de café
E a noite aprende a ficar de pé

[Chorus]
Vem, deixa a água levar
O peso que não soubemos falar
Se a rua apagar o chão
Eu acendo o passo no teu coração

[Bridge]
Tum-ta, bate a janela devagar
Tum-ta, há outro céu para encontrar
Do peito ao vento, deixa acontecer
A chuva cai para a gente renascer
```

[Open prompt text](data/prompts/chuva-no-quintal.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#chuva-no-quintal)

### 6. 風の窓 (ja)

> Japanese city-pop blended with folk minimalism at 108 BPM. A clear female Japanese vocal should begin soft and breathy, grow into a ringing chest voice in the chorus, then float into layered falsetto at the bridge. Electric piano, clean guitar, gentle analog bass, brushed drums, and intricate rim-click accents should widen from a small apartment to a dawn train platform.

```text
[Verse]
窓を少し開けたら風が来た
昨日の言葉をそっとさらった
机の上の冷めた青い茶
朝の気配を映していた

[Chorus]
風の窓から名前を呼ぶ
遠い街まで歌が届く
迷いも光に変わるころ
君と歩けば空は晴れる

[Bridge]
トン、トン、足音が揺れる
カン、カン、レールが歌う
胸から空へ、息をつないで
新しい朝を迎えに行こう
```

[Open prompt text](data/prompts/kaze-no-mado.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#kaze-no-mado)

### 7. 별빛의 틈 (ko)

> Korean alternative R&B fused with traditional jangdan-inspired hand percussion at 82 BPM. A female lead should use a husky low chest register in the verse, switch to a clear airy falsetto in the pre-chorus, and return with layered harmonies in the chorus. Rhodes, muted gayageum-like plucks, sub bass, rim shots, and interlocking claps should make the pulse feel intimate but intricate.

```text
[Verse]
창문 틈 별빛이 바닥에 번져
멈춘 시계 소리만 나를 불러
괜찮은 척 접어 둔 하루 끝에
네가 남긴 온기가 다시 켜져

[Chorus]
별빛의 틈으로 너를 불러
어둠 사이 마음을 열어
작은 박자도 길이 되어
우리의 밤은 빛을 데려와

[Bridge]
톡 톡, 손끝으로 문을 두드려
짝 짝, 숨은 박자를 깨워
가슴에서 하늘까지 이어
새벽의 이름을 함께 불러
```

[Open prompt text](data/prompts/byeolbit-teum.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#byeolbit-teum)

### 8. 小河亮 (zh)

> Mandarin indie folk blended with soft future garage at 92 BPM. Use a male Mandarin lead that starts in a grainy intimate chest voice, rises to an airy falsetto on the bridge, and returns with layered unison harmonies. Fingerpicked guitar, warm piano, plucked yangqin-like tones, rounded bass, brushed kick, and finely split hand percussion should flow from a village stream to a wide city morning.

```text
[Verse]
小河把月光藏进石头缝
我沿着旧桥寻找你的梦
风吹过屋檐留下的纸灯
每一盏都像你回头的眼神

[Chorus]
小河亮，照着我们走
把沉默唱成温柔的舟
就算远方换了颜色
你的名字仍在水面闪着

[Bridge]
滴答，脚步敲醒青石路
呼啦，云把天边慢慢铺
从心口飞到晨光里
我们带着春天继续
```

[Open prompt text](data/prompts/xiaohe-liang.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#xiaohe-liang)

## Prompt to song

### 1. Museum After Hours (en)

> Write a song about two night-shift museum guards who begin leaving tiny musical clues beside paintings and slowly fall in love without meeting in the same room. A conversational female lead sings the first verse, a low male lead answers in the second, and both join in close harmony for the chorus. Start with sparse upright piano and brushed snare, add pizzicato strings and handclaps after the first chorus, then let intricate spoken rhythmic vocals pass between the singers before a warm full-band final chorus.

[Open prompt text](data/prompts/museum-after-hours.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#museum-after-hours)

### 2. Tide Pool Postcard (pt)

> Create a Portuguese-language song about a child writing a postcard to a future self from a tide pool, describing small crabs, salt on their knees, and a promise to stay curious. Let a gentle female singer tell the verses in a low register, with a children’s-style group response in the chorus. Begin as acoustic guitar and soft frame drum, introduce marimba and accordion in the second verse, then widen into layered harmonies and quick call-and-response percussion before settling into a quiet guitar coda.

[Open prompt text](data/prompts/tide-pool-postcard.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#tide-pool-postcard)

### 3. Rooftop Weather Report (en)

> Make an English song about friends on an apartment roof inventing a weather report for their uncertain future. A raspy male vocalist delivers spoken-sung verses, moves from chest voice into airy falsetto on the chorus, and is joined by layered group harmonies. Use a clipped funk guitar and dry drums at first, bring in synth brass and syncopated hand percussion after each chorus, strip down to bass and rhythmic vocal syllables in the bridge, then return with a bright communal ending.

[Open prompt text](data/prompts/rooftop-weather-report.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#rooftop-weather-report)

### 4. Paper Crane Radio (ja)

> Write a Japanese song about a late-night radio host receiving a paper crane from a listener who has finally left a difficult town. A calm male singer narrates the verses, with a clear female harmony answering key lines. Open with electric piano, tape hiss, and brushed drums, add clean guitar and soft strings as the message unfolds, use layered rhythmic vocals during the bridge, and finish with the two voices singing over a slowly brightening chord.

[Open prompt text](data/prompts/paper-crane-radio.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#paper-crane-radio)

### 5. Market of Small Miracles (ko)

> Write a Korean song set in a dawn market where vendors trade small acts of kindness instead of money. Use a warm female lead with expressive chest voice, breathy lift into the pre-chorus, and stacked harmonies in the chorus. Start with gayageum-like plucks and a quiet kick, add jangdan-inspired hand percussion and bass as more vendors arrive, build a rhythmic vocal exchange in the bridge, and end with a lively blended groove that still leaves space around the voice.

[Open prompt text](data/prompts/market-of-small-miracles.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#market-of-small-miracles)

### 6. Map of Returning (zh)

> Create a Mandarin song about an exhausted traveler drawing a map from every place that offered them a meal. A male singer should sound close and weathered in the verses, then open into a bright high register in the chorus with layered harmony. Begin with solo piano and low strings, introduce acoustic guitar and brushed drums at the first chorus, let percussion and short rhythmic vocal phrases gather through the bridge, and resolve with a spacious final chorus that feels like arriving home.

[Open prompt text](data/prompts/map-of-returning.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#map-of-returning)

## Instrumental

### 1. Glasshouse Morning (instrumental)

> Instrumental only, no vocals. Blend microhouse, gamelan-inspired metallic percussion, and warm chamber strings at 118 BPM. Start with a single marimba-like pattern and soft kick, add interlocking bells and muted bass in uneven cycles, open into a wide string melody at the midpoint, then remove the kick for a floating glassy break before a precise, bright final groove.

[Open prompt text](data/prompts/glasshouse-morning.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#glasshouse-morning)

### 2. Dust Moth Procession (instrumental)

> Instrumental only, no vocals. Build a slow desert-noir piece at 76 BPM from baritone guitar harmonics, bowed metal, frame drum, and low analog drones. Let irregular hand percussion answer a three-note guitar figure, introduce a distant trumpet-like synth in the second half, and close by thinning every layer until only the pulse and a single resonant string remain.

[Open prompt text](data/prompts/dust-moth-procession.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#dust-moth-procession)

### 3. Subway Rain Code (instrumental)

> Instrumental only, no vocals. Fuse liquid drum and bass with prepared piano and rainstick textures at 170 BPM. Use intricate breakbeat edits, rolling sub bass, short piano code-like motifs, and glassy pads. Drop to a half-time tunnel section with only rim clicks and low piano, then rebuild through layered percussion into a clean, kinetic final minute.

[Open prompt text](data/prompts/subway-rain-code.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#subway-rain-code)

### 4. Lanterns over the Lake (instrumental)

> Instrumental only, no vocals. Compose an ambient neo-classical piece at 68 BPM with felt piano, breathy bamboo flute, bowed vibraphone, and soft cello harmonics. Let sparse piano notes leave wide silence, bring in flute answers and a slow three-beat hand drum pattern, swell into a luminous middle section, and return to the opening stillness with one unresolved high chord.

[Open prompt text](data/prompts/lanterns-over-lake.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#lanterns-over-lake)

### 5. Copper Monsoon (instrumental)

> Instrumental only, no vocals. Blend South Asian-inspired hand percussion, dub techno bass, and brass ensemble at 104 BPM. Begin with muted copper bell hits and a deep two-note bass, add layered tabla-like strokes and filtered horns in shifting cycles, cut to a percussion-only break, then bring the bass and brass back in a wide, rain-heavy final section.

[Open prompt text](data/prompts/copper-monsoon.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#copper-monsoon)

### 6. Night Garden Machines (instrumental)

> Instrumental only, no vocals. Make a playful electroacoustic track at 124 BPM from plucked kalimba, modular bleeps, brushed kick, and soft woodblock patterns. Let the kalimba carry a crooked melody while the percussion answers in nested rhythms, add a warm synth choir as texture without voices, pause for a tiny bell solo, and finish with all patterns locking into a gentle loop.

[Open prompt text](data/prompts/night-garden-machines.txt) · [Try it on Freebeat →](https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6#night-garden-machines)

All prompts and lyrics in this repository are original and credited to Freebeat.
