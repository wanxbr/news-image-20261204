"""Draw an offline, two-tier front page from the supplied Wabi story file."""

from functools import lru_cache
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
SIZE = 1024
PAPER = "#F6F0E4"
INK = "#152B31"
MUTED = "#455855"
RULE = "#CFC9BB"
RED = "#A93428"
SAND = "#F8DB93"
CREAM = "#FFF9EA"
CONDENSED = "BarlowCondensed-Bold"
HEAVY = "BarlowCondensed-Black"

# The supplement takes precedence for outlet labels. These three short headlines
# also resolve misleading or extraneous detail from the earlier copy.
SOURCE_UPDATES = {19: "AP", 30: "Reuters", 31: "Reuters", 42: "Middle East Eye"}
HEADLINE_UPDATES = {
    18: "China–ASEAN pact shifts focus to shared standards",
    19: "John Bolton gets six months for illegally retaining secrets",
    37: "Gaza hospitals run short of oxygen as fuel shortages worsen",
}
LEADS = (
    (1, "MIDDLE EAST", ("Gaza force", "plans deployment"),
     "Commander says up to 500 personnel within 60 days.", "#843D31", "gaza"),
    (31, "MARKETS", ("AI fears hit", "Wall Street"),
     "Nasdaq falls 2.37%; Nvidia drops 7.8%.", "#203E48", "markets"),
    (36, "EUROPE", ("EU sends €1.79bn", "to Ukraine"),
     "Defence funds cover drones, ammunition and air defence.", "#2E526A", "eu"),
    (15, "ASIA", ("Papua riots kill", "at least 62"),
     "Indonesian police report more than 11,000 evacuated.", "#725129", "papua"),
    (43, "LATIN AMERICA", ("Lula breaks with", "Mercosur rule"),
     "Brazil will negotiate trade deals on its own, Lula says.", "#326057", "trade"),
    (45, "AFRICA", ("Abiy defends", "Ethiopian reform"),
     "Constitutional change paves his way to the presidency.", "#62455E", "ethiopia"),
)


@lru_cache(maxsize=None)
def font(name, size):
    return ImageFont.truetype(ASSETS / "fonts" / f"{name}.ttf", size)


def load_stories():
    edition = json.loads((ROOT / "data" / "stories.json").read_text(encoding="utf-8"))
    stories = sorted(edition["stories"], key=lambda story: story["published_utc"])
    for story in stories:
        key = story["id"]
        story["display_source"] = SOURCE_UPDATES.get(key, story["source_name"])
        story["display_headline"] = HEADLINE_UPDATES.get(key, story["headline_short"])
    return stories


def source_line(story):
    return f"{story['display_source']}  ·  {story['published_utc'][11:19]}"


def wrap(draw, text, face, width):
    lines = []
    line = ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if line and draw.textlength(candidate, font=face) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    return lines


def text(draw, x, y, value, face, size, color=INK):
    draw.text((x, y), value, font=font(face, size), fill=color, anchor="lt")


def illustration(draw, x, y, kind):
    """Draw spot art in a 71px square; the graphic marks are symbolic."""
    def line(points, color=SAND, width=2):
        draw.line([(x + px, y + py) for px, py in points], fill=color, width=width, joint="curve")

    def ellipse(left, top, right, bottom, *, fill=None, outline=None, width=1):
        draw.ellipse((x + left, y + top, x + right, y + bottom), fill=fill,
                     outline=outline, width=width)

    def polygon(points, color=SAND):
        draw.polygon([(x + px, y + py) for px, py in points], fill=color)

    if kind == "gaza":
        for top, right in ((12, 59), (26, 46), (40, 35)):
            line([(6, top), (right, top)], CREAM)
            ellipse(right - 3, top - 3, right + 3, top + 3, fill=SAND)
        text(draw, x + 7, y + 46, "500", HEAVY, 24, SAND)
    elif kind == "markets":
        for row in (14, 30, 46, 62):
            line([(4, row), (68, row)], "#657F81", 1)
        line([(5, 14), (18, 30), (26, 24), (38, 42), (47, 38), (62, 57)], SAND, 4)
        polygon([(65, 63), (63, 48), (52, 60)])
    elif kind == "eu":
        ellipse(9, 8, 63, 62, outline=SAND, width=2)
        text(draw, x + 23, y + 19, "€", HEAVY, 36, SAND)
        for px, py in ((9, 35), (62, 35), (36, 8), (36, 62)):
            ellipse(px - 3, py - 3, px + 3, py + 3, fill=CREAM)
    elif kind == "papua":
        for px, py in ((12, 20), (35, 14), (58, 20)):
            ellipse(px - 4, py - 4, px + 4, py + 4, fill=SAND)
            line([(px, py + 7), (px, py + 23)], CREAM, 3)
            line([(px - 6, py + 16), (px, py + 9), (px + 6, py + 16)], CREAM)
        line([(5, 59), (62, 59), (55, 53)], SAND, 2)
        line([(62, 59), (55, 65)], SAND, 2)
    elif kind == "trade":
        line([(7, 37), (30, 37), (50, 16), (65, 16)], CREAM, 3)
        line([(30, 37), (50, 57), (65, 57)], SAND, 3)
        polygon([(69, 16), (60, 10), (60, 22)], CREAM)
        polygon([(69, 57), (60, 51), (60, 63)])
        ellipse(25, 32, 35, 42, fill=SAND)
    else:
        line([(16, 8), (46, 8), (58, 20), (58, 63), (16, 63), (16, 8)], SAND)
        line([(46, 8), (46, 20), (58, 20)], SAND)
        for row, right in ((29, 49), (37, 49), (45, 37)):
            line([(24, row), (right, row)], CREAM)
        ellipse(42, 43, 53, 54, fill=SAND)


