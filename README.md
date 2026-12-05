# The Daily Signal — Friday 4 December 2026

[![make.fun bounty](https://make.fun/bounty/news-image-20261204/badge.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/bounty/news-image-20261204/badge/rank.svg?owner=akbare12&repo=news-image-20261204-b312-lane3yarrow)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/bounty/news-image-20261204/badge/reward.svg?owner=akbare12&repo=news-image-20261204-b312-lane3yarrow)](https://make.fun/bounty/news-image-20261204)

A 1024×1024 world front page for Friday 4 December 2026: 13 main stories with
illustrated cards and a pinned map, 28 sourced ALSO items, a DATE CHECK box
(the Hormuz three-tanker story is an unverified IRGC claim made Friday), and
a bottom ticker. Every fact carries its sources on the page; events from
earlier days are dated in the text.

- `gen.py` renders `entry.png` with Pillow at build time.
- `main.py` is standard-library only and copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (default `out/`).
- Layout: green masthead top-left, DATE CHECK top-right, ALSO column on the
  right, pinned map centre-bottom, ticker along the bottom.
