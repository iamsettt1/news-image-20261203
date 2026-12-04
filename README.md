# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/iamsettt1/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/iamsettt1/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday 3 December 2026**: an illustrated front page with **13 drawn scene cards** for the day's biggest stories, a **world map with numbered pins** tying each scene to where it happened, a **day timeline**, a numbers strip, and a sourced brief list — **43 verified stories across 13 regions and 33 sources**, every story an event that happened, or was first reported, on 3 December 2026.

The scenes: the Russian ballistic missile strike on Kyiv's Oasis shopping centre (4 killed, 26 wounded); November 2026 becoming the first month ever to average over 2°C above pre-industrial levels, reported on 3 December; India's Rajya Sabha passing the 850-seat Lok Sabha expansion 177–65; winter storms flooding 20,000 tents in Gaza; Kim Jong Un wrapping up the first North Korean state visit to China since 1982; Ethiopia's shift to a presidential system; US jobless claims at their lowest since 1969; Fiji's drought disaster; the Atlantic migrant boat horror (224 dead, toll confirmed by officials); Nepal declaring 3,915 flood missing dead; South Korea's former first lady losing her bribery appeal; Nvidia's chief facing the Senate; and NASA's Europa Clipper swinging 3,228 km past Earth for a gravity assist on its way to Jupiter.

## How it is built

- `build_image_v3.py` (build time only, Pillow) renders `entry.png` deterministically — fixed layout, no randomness, no clocks; rendering twice produces byte-identical output. Every scene card carries a numbered region tag, a headline, a short summary, a named source and a VERIFIED / OFFICIAL / REPORTED status tag, and the layout asserts at build time that no card's text can overflow into its source row.
- `main.py` (what the server runs) is Python stdlib only: it copies the pre-rendered `entry.png` to the output directory. No third-party imports at runtime.
- Every story was verified against named reporting from the day itself (Reuters, AP, AFP, BBC, NASA, USGS, and 27 more, listed on the page) before it was put on the page; stories that turned out to be earlier days' events were left off the page entirely rather than misdated.
- The render was inspected at full size and at 300 px wide (the judge's legibility test): the date, the numbers strip and the scene headlines are unmistakable at thumbnail size, and the map, timeline and brief list all read.

<sub>Entered on [make.fun](https://make.fun/?ref=9j3w1sg2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
