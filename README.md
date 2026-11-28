# MLP Card Flip Revealer

A small Python + Tkinter helper for the Roblox game [My Little Pony Card Opening](https://www.roblox.com/games/76275796126573/My-Little-Pony-Card-Opening). It watches the flip-and-match card minigame on your screen.
When a card turns face-up, it captures the card and keeps it in a live viewer, so you
can follow the board and find matching pairs. Matching cards get the same background colour.

## Quick Start (no coding knowledge needed)

Windows only. No GitHub account needed.

**Step 1: Open Command Prompt.** Press the Windows key, type `cmd`, press Enter.

**Step 2: Install Python** (skip if you already have it). Paste this and press Enter:

```
winget install -e --id Python.Python.3.12
```

Then **close the black window and open Command Prompt again** (this is important).
If `winget` doesn't work, install Python from [python.org](https://www.python.org/downloads/) and tick **Add Python to PATH**.

**Step 3: Run the tool.** Paste this one line and press Enter. It downloads everything, installs the libraries and starts the tool:

```
powershell -c "iwr https://github.com/ErnerdXD/mlp-card-flip-revealer/archive/refs/heads/main.zip -OutFile mlp.zip; Expand-Archive mlp.zip . -Force; cd mlp-card-flip-revealer-main; python -m pip install -q -r requirements.txt; python cards.py"
```

**Step 4:** Put Roblox in windowed mode, drag a box around all the cards, and play.

Next time, open Command Prompt and run:

```
cd mlp-card-flip-revealer-main
python cards.py
```

(or just double-click `start.bat` inside that folder).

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
