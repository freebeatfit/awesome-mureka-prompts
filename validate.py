import json
import re
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).parent.resolve()
base_url = "https://freebeat.ai/music-generator/mureka-9-6?utm_source=github&utm_medium=awesome_repo&utm_campaign=mureka_9_6"
expected_keys = {
    "slug", "title", "mode", "style", "lyrics", "language", "vocal_gender",
    "suggested_duration_sec", "preview", "model", "prompt_file", "creator", "try_url",
}
expected_languages = {"en", "es", "pt", "ja", "ko", "zh", "instrumental"}

prompts = json.loads((root / "data/prompts.json").read_text(encoding="utf-8"))
readme = (root / "README.md").read_text(encoding="utf-8")
seen = set()

assert isinstance(prompts, list) and len(prompts) == 20, "Expected exactly 20 prompt entries."
mode_counts = {mode: 0 for mode in ("lyrics2song", "prompt2song", "instrumental")}
for entry in prompts:
    assert set(entry) == expected_keys, f"Unexpected JSON keys for {entry.get('slug')}"
    slug = entry["slug"]
    assert isinstance(slug, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) and slug not in seen, f"Invalid, duplicate, or empty slug: {slug}"
    seen.add(slug)
    assert isinstance(entry["title"], str) and entry["title"].strip(), slug
    mode = entry["mode"]
    assert mode in mode_counts, f"Invalid mode for {slug}: {mode}"
    mode_counts[mode] += 1
    style = entry["style"]
    assert isinstance(style, str) and style.strip(), slug
    assert isinstance(entry["language"], str) and entry["language"] in expected_languages, slug
    preview = entry["preview"]
    assert (preview is None) == (entry["model"] is None), f"Preview and model go together: {slug}"
    if preview is not None:
        assert entry["model"] == "Mureka V9.6", f"Preview must be made on Mureka V9.6: {slug}"
        assert preview.startswith("https://fb-video-n3.freebeat.ai/") and preview.endswith(".mp3"), f"Invalid preview: {slug}"
        assert f"]({preview})" in readme, f"Preview not linked in README.md: {slug}"
    assert entry["creator"] == "Freebeat", slug

    lyrics = entry["lyrics"]
    if mode == "lyrics2song":
        assert isinstance(lyrics, str) and lyrics.strip(), f"Missing lyrics: {slug}"
        assert len(style) <= 1024, f"Style exceeds 1,024 characters: {slug}"
        assert len(lyrics) <= 5000, f"Lyrics exceed 5,000 characters: {slug}"
        assert entry["vocal_gender"] in ("female", "male"), f"Invalid vocal gender: {slug}"
        assert all(tag in lyrics for tag in ("[Verse", "[Chorus", "[Bridge")), f"Missing lyric section tag: {slug}"
        sung_lines = [line for line in lyrics.splitlines() if line.strip() and not line.lstrip().startswith("[")]
        assert 8 <= len(sung_lines) <= 20, f"Lyrics need 8-20 sung lines: {slug} has {len(sung_lines)}"
        expected_text = style + "\n\n" + lyrics + "\n"
    elif mode == "prompt2song":
        assert lyrics is None, f"Prompt-to-song lyrics must be null: {slug}"
        assert entry["vocal_gender"] is None, f"Vocal gender is only for lyrics2song: {slug}"
        assert len(style) <= 2000, f"Description exceeds 2,000 characters: {slug}"
        expected_text = style + "\n"
    else:
        assert lyrics is None, f"Instrumental lyrics must be null: {slug}"
        assert entry["vocal_gender"] is None, f"Vocal gender is only for lyrics2song: {slug}"
        assert len(style) <= 1024, f"Instrumental prompt exceeds 1,024 characters: {slug}"
        assert "no vocals" in style.lower(), f"Instrumental prompt must say no vocals: {slug}"
        expected_text = style + "\n"

    duration = entry["suggested_duration_sec"]
    assert duration is None or (isinstance(duration, int) and not isinstance(duration, bool) and 120 <= duration <= 300), f"Invalid duration: {slug}"

    prompt_rel = entry["prompt_file"]
    assert prompt_rel == f"data/prompts/{slug}.txt", f"Prompt file does not match slug: {slug}"
    prompt_file = (root / prompt_rel).resolve()
    assert prompt_file.is_relative_to(root) and prompt_file.is_file(), f"Missing prompt file: {prompt_rel}"
    assert prompt_file.read_text(encoding="utf-8") == expected_text, f"Prompt text does not match JSON: {slug}"
    assert f"]({prompt_rel})" in readme, f"Prompt file not linked in README.md: {prompt_rel}"
    assert style in readme, f"Full style/description missing in README.md: {slug}"
    if lyrics is not None:
        assert lyrics in readme, f"Full lyrics missing in README.md: {slug}"

    assert entry["try_url"] == f"{base_url}#{slug}", f"Try URL mismatch: {slug}"
    parsed = urlsplit(entry["try_url"])
    assert parsed.scheme == "https" and parsed.netloc == "freebeat.ai" and parsed.fragment == slug, slug
    assert entry["try_url"] in readme, f"Try URL not linked in README.md: {slug}"

assert mode_counts == {"lyrics2song": 8, "prompt2song": 6, "instrumental": 6}, mode_counts
prompt_dir = root / "data/prompts"
actual_slugs = {p.stem for p in prompt_dir.glob("*.txt")}
assert actual_slugs == seen, f"Prompt files do not match slugs: {sorted(actual_slugs ^ seen)}"
for doc in ("README.zh-CN.md", "README.zh-TW.md", "README.ja.md", "README.ko.md", "SKILL.md", "LICENSE", ".github/workflows/daily.yml"):
    doc_file = root / doc
    assert doc_file.is_file() and doc_file.stat().st_size > 0, doc

print(f"Verified {len(prompts)} prompt entries: 8 lyrics2song, 6 prompt2song, 6 instrumental.")
print("Verified 20 prompt files, limits, exact text, links, and previews.")
