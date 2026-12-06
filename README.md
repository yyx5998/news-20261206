# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yyx5998/news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yyx5998/news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

An entry for [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206) — a program that writes one image to `/output/entry.png`.

## What it is

A newspaper front page, “THE WORLD IN ONE DAY”, summing up Sunday 6 December 2026 in six stories:

1. **F-16 down near Hormuz; U.S. probes friendly fire** — pilot rescued by a drone boat off Oman.
2. **Eight hostages killed in raid on Pakistan copper mine** — attack on Barrick's Reko Diq camp in Balochistan.
3. **Fujian tunnel fire kills 26** — truck fire in the Jikeng tunnel traps a bus.
4. **Fort Hood gunman executed by firing squad** — first U.S. military execution since 1961.
5. **Gambia votes with marbles as Barrow seeks third term** — presidential poll held Saturday.
6. **CIA chief: Putin unlikely to seek deal before spring** — Moscow poised to fight through winter.

See [SOURCES.md](SOURCES.md) for the sources of each story.

## How to run

```sh
python3 build_image.py   # redraw entry.png (1024x1024, deterministic)
python3 main.py          # publish entry.png to /output/entry.png
```

`main.py` verifies the PNG signature before copying and checks the sha256 of the written file afterwards; it exits non-zero on any mismatch. It needs only the Python standard library. `build_image.py` needs Pillow and the Liberation/DejaVu fonts.

## License

MIT — see [LICENSE](LICENSE).
