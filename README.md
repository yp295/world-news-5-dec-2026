# The World in One Day — Saturday 5 December 2026

One image summing up the world's news of Saturday 5 December 2026: the
Fort Hood firing-squad execution, Russia's strikes on Ukraine, the Houthi
attacks, the Fujairah tanker strikes, the Reko Diq hostage killings, the
Gambia election, and 39 more verified stories — 45 in all.

The program (`main.py`, Python 3.13, standard library only) copies the
bundled `news.png` byte-for-byte to `/output/entry.png`. It runs twice with
identical output: no network, no randomness, no clock reads.

## How the image was built

Every story was verified against its original reporting (AP, Reuters, CNN,
WSJ, AFP, BBC and others) with the rule: date of the EVENT, not date of the
article. Stories about 4 December events that were merely reported on
5 December were excluded — the image names the biggest trap in its DATE
CHECK box (the Fujian tunnel fire, 26 killed, began 23:50 Fri 4 Dec).
Unverified claims are labelled [CLAIM], never presented as fact.

The image is drawn in vector style with Pillow: a lead-dominant broadsheet
with a Fort Hood scene, an hour-by-hour timeline of the day, the day in
numbers, 12 story cards, a 45-story index, and the DATE CHECK.

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/yp295/world-news-5-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/yp295/world-news-5-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
