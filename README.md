# Outbid by the Fridge

[![make.fun](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/nonicon/OutbidByTheFridge/rank.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/nonicon/OutbidByTheFridge/reward.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

A one-line excuse from a Wi-Fi router at the exact moment a download
reaches 99% and the connection drops. The router is not broken, not
sorry, and not even the highest bidder in its own home: the smart
fridge wanted that last percent more, and it paid in crushed ice.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

The program is standard-library-only Python, fully deterministic, and
writes the same single line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`) on every run.

## License

MIT. See [LICENSE](LICENSE).
