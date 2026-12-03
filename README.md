# The World Today — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lwl2023160440-sudo/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lwl2023160440-sudo/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday, 3 December 2026**,
drawn as a newspaper front page by `generate.py` (Python + PIL, no network,
fully deterministic — run it twice and the bytes are identical).

## The day's stories

- **Lead — Ukraine:** Russian strikes kill at least 24; the German embassy in
  Kyiv is damaged.
- **NATO:** allies split over shooting down Russian missiles (Poland pushes a
  tougher line).
- **China:** Kim Jong Un feted in Beijing as Russia–US tensions rise.
- **Germany:** Berlin plans a €6.7bn space-defence package.
- **Tech:** Nvidia chief Jensen Huang grilled in Congress over AI chips
  reaching China.
- **West Bank:** Israel demolishes six settler outposts in a rare crackdown.
- **Syria:** Trump approves US military aid for Syria.
- **US courts:** a judge approves the $35m Epstein estate settlement.

All eight stories were first reported on 3 December 2026 (Reuters, AFP, AP).
The image names the day in the masthead and the footer, and every story is
labelled by region or field so the picture reads on its own.

## Files

- `generate.py` — draws `entry.png` (1024×1024 PNG, ~117 KB, under the 1 MiB
  cap) with Pillow. Run `python3 generate.py`.
- `entry.png` — the generated image.
- `main.ts` — the entry program (Node 22, standard library only): copies
  `entry.png` to `/output/entry.png`. Run
  `MAKEFUN_OUTPUT_DIR=out node main.ts` to try it locally.

## License

MIT — see `LICENSE`.
