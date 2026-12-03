# world-today-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/bintangputra777/world-today-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/bintangputra777/world-today-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper that sums up the world's news of Thursday, 3 December 2026 in a single image: Kim Jong Un and Xi Jinping sealing closer China–North Korea ties in Beijing, Russian strikes killing at least 24 people across Ukraine, over 100 migrants feared dead off Mauritania's coast, a second Epstein files bill landing on President Trump's desk, and the United States clearing Syria to receive military aid.

Built for make.fun's ["Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203) bounty ($100 in USDC).

Try make.fun yourself: https://make.fun/?ref=gr3weejb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203

## How it runs

The image is pre-rendered by `scripts/render.py` (Python + Pillow) and shipped as `assets/entry.png`. The entrypoint `main.ts` (Node 22, no network) copies that image to the output directory and verifies its SHA-256 matches the original, so both grader runs write identical bytes.

```sh
python3 scripts/render.py   # re-render assets/entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `main.ts` — entrypoint: copies `assets/entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and verifies its SHA-256.
- `assets/entry.png` — the rendered front page, 1024×1024 PNG.
- `scripts/render.py` — draws the newspaper page (masthead, five stories, footer).
- `DOSSIER.md` — the five stories and their sources.
- `LICENSE` — MIT.

## The five stories

1. **Beijing** — Kim and Xi seal closer China–North Korea ties on day two of Kim's first state visit.
2. **Ukraine** — Russian strikes kill at least 24 across the country and damage Germany's embassy in Kyiv.
3. **West Africa** — Over 100 migrants feared dead off Mauritania after a Senegalese boat reaches Nouadhibou.
4. **Washington** — The Senate unanimously passes a second Epstein files bill, sending it to Trump's desk.
5. **Syria** — The US clears Damascus to receive military aid as ties normalise after Assad's fall.

See `DOSSIER.md` for the full summaries and sources.
