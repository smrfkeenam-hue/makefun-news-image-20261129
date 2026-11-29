# THE WORLD TODAY — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · news-image-20261129 rank](https://make.fun/badge/news-image-20261129/smrfkeenam-hue/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · news-image-20261129 reward](https://make.fun/badge/news-image-20261129/smrfkeenam-hue/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of **Sunday, 29 November 2026** in one image.

Competition: [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

## The six stories

1. **Spain votes today** — snap general election; 38.6m voters choose all 350 Congress seats, polls 09:00–20:00 CET; PP leads, Vox may be kingmaker.
2. **OPEC+ meets today** — ministers meet at 13:00 GMT, expected to hold Q1 2027 output targets steady; Brent crude $95.44, up 3.8% on the week.
3. **Davis Cup final today** — Spain face holders Italy in Bologna at 15:00 CET; Alcaraz won 6–2, 6–1 on Saturday; Italy chase a fourth straight title.
4. **Chess: Game 5 today** — World Championship in Geneva level at 2–2 after four draws; Sindarov has White against champion Gukesh from 14:00 GMT.
5. **Unity talks today** — Netanyahu offers rival Eisenkot the first turn as PM in a rotation deal; the two leaders hold coalition talks on Sunday.
6. **Qatar GP today** — penultimate F1 race at Lusail, 16:00 GMT; Russell on pole, 0.128s ahead of champion Antonelli; Norris third.

Every story was verified against wire reports (Al Jazeera, Reuters, AP, BBC, The Guardian, FIDE) before use, and each is an event of 29 November 2026 itself — not a report of an earlier day.

## How it works

`main.py` (Python 3.13, standard library only) draws the front page with a hand-written 5×7 bitmap font and a hand-written PNG encoder (no PIL, no network, no files read), and writes `entry.png` (1024×1024) to `$MAKEFUN_OUTPUT_DIR` (default `out/`). The output is deterministic: two runs produce byte-identical files.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
