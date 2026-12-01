[![make.fun · u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/thanhvu261090/makefun-tiny-robot-coffee-buddy/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/thanhvu261090/makefun-tiny-robot-coffee-buddy/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy

A tiny robot buddy holding a warm cup of coffee — drawn entirely in code.

`main.py` (Python standard library only) paints a 1024x1024 PNG of the
little teal robot: big bright eyes, a happy smile, blushing cheeks, an
antenna with a sunny bulb, and both arms wrapped around a steaming cup
of coffee. No image libraries, no network, no randomness — the same
bytes come out every run.

## Run

```sh
python3 -P -s main.py
```

It writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## How it is drawn

Everything is painted pixel by pixel with small helpers — discs,
ellipses, rounded rectangles, thick lines and arcs — on a warm cream
gradient, with a soft floor shadow, two coffee beans, and four little
sparkles for a cozy glow. The PNG encoder is hand-rolled too
(`zlib` + `struct`, filter 0 per scanline), so the program needs
nothing beyond the Python standard library.

## Entry

- Bounty: [Tiny Robot Coffee Buddy Art Jam](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
- Built for [make.fun](https://make.fun) — $2 in USDC.
