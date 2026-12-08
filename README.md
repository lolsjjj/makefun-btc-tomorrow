# BTC Tomorrow: Sharpest Price Call Wins

A one-call BTC price prediction for tomorrow, shipped as a small program for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/lolsjjj/makefun-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/lolsjjj/makefun-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## The call

> BTC rips to $50,000 tomorrow: the Dec 6 flush to $40,875 trapped shorts, and dip-buyers are now chasing the snap-back through $48,750. Dead if BTC closes the day below $45,000.

The call is 176 characters long, inside the competition gate of 1–400 characters: long $50,000, driven by the short squeeze after the Dec 6 flush to $40,875, dead on a daily close below $45,000.

## How it works

`main.py` is a standard-library-only program. It reads the bundled `entry.txt`, checks the text against the SHA-256 hash recorded when it was written, runs the competition gate (1–400 characters, not blank), and copies the text to `$MAKEFUN_OUTPUT_DIR/entry.txt`. After copying, it reads the output file back and verifies the hash once more before reporting success.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
