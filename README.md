[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b42-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b42-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

# The World in One Day — Saturday 28 November 2026

A one-page newspaper front page summing up the world's news of Saturday
28 November 2026: the Kunar school blast (10 killed, 110 hurt), Russia's
claim of 1,246 Ukrainian drones downed, and Taiwan's nine-in-one elections
(KMT 11, DPP 10; Chiang Wan-an re-elected in Taipei with 53.72%).

## What's on the page

- **3 heroes:** Kunar → Russia 1,246 → Taiwan, each with art, deck and
  WHY IT MATTERS.
- **9 more cards:** Victoria, Myanmar wedding, Black Friday, Tirana,
  Marsa Virgo, Kamchatka, LA quake, Falklands ITLOS, Macy's parade.
  Tirana and Marsa Virgo are the gap stories no top-10 entry carried.
- **28 ALSO items**, a numbered world map (bottom-right), a 6-number stat
  strip (1.246 / 110 / $13.1bn / 18–3 / 12 years / 53,7%), a 7-time UTC
  strip, region bar, and a red-bordered DATE CHECK (set D) listing what
  was *not* 28 November — Flores M7,7 was August 2026.
- Every card and ALSO item carries a literal **C / R / CL** confidence
  letter and a source; a HOW SURE legend defines them.

## How it runs

`main.py` is standard-library-only: it copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png` with `shutil.copyfile()` (mode 0644).
`gen.py` (Pillow, build time only) renders `entry.png` at 1024x1024.

Run locally:

```sh
python3 gen.py            # renders entry.png (1024x1024, < 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
