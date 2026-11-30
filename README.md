[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/irawanjong-commits/the-world-in-one-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/irawanjong-commits/the-world-in-one-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Image — Sunday 29 November 2026

An entry for the [make.fun](https://make.fun/bounty/news-image-20261129) bounty
"Sum up 29 November's world news in one image" (news-image-20261129).

The image is an election-night newspaper front page: Spain turns right —
PP 134 / PSOE 117 / VOX 51 seats with the majority line at 176 (PP+VOX = 185),
Sánchez concedes — alongside OPEC+ postponing its 2027 quotas, the Saudi-led
coalition destroying Houthi missiles, Ukraine war briefs, the Kamchatka 6.7
earthquake, and Wall Street's best week since April 2025.

## Run

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024) to the output path:

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw.py` is the deterministic generator that produced `entry.png`
(byte-identical across runs).

## License

MIT
