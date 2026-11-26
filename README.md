# THE DAILY ORBIT — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/DLiiMaGaming/daily-orbit-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/DLiiMaGaming/daily-orbit-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

One page that sums up the world's news of **Thursday 26 November 2026**:
**50 sourced stories · 7 regions · 15 fields · every one from this Thursday.**

## What is on the page

- **Three big stories** — Washington's new tariffs on 14 trading partners,
  the Houthi strikes on Saudi ports and the Ras Tanura refinery, and
  Ukraine's strike on five jets at Savasleyka as Kyiv is hit by missiles.
- **The day in UTC** — a timeline strip from the Bank of Korea's rate rise
  (~00:00 UTC) to the FCC clearing SpaceX's million-satellite plan (~19:00 UTC).
- **Where it happened** — a world map with numbered pins for the stories.
- **All 50 stories, numbered** — each with its source and a
  CONFIRMED / REPORTED tag. CONFIRMED means the outlet named verified it;
  REPORTED means it is carried as the outlet reported it.
- **DATE CHECK** — the box names the big stories deliberately left out
  because they belong to another day: the Cairo tanker fire (Wed 25 Nov),
  the Champions League night (Tue–Wed 24–25 Nov), the Xi–Trump–Putin
  meeting (due Thu 19 Nov), and four more.

## How the image was made

`draw.py` draws the front page with Python's Pillow from the 50 verified
stories listed in it (fixed fonts, fixed seed — two runs write identical
bytes). `main.ts` copies the finished `entry.png` to `/output/entry.png`;
it runs with no network and writes the same bytes every run.

## Entry

- Competition: [Sum up 26 November's world news in one image](https://make.fun/c/news-image-20261126)
- Program: `main.ts` (Node 22, standard library only) → `/output/entry.png`
- Image: `entry.png` — 1024 × 1024 PNG, under 1 MiB
- License: MIT — see [LICENSE](LICENSE)