def draw_masthead(draw):
    draw.rectangle((0, 0, SIZE, 7), fill=RED)
    text(draw, 28, 21, "THE WORLD DESK", HEAVY, 23)
    draw.text((996, 23), "47 STORIES  /  8 REGIONS", font=font(CONDENSED, 17),
              fill=MUTED, anchor="rt")
    text(draw, 27, 48, "FRIDAY 4 DECEMBER 2026", HEAVY, 66)
    draw.rectangle((28, 111, 996, 138), fill=INK)
    text(draw, 39, 117, "DATE CHECK", HEAVY, 16, SAND)
    text(draw, 144, 118, "00:03–23:01 UTC ON 4 DEC  /  NVIDIA’S THU 3 DEC SENATE HEARING EXCLUDED",
         CONDENSED, 14, CREAM)


def draw_lead(draw, lead, story, x, y):
    _, region, title, deck, color, art = lead
    draw.rectangle((x, y, x + 312, y + 153), fill=color)
    text(draw, x + 13, y + 11, region, CONDENSED, 14, SAND)
    for index, line in enumerate(title):
        text(draw, x + 13, y + 31 + 29 * index, line, HEAVY, 31, CREAM)
        if draw.textlength(line, font=font(HEAVY, 31)) > 213:
            raise ValueError(f"Lead overlaps illustration: {line}")
    illustration(draw, x + 230, y + 22, art)
    for index, line in enumerate(wrap(draw, deck, font("Barlow-Medium", 13), 272)):
        text(draw, x + 13, y + 96 + 14 * index, line, "Barlow-Medium", 13, CREAM)
    text(draw, x + 13, y + 134, source_line(story) + " UTC", CONDENSED, 12, SAND)


def draw_index(draw, stories):
    text(draw, 28, 475, "MORE FROM THE WORLD DESK", HEAVY, 27)
    draw.text((996, 483), "41 MORE DISPATCHES  /  FIRST PUBLISHED IN UTC", font=font(CONDENSED, 15),
              fill=MUTED, anchor="rt")
    draw.line((28, 505, 996, 505), fill=INK, width=2)
    column_sizes = (11, 10, 10, 10)
    cursor = 0
    ordinal = {story["id"]: index + 1 for index, story in enumerate(load_stories())}
    end = 982
    for column, count in enumerate(column_sizes):
        x = 28 + column * 244
        items = stories[cursor:cursor + count]
        titles = [wrap(draw, story["display_headline"], font(CONDENSED, 14), 208) for story in items]
        heights = [13 * len(lines) + 16 for lines in titles]
        gap = (end - 515 - sum(heights)) / count
        if gap < 0 or len(items) != count:
            raise ValueError(f"Dispatch column {column + 1} does not fit")
        if column:
            draw.line((x - 6, 515, x - 6, end), fill=RULE)
        y = 515.0
        for index, (story, lines, height) in enumerate(zip(items, titles, heights)):
            top = round(y)
            text(draw, x, top + 1, f"{ordinal[story['id']]:02}", CONDENSED, 12, RED)
            for line_index, line in enumerate(lines):
                text(draw, x + 21, top + line_index * 13, line, CONDENSED, 14)
            text(draw, x + 21, top + len(lines) * 13 + 2, source_line(story), "Barlow-Medium", 10, MUTED)
            y += height + gap
        cursor += count
    if cursor != len(stories):
        raise ValueError("Some dispatches were not drawn")


def main():
    stories = load_stories()
    if len(stories) != 47 or len({story['id'] for story in stories}) != 47:
        raise ValueError("Expected 47 unique checked stories")
    by_id = {story["id"]: story for story in stories}
    image = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    for index, lead in enumerate(LEADS):
        draw_lead(draw, lead, by_id[lead[0]], 28 + 328 * (index % 3), 148 + 160 * (index // 3))
    lead_ids = {lead[0] for lead in LEADS}
    draw_index(draw, [story for story in stories if story["id"] not in lead_ids])
    draw.rectangle((0, 991, SIZE, SIZE), fill=INK)
    text(draw, 28, 1001, "WABI NEWS DIGEST   /   4 DECEMBER 2026 UTC", CONDENSED, 14, CREAM)
    draw.text((996, 1001), "MERCOSUR COVERAGE COUNTED ONCE", font=font(CONDENSED, 14),
              fill=CREAM, anchor="rt")
    image.save(ASSETS / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
