"""Small local gate for story dates, count, image dimensions, size, and text encoding."""

import json
from pathlib import Path
from PIL import Image


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "stories.json"
IMAGE = ROOT / "assets" / "entry.png"
MAX_BYTES = 1_048_576


def main():
    edition = json.loads(DATA.read_text(encoding="utf-8"))
    stories = edition["stories"]
    assert len(stories) == edition["edition"]["count"] == 47, "story count must be 47"
    times = [story["published_utc"] for story in stories]
    assert all(value.startswith("2026-12-04T") for value in times), "all stories must be dated 4 Dec UTC"
    assert min(times) == "2026-12-04T00:03:50Z", "UTC window starts at 00:03"
    assert max(times) == "2026-12-04T23:01:05Z", "UTC window ends at 23:01"
    assert all(story["source_name"] and story["headline_short"] for story in stories)

    size = IMAGE.stat().st_size
    assert size <= MAX_BYTES, f"PNG exceeds 1 MiB: {size} bytes"
    with Image.open(IMAGE) as image:
        assert image.format == "PNG", "entry must be PNG"
        assert image.size == (1024, 1024), f"unexpected image size: {image.size}"
        image.verify()

    visible_copy = "\n".join(
        [story["headline_short"] + " " + story["source_name"] for story in stories]
        + [edition["edition"]["date_check"], (ROOT / "render.py").read_text(encoding="utf-8")]
    )
    suspicious_text = ("\ufffd", "Ã", "Â", "â€", "ðŸ")
    assert not any(marker in visible_copy for marker in suspicious_text), "obvious mojibake in visible copy"
    print(f"PASS: {len(stories)} stories; UTC 00:03:50–23:01:05; 1024x1024 PNG; {size:,} bytes; no obvious mojibake")


if __name__ == "__main__":
    main()
