# The World Today — Thursday, December 3, 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zws0a929/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/zws0a929/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page summing up the world's news of
**Thursday, December 3, 2026** — drawn with Pillow, no downloaded assets.

[Enter the bounty on make.fun](https://make.fun/bounty/news-image-20261203)

## What's on the page

- **Lead story:** Kim Jong Un ends his state visit to China and heads home
  by special train, after talks with Xi Jinping in Beijing.
- **United States:** the Senate unanimously passes the Epstein Files
  Transparency Act II, sending it to President Trump to sign.
- **India:** the upper house votes today on the delimitation bill, which
  would raise the Lok Sabha ceiling to 850 seats and reserve a third of
  them for women.
- **United States:** the toll of the California storm — record rain in
  Thousand Oaks, a man missing and presumed dead, dozens rescued.
- **Peru:** after a candidate is shot, election authorities issue
  bulletproof vests to presidential hopefuls.
- **Papua New Guinea:** parliament rejects the Bougainville independence
  proposal.
- **Chess:** Game 8 of the World Championship opens in Geneva, Gukesh
  with White against Sindarov, who leads 4.5–2.5.
- **In brief:** Haiti's new public hospital, U.S. military aid to Syria,
  the UN report on the Lebanon conflict, Estonia closing its land
  crossings with Russia, Brent crude above $96, Schumer re-elected
  Senate Democratic leader, and Eisenkot close to forming a government
  in Israel.

## How it works

- `draw_frontpage.py` — draws `entry.png` (1024×1024 PNG) with Pillow
  and the bundled DejaVu fonts. Nothing is fetched from the network.
- `main.py` — the entry program. It validates `entry.png` (PNG signature,
  per-chunk CRC-32, IHDR 1024×1024, a single trailing IEND chunk) and
  copies it to `/output/entry.png` with mode 0644. Standard library only.

## Run it

```sh
python3 draw_frontpage.py   # build entry.png
python3 main.py             # validate and write /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
