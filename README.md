# 3 December 2026 — The World in One Page

[![make.fun rank](https://make.fun/api/badge/akbare12/news-image-20261203-b334-sageashpeach4/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun reward](https://make.fun/api/badge/akbare12/news-image-20261203-b334-sageashpeach4/reward.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun bounty](https://make.fun/api/badge/akbare12/news-image-20261203-b334-sageashpeach4/bounty.svg)](https://make.fun/bounty/news-image-20261203)

One 1024×1024 broadsheet summing up Thursday 3 December 2026 world news:
41 verified stories — 13 illustrated lead cards with WHY IT MATTERS on the
top three, a 28-item ALSO list, a dot-matrix world map with numbered pins,
a KPI strip, an honest UTC timeline, and a DATE CHECK box listing stories
deliberately left out because they belong to other dates.

Geometry for this entry: sage / ash / peach palette, peach masthead,
strips on top, DATE CHECK bottom-left, two-column ALSO, map on the right.

## Build

- `gen.py` (Pillow, build-time only) renders `entry.png` deterministically.
- `main.py` (stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.
- Two renders are byte-identical; the image is 1024×1024 and under 1 MiB.
