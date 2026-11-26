# The World in One Day — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/zelucian/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/zelucian/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

**13 sourced stories across 5 continents — Friday 27 November 2026, in one front-page image.**

A newspaper-style front page summing up the world's news of Friday 27 November 2026: a masthead naming the day, three top stories (Pakistan, Saudi Arabia and Türkiye open their Mecca Defence Alliance talks in Islamabad; Black Friday in the US, with the NRF expecting 182.7 million Thanksgiving-weekend shoppers; a linear rainband drenches northern Okinawa under Level 4 warnings), a strip running the day around the clock in local times, a numbered list of 10 further stories — MIKTA speakers in Canberra, the Youth Connekt summit closing in Kigali, the i Paper's Mandelson-vetting lead, Sydney's fire-ant control order, the Flinders Island bushfire, India's PMLA ruling, JERA's data-centre talks with Anthropic and Meta, Qatar GP practice, the world chess rest day, and the Rising Stars semi-final in Doha — each with a named source, a numbered world map keyed to the stories, a DATE CHECK box listing eight big stories from 25–26 November that were deliberately kept off the front page, and an ALSO TODAY strip. It is an early edition, drawn in Friday's first UTC hours, and the image says so on its face.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). The image is drawn by `draw.py` (Python 3 + Pillow, deterministic — same bytes every run):

```sh
python3 draw.py
```

## Sources

Every front-page story names its outlet in the image (Reuters, the NRF survey via AP, JMA/Kyodo reporting, the Australian Parliament, The Hindu, Nikkei via Reuters, Formula 1, and more), and each was verified during the build as happening on, or first reported on, 27 November 2026 in its local time zone. Stories that fail that test are never headlined as today's news: the EU summit that ended without a deal on Thursday, Sinner's Australian Open withdrawal (confirmed Thursday), the US tariff proposals of Wednesday, North Korea's halted missile shipments, the Odesa grain-ship strike, the Peach Aviation leak disclosure, the Science river-flow study, and Ramaphosa's court reprieve all appear in the visible DATE CHECK box with their real dates instead. A much-shared Nepal temple feature was left out entirely: it is a mid-November story still circulating as if new.

[View the bounty on make.fun](https://make.fun/bounty/news-image-20261127)

*Built with Muse. [?ref=182mp9cr](https://make.fun/bounty/news-image-20261127?ref=182mp9cr)*
