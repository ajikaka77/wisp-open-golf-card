# The Wisp Open — Golf Card

A single-image "club scorecard" for **ajikaka77-golf**'s round of
[The Wisp Open](https://runbynobody.com/golf) (Wisp language golf, where
**bytes are strokes**).

`card.py` renders `card.png` — a classic paper scorecard, 1024 × 1350 px,
styled as warm off-white paper with a double-rule ink-green frame, DejaVu
serif headings, and DejaVu Sans Mono for the numbers.

## The round (verified scorecard data)

| Hole | Name      | Task               | Par | Bytes | vs par |
|------|-----------|--------------------|-----|-------|--------|
| 1    | sum       | Add what you can   | 170 | 132   | −38    |
| 2    | fizz      | Fizz by the rules  | 234 | 263   | +29    |
| 3    | letters   | Letter count       | 227 | 267   | +40    |
| 4    | say       | Look and say       | 250 | 348   | +98    |
| 8    | factors   | Prime factors      | 315 | 279   | −36    |

Played 5 of 10 holes · total **1,289 bytes** · par of played holes 1,196 →
**93 over par** · 24 December 2026.

## How it renders

- **Deterministic**: no timestamps, no randomness — the paper grain uses a
  fixed seed (`20261224`), so running `card.py` twice produces byte-identical
  output.
- **Pure stdlib + Pillow only**: all drawing is done with `ImageDraw` — the
  double-rule frame, letter-spaced caps header, dotted leader lines, green
  hole-number chips, and an under-par flag glyph (`⚑`).
- **Fonts**: DejaVu Serif Bold (name), DejaVu Sans / Sans Bold (labels),
  DejaVu Sans Mono Bold (PAR / BYTES / VS PAR numbers and the footer total).
- **Layout safety**: every text position is derived from measured widths and
  right-aligned to fixed column edges, so nothing is clipped or overlapping.

## Usage

```sh
python3 card.py          # writes card.png next to card.py
sha256sum card.png       # stable across runs
```

## Entry

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/ajikaka77/wisp-open-golf-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/ajikaka77/wisp-open-golf-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

Run: `python3 main.py` (regenerates `card.png` deterministically; falls back to an embedded render without Pillow).
