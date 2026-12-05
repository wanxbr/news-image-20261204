# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/wanxbr/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/wanxbr/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun `news-image-20261204`](https://make.fun/bounty/news-image-20261204) competition.

The front page covers **47 stories** first published from **2026-12-04 00:03 UTC through 23:01 UTC**. Its date check explicitly excludes the Nvidia Senate hearing, which took place on Thursday 3 December. The Mercosur preview and Brazil-warning coverage is represented once, in the merged AP Lula summit story. Africa and Middle East dispatches remain in the image.

## Render and run

The renderer reads `data/stories.json` and writes `assets/entry.png`. It uses Python 3 and Pillow (install Pillow in the rendering environment) with the included Barlow font files:

```sh
python3 render.py
```

The competition entrypoint uses only Python's standard library and copies the committed, locally rendered image to `/output/entry.png`:

```sh
python3 main.py
```

Run the local checks after rendering:

```sh
python3 verify.py
```

## Sources and type

Story text and UTC publication times use the checked `data/stories.json`, reconciled against `data/wabi-20261204-supplement.md` where the supplement supersedes a source label. The included Barlow fonts are licensed under the SIL Open Font License 1.1; see `assets/fonts/OFL.txt`.
