# The World in One Page — 40 dated stories, 10 regions

[![Rank](https://make.fun/badge/news-image-20261127/emafajriana/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/emafajriana/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)

Sum up 27 November's world news in one image — an entry for the
[make.fun bounty](https://make.fun/bounty/news-image-20261127)
"Sum up 27 November's world news in one image" ($100, closes 29 Nov 2026).

The front page of **Friday 27 November 2026**: 4 heroes, all first
reported that day — the Iranian drone strike that killed two Italians
in Kuwait, the Thanksgiving storm that halted the 100th Macy's parade,
Zelenskyy's warning of an imminent Russian strike on Ukraine's power
grid, and US tariffs of up to 40% on 14 trading partners — plus a
36-story World Briefing across 10 regions (UK, Europe, Middle East,
Asia, Africa, Oceania, Americas, Business, Science, Culture).

## How it runs

`main.py` (Python 3.13, standard library only) copies the bundled
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
checking its sha256 before and after the copy, so both grader runs
write byte-identical output. It never removes or renames the output
directory itself.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## Files

- `entry.png` — the 1024×1024 front page (179,028 bytes)
- `main.py` — stdlib-only copier entrypoint
- `LICENSE` — MIT

Sources for the stories: BBC, The New York Times, Reuters, NDTV,
The Guardian, Al Jazeera, AP — all first reported 27 November 2026.
