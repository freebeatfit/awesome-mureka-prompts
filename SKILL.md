---
name: mureka-prompts
description: Pick and adapt Mureka V9.6 prompts for lyrics-to-song, prompt-to-song, and instrumental generation within the documented limits.
---

# Mureka prompts

Copy this repository into `~/.claude/skills/mureka-prompts` for Claude Code or `~/.agents/skills/mureka-prompts` for Codex. Keep `data/` beside this file.

1. Pick a matching entry in [data/prompts.json](data/prompts.json), then read its `prompt_file` under `data/prompts/`.
2. Choose one mode. For `lyrics2song`, keep original lyrics with `[Verse]`, `[Chorus]`, and `[Bridge]` tags. Set `vocal_gender` only when it is `female` or `male`.
3. Keep lyrics at or below 5,000 characters and the style prompt at or below 1,024 characters. For `prompt2song`, write only a song description at or below 2,000 characters. For `instrumental`, write only a no-vocals prompt at or below 1,024 characters.
4. Adapt the musical idea by naming the singer, vocal movement, arrangement changes, percussion, and blended or niche genre details. Do not use real artist, band, song, or brand names.
5. Set an optional target duration from 120 to 300 seconds. Leave it out when automatic length is better. Do not combine it with vocal, reference, or melody inputs.
6. Return the adapted prompt and its `try_url` from the entry.
