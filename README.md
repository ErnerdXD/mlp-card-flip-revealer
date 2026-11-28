# MLP Card Flip Revealer

A small Python + Tkinter helper for the Roblox game [My Little Pony Card Opening](https://www.roblox.com/games/76275796126573/My-Little-Pony-Card-Opening). It watches the flip-and-match card minigame on your screen.
When a card turns face-up, it captures the card and keeps it in a live viewer, so you
can follow the board and find matching pairs. Matching cards get the same background colour.

## Quick Start (10 seconds)

1. Install [Python](https://www.python.org/downloads/) (tick **Add Python to PATH**).
2. Open **Command Prompt**, paste this one line, and press Enter:

```
powershell -c "iwr https://github.com/ErnerdXD/mlp-card-flip-revealer/archive/refs/heads/main.zip -OutFile mlp.zip; Expand-Archive mlp.zip . -Force; cd mlp-card-flip-revealer-main; python -m pip install -q -r requirements.txt; python cards.py"
```

3. Put Roblox in windowed mode, drag a box around the cards, and play.

Next time, just run `cd mlp-card-flip-revealer-main` then `python cards.py`, or double-click `start.bat` in that folder.

## Demo

![Demo](demo.gif)

[▶ Watch the full demo video](demo.mp4)

## Features

- Live screen watching: face-down (default) vs face-up detection
- Keeps the clearest capture of each card, even after it flips back
- Auto-highlights matching pairs with the same colour
- One-click **Reset** for a new round
- Works with windowed or borderless games (Windows)

## Setup

```
python -m pip install -r requirements.txt
python cards.py
```

## Usage

1. Open your game in windowed mode with all cards face down.
2. Run `python cards.py` and drag a box tightly around the whole card grid.
3. Play as normal. Flipped cards appear in the small viewer window, numbered left to right, top to bottom.
4. Keep the viewer window off the card area (it opens top-left).
5. New round: flip everything face down, then click **Reset**.

## Configuration

Edit the top of `cards.py`:

| Setting | Meaning |
| --- | --- |
| `ROWS, COLS` | Grid size, e.g. `2, 6` for 12 cards or `2, 5` for 10 |
| `CHANGE_THRESHOLD` | Higher = less sensitive to flips |
| `MATCH_THRESHOLD` | Higher = looser pair matching |

## Notes

- Windows only (uses `ctypes.windll` for DPI awareness).
- For personal and educational use. Check the rules of any game before using tools like this online.

## License

MIT
